"""Clean orders.csv by the rules in data-rules.md. Writes cleaned-data.csv and change-log.csv. Standard library only."""
import csv, datetime, re

COUNTRY = {"in": "IN", "india": "IN", "us": "US", "usa": "US", "uk": "GB", "united kingdom": "GB", "gb": "GB"}
rows = list(csv.DictReader(open("orders.csv", newline="")))
out, log, seen = [], [], set()

def note(n, column, action, old, new, rule, reason):
    log.append([n, column, action, old, new, rule, reason])

for n, row in enumerate(rows, 1):
    key = tuple(row.values())
    if key in seen:
        note(n, "*", "dropped", "", "", "R1", "identical to an earlier row")
        continue
    seen.add(key)
    new = dict(row)
    email = row["customer_email"].strip().lower()
    if email != row["customer_email"]:
        new["customer_email"] = email
        note(n, "customer_email", "changed", row["customer_email"], email, "R3", "lower case, spaces removed")
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[a-z]+", email):
        note(n, "customer_email", "flagged", email, email, "R2", "missing or not an address")
    d = row["order_date"]
    m = re.fullmatch(r"(\d\d)/(\d\d)/(\d{4})", d)
    if m:
        new["order_date"] = datetime.date(int(m[3]), int(m[2]), int(m[1])).isoformat()
        note(n, "order_date", "changed", d, new["order_date"], "R4", "slash date read day first")
    try:
        datetime.date.fromisoformat(new["order_date"])
    except ValueError:
        note(n, "order_date", "flagged", d, d, "R4", "no such date")
    c = COUNTRY.get(row["country"].strip().lower())
    if c is None:
        note(n, "country", "flagged", row["country"], row["country"], "R5", "unknown country")
    elif c != row["country"]:
        new["country"] = c
        note(n, "country", "changed", row["country"], c, "R5", "one spelling per country")
    if not (row["quantity"].isdigit() and int(row["quantity"]) > 0):
        note(n, "quantity", "flagged", row["quantity"], row["quantity"], "R6", "not above 0, maybe a return")
    if not row["unit_price"] or float(row["unit_price"]) <= 0:
        note(n, "unit_price", "flagged", row["unit_price"], row["unit_price"], "R7", "price missing")
    out.append({"source_row": n, **new})

with open("cleaned-data.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
with open("change-log.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["source_row", "column", "action", "old", "new", "rule", "reason"]); w.writerows(log)
print(len(rows), "rows in,", len(rows) - len(out), "dropped,", len(out), "out,", len(log), "log lines")
