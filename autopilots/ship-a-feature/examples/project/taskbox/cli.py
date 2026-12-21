"""taskbox: a tiny task-list CLI (baseline, before the --json feature)."""
import argparse
import json
import sys


def load_tasks(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def format_text(tasks):
    lines = []
    for t in tasks:
        mark = "x" if t["done"] else " "
        lines.append("[%s] %d %s" % (mark, t["id"], t["title"]))
    return "\n".join(lines)


def format_json(tasks):
    return json.dumps(tasks, ensure_ascii=False)


def main(argv=None, out=None):
    out = out or sys.stdout
    parser = argparse.ArgumentParser(prog="taskbox")
    parser.add_argument("command", choices=["list"])
    parser.add_argument("--file", required=True)
    parser.add_argument("--json", action="store_true",
                        help="print tasks as JSON instead of text lines")
    args = parser.parse_args(argv)
    tasks = load_tasks(args.file)
    formatter = format_json if args.json else format_text
    print(formatter(tasks), file=out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
