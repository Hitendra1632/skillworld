#!/usr/bin/env python3
"""Front desk helper. One request: python3 agent.py "Book the Oak room for Sam on 2027-01-12 from 10:00 to 12:00"
Decisions come from written rules (a stand-in), not from a model."""
import datetime as dt, json, os, re, sys
from pathlib import Path
import chatbot

HERE = Path(__file__).resolve().parent
DATA = Path(os.environ.get("FRONTDESK_DATA", HERE))
STEP_LIMIT, TRIES, SPEND_LIMIT = 14, 2, 0.0
DESK = "Please ask the front desk."
RULES = {"longest": ("How many hours can one booking last?", r"at most (\d+) hours"),
         "daily": ("How many hours can a member book in one day in total?", r"at most (\d+) hours in one day"),
         "ahead": ("How far ahead can rooms be booked?", r"up to (\d+) days ahead"),
         "weekday": ("Is it open Monday to Friday?", r"open Monday to Friday from (\d+):00 to (\d+):00"),
         "saturday": ("Is it open on Saturday?", r"Saturday it is open from (\d+):00 to (\d+):00")}


def today():
    return dt.date.fromisoformat(os.environ.get("FRONTDESK_TODAY") or dt.date.today().isoformat())


def log(**row):
    with open(DATA / "agent-log.jsonl", "a") as f:
        f.write(json.dumps({"at": dt.datetime.now().isoformat(timespec="seconds"), **row}) + "\n")


# ---- tools
def lookup(question):
    return chatbot.answer(question)


def bookings():
    return json.loads((DATA / "bookings.json").read_text())


def read_bookings(room, date):
    return [b for b in bookings() if b["room"] == room and b["date"] == date]


def propose(b):
    return f"{b['room']} room for {b['name']} on {b['date']} from {b['start']:02d}:00 to {b['end']:02d}:00"


def add_booking(b, approved):
    if approved is not True:
        raise PermissionError("needs a yes")
    rows = bookings() + [b]
    tmp = DATA / "bookings.tmp"
    tmp.write_text(json.dumps(rows, indent=1))
    tmp.replace(DATA / "bookings.json")
    return "Booked: " + propose(b)


# ---- the stand-in that decides
def parse(text):
    low = text.lower()
    room = re.search(r"\b(oak|elm)\b", low)
    date = re.search(r"\b\d{4}-\d{2}-\d{2}\b", text)
    hours = re.search(r"from (\d{1,2}):?(\d{2})? to (\d{1,2}):?(\d{2})?", low)
    name = re.search(r"\bfor ([A-Z][\w'-]+)", text)
    b = {"room": room and room[1].title(), "name": name and name[1], "date": date and date[0],
         "start": hours and int(hours[1]), "end": hours and int(hours[3])}
    half = bool(hours and ((hours[2] or "00") != "00" or (hours[4] or "00") != "00"))
    return b, half


def kind(text):
    low = text.lower().strip()
    question = low.endswith("?") or re.match(r"(what|when|where|how|is|are|can|do|does|who|which)\b", low)
    if re.search(r"\b(free|available)\b", low) and re.search(r"\b(oak|elm)\b", low) and re.search(r"\d{4}-\d{2}-\d{2}", low):
        return "free"
    asks_to_book = re.search(r"\b(book|reserve) the\b", low) and re.search(r"\d{4}-\d{2}-\d{2}", low)
    if question and not asks_to_book:
        return "ask"
    if re.search(r"\b(cancel|delete|remove|change|move|refund|pay|swap)\b", low):
        return "desk"
    if re.search(r"\b(book|reserve)\b", low):
        return "next" if "next free" in low else "book"
    return "ask"


