import argparse, sys
from datetime import date
from .store import Store

def main(argv=None):
    p = argparse.ArgumentParser(prog="pantry")
    p.add_argument("--file", default="pantry.json")
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add"); a.add_argument("name"); a.add_argument("expiry")
    sub.add_parser("list")
    e = sub.add_parser("expiring"); e.add_argument("--days", type=int, default=7); e.add_argument("--today")
    args = p.parse_args(argv)
    s = Store(args.file)
    if args.cmd == "add":
        s.add(args.name, date.fromisoformat(args.expiry))
        return 0
    items = s.list() if args.cmd == "list" else s.expiring(
        args.days, date.fromisoformat(args.today) if args.today else None)
    for i in items:
        print(i["expiry"], i["name"])
    return 0

if __name__ == "__main__":
    sys.exit(main())
