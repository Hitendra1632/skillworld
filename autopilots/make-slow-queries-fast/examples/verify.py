"""Plans and checksums. PGHOST and PGUSER come from your environment. Live database: READ ONLY transactions only.
Indexes are built only on the copy named in COPY. Writes plans-before.md and plans-after.md."""
import hashlib, re, subprocess
LIVE, COPY = "shop_live", "shop_copy"
LOG = []

def psql(db, sql, readonly=True):
    parts = [sql]
    if readonly:
        LOG.append(sql)
        parts = ["begin read only", "set local statement_timeout='30s'", sql, "commit"]
    args = [a for p in parts for a in ("-c", p)]   # one -c each, so the query's rows are printed
    return subprocess.run(["psql", "-d", db, "-XqAt", "-v", "ON_ERROR_STOP=1", *args], check=True, capture_output=True, text=True).stdout.strip()

def queries(path):
    return {m[1]: m[2].strip().rstrip(";") for m in re.finditer(r"-- (Q\d+).*\n(.+)", open(path).read())}

def checksum(db, q):
    rows = psql(db, q)
    assert rows, "empty result, the checksum would prove nothing: " + q
    return hashlib.sha256(rows.encode()).hexdigest()[:16], len(rows.splitlines())

old, new = queries("queries-before.sql"), queries("queries-after.sql")
idx_sql = "select indexname from pg_indexes where schemaname='public' order by 1"
idx0 = psql(LIVE, idx_sql).split()
before = ["# Plans before", "", "Server: Postgres 14, live database shop_live, plain EXPLAIN (queries not run for the plan).",
          "Existing indexes: " + ", ".join(idx0), ""]
for k, q in old.items():
    before += [f"## {k} (from: live, read only)", "```", psql(LIVE, "explain " + q), "```", ""]
base = {k: checksum(LIVE, q) for k, q in old.items()}
for stmt in re.findall(r"^create index.*;", open("index-migration.sql").read(), re.M):
    psql(COPY, stmt, readonly=False)
psql(COPY, "analyze orders", readonly=False)
after = ["# Plans after", "", "Plans below were taken on the safe copy shop_copy, with the indexes built there. Costs are planner estimates, not timings.", ""]
table = ["## Results check (full result of each query, ordered)", "", "| Query | old on live: hash, rows | new on live | new on copy | Same |", "|---|---|---|---|---|"]
for k, q in new.items():
    after += [f"## {k} (from: safe copy, with indexes)", "```", psql(COPY, "explain " + q), "```", ""]
    a, b = checksum(LIVE, q), checksum(COPY, q)
    table.append(f"| {k} | {base[k][0]}, {base[k][1]} | {a[0]}, {a[1]} | {b[0]}, {b[1]} | {'yes' if base[k] == a == b else 'NO'} |")
assert psql(LIVE, idx_sql).split() == idx0, "live indexes changed"
tail = ["## Statements run on the live database", "```"]
live_log = LOG[:]
open("plans-before.md", "w").write("\n".join(before + ["## Statements run on the live database (by the before step)", "```", idx_sql] + ["explain " + q for q in old.values()] + list(old.values()) + ["```", ""]))
open("plans-after.md", "w").write("\n".join(after + table + ["", "## Statements run on the live database (by the check step)", "```", idx_sql] + list(new.values()) + ["```", "", "Live indexes before and after this run are the same: " + ", ".join(idx0), ""]))
print("\n".join(table))
