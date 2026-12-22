"""Re-run every rule and compare input, output and log. Standard library only."""
import csv, datetime, hashlib, re
src = list(csv.DictReader(open("orders.csv", newline="")))
out = list(csv.DictReader(open("cleaned-data.csv", newline="")))
log = list(csv.DictReader(open("change-log.csv", newline="")))

def valid_date(s):
    try: datetime.date.fromisoformat(s); return True
    except ValueError: return False

RULES = {
    "R2": lambda r: bool(re.fullmatch(r"[^@\s]+@[^@\s]+\.[a-z]+", r["customer_email"])),
    "R3": lambda r: r["customer_email"] == r["customer_email"].strip().lower(),
    "R4": lambda r: valid_date(r["order_date"]),
    "R5": lambda r: r["country"] in ("IN", "US", "GB"),
    "R6": lambda r: r["quantity"].isdigit() and int(r["quantity"]) > 0,
    "R7": lambda r: r["unit_price"] != "" and float(r["unit_price"]) > 0,
}
dups = lambda rows: len(rows) - len({tuple(v for k, v in r.items() if k != "source_row") for r in rows})
print("R1", dups(src), dups(out))
for name, ok in RULES.items():
    print(name, sum(not ok(r) for r in src), sum(not ok(r) for r in out), [r["source_row"] for r in out if not ok(r)])

ids = [int(r["source_row"]) for r in out]
dropped = {int(l["source_row"]) for l in log if l["action"] == "dropped"}
assert len(ids) == len(set(ids)) and not set(ids) & dropped and len(src) == len(ids) + len(dropped)
assert set(ids) | dropped == set(range(1, len(src) + 1))
for r in out:
    before = src[int(r["source_row"]) - 1]
    for k, v in before.items():
        if r[k] != v:
            assert any(l["source_row"] == r["source_row"] and l["column"] == k and l["rule"] and l["reason"] for l in log), (r, k)
        assert not (v == "" and r[k] != ""), "invented value"
print("reconciled:", len(src), "in =", len(ids), "out +", len(dropped), "dropped")
print("sha256", hashlib.sha256(open("orders.csv", "rb").read()).hexdigest())