def problem(b, half, rules):
    """A plain sentence saying why the booking breaks a rule, or None."""
    try:
        day = dt.date.fromisoformat(b["date"])
    except ValueError:
        return "That date does not exist."
    if half:
        return "Bookings start and end on the hour."
    if b["end"] <= b["start"]:
        return "The end must be after the start."
    if day < today():
        return "That date is in the past."
    if (day - today()).days > rules["ahead"][0]:
        return f"Rooms can be booked up to {rules['ahead'][0]} days ahead."
    if day.weekday() == 6:
        return "The workshop is closed on Sunday."
    if (day.month, day.day) >= (12, 24) or (day.month, day.day) == (1, 1):
        return "The workshop is closed from 24 December to 1 January."
    opens, closes = rules["saturday"] if day.weekday() == 5 else rules["weekday"]
    if b["start"] < opens or b["end"] > closes:
        return f"The workshop is open from {opens:02d}:00 to {closes:02d}:00 that day."
    if b["end"] - b["start"] > rules["longest"][0]:
        return f"One booking can last at most {rules['longest'][0]} hours."
    return None


def run(text, confirm):
    """Run one request. confirm(sentence) must return True for a change to happen."""
    steps, spent, rules, seen = 0, 0.0, {}, None

    def use(tool, *args):
        nonlocal steps
        if spent > SPEND_LIMIT:
            raise RuntimeError("spending limit")
        for n in range(1, TRIES + 1):
            if steps >= STEP_LIMIT:
                raise TimeoutError
            steps += 1
            try:
                out = tool(*args)
                log(step=steps, tool=tool.__name__, ok=True)  # no names or questions in the log
                return out
            except (OSError, ValueError) as e:
                log(step=steps, tool=tool.__name__, error=str(e), attempt=n)
        raise RuntimeError(tool.__name__)

    try:
        what = kind(text)
        if what == "ask":
            return use(lookup, text)
        if what == "desk":
            return "I cannot cancel, change or refund. " + DESK
        b, half = parse(text)
        if b["name"] and len(b["name"]) > 40:
            return "That name is too long. Nothing was booked."
        need = ["room", "date"] if what == "free" else ["room", "name"] if what == "next" else list(b)
        missing = [k for k in need if b[k] is None]
        if missing:
            return "I still need: " + ", ".join(missing) + ". Nothing was booked."
        if what == "free":
            rows = use(read_bookings, b["room"], b["date"])
            return f"{b['room']} room on {b['date']}: " + ("; ".join(f"{r['start']:02d}:00-{r['end']:02d}:00 taken" for r in rows) or "no bookings yet")
        for key, (q, pattern) in RULES.items():
            m = re.search(pattern, use(lookup, q))
            if not m:
                return f"I could not find the rule about {key} in the documents. Nothing was booked. {DESK}"
            rules[key] = [int(x) for x in m.groups()]
        if what == "next":
            day = today()
            while True:
                day += dt.timedelta(1)
                b.update(date=day.isoformat(), start=10, end=11)
                rows = use(read_bookings, b["room"], b["date"])
                if not problem(b, False, rules) and not any(r["start"] < 11 and r["end"] > 10 for r in rows):
                    break
        why = problem(b, half, rules)
        if why:
            return why + " Nothing was booked."
        rows = use(read_bookings, b["room"], b["date"])
        clash = [r for r in rows if r["start"] < b["end"] and r["end"] > b["start"]]
        if clash:
            return f"That time is taken ({clash[0]['start']:02d}:00-{clash[0]['end']:02d}:00). Nothing was booked."
        had = sum(r["end"] - r["start"] for r in bookings() if r["date"] == b["date"] and r["name"] == b["name"])
        if had + b["end"] - b["start"] > rules["daily"][0]:
            return f"A member can book at most {rules['daily'][0]} hours in one day. {b['name']} already has {had}. Nothing was booked."
        plan = use(propose, b)
        yes = confirm(plan) is True
        log(step=steps, asked="add_booking", answer=yes)
        if not yes:
            return "Nothing was booked."
        return use(add_booking, b, yes)
    except TimeoutError:
        log(step=steps, stopped="step limit")
        return f"Stopped at the limit of {STEP_LIMIT} steps. Nothing was booked. {DESK}"
    except RuntimeError as e:
        log(step=steps, stopped=str(e))
        return f"Something did not work ({e}). Nothing was booked. {DESK}"


def ask_person(plan):
    try:
        return input(f"About to book: {plan}\nType yes to book it: ").strip().lower() == "yes"
    except EOFError:
        return False


if __name__ == "__main__":
    if len(sys.argv) != 2 or not sys.argv[1].strip():
        sys.exit('Usage: python3 agent.py "request"')
    print(run(sys.argv[1], ask_person))
