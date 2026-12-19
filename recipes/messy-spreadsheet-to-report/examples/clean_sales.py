import csv, re
from datetime import datetime
from collections import defaultdict

def parse_date(t):
    for f in ("%Y-%m-%d", "%m/%d/%Y", "%B %d %Y"):
        try: return datetime.strptime(t.strip(), f).date().isoformat()
        except ValueError: pass
    raise ValueError(t)

rows, seen, dropped = [], set(), []
for r in csv.DictReader(open("messy-sales.csv")):
    r = {k.strip(): (v or "").strip() for k, v in r.items()}
    d = parse_date(r["Date"]); store = r["Store"].title(); prod = r["Product"].title()
    units = r["Units"]; rev = r["Revenue"].replace("$", "")
    key = (d, store, prod, units, rev)
    if key in seen: dropped.append(("exact duplicate", key)); continue
    seen.add(key)
    if units == "" or rev == "": dropped.append(("missing units or revenue", key)); continue
    if int(units) < 0 or float(rev) < 0: dropped.append(("negative value", key)); continue
    rows.append((d, store, prod, int(units), float(rev)))
with open("cleaned-data.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["date", "store", "product", "units", "revenue"]); w.writerows(rows)
for why, k in dropped: print("DROPPED", why, k)
for idx, name in ((1, "store"), (2, "product")):
    t = defaultdict(float)
    for r in rows: t[r[idx]] += r[4]
    print(name, dict(sorted(t.items(), key=lambda x: -x[1])))
print("total", sum(r[4] for r in rows), "rows kept", len(rows))
