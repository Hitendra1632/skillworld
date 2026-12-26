#!/usr/bin/env python3
"""Run an autopilot's sample tasks on each level and score them, to see which level each needs. COSTS MONEY.

  python3 scripts/model_bench.py launch-a-product              # prints the estimated cost and stops
  python3 scripts/model_bench.py launch-a-product --yes        # runs it with the `claude` command line tool

Samples are autopilots/<slug>/examples/golden/*/input.md. Each runs --runs times (3 or more) per level. A separate judge run scores the
files against the autopilot's done_when list and is not told which model made them. Results go to reports/model-bench/. Label changes are
only suggested, never applied. Not part of the daily job.
"""
import argparse, datetime as dt, glob, json, os, shutil, subprocess, sys, tempfile, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import switcher  # noqa: E402

# Rough size of one run and one judging, from the launch-kit test rounds of 2026-12-26 (about 125,000 and 78,000 tokens, mostly input).
RUN_TOKENS, JUDGE_TOKENS, OUT_SHARE = 125000, 78000, 0.05


def cost(model, tokens):
    return tokens * ((1 - OUT_SHARE) * model["price_in"] + OUT_SHARE * model["price_out"]) / 1e6


def estimate(samples, runs, models, judge):
    return sum(samples * runs * (cost(m, RUN_TOKENS) + cost(judge, JUDGE_TOKENS)) for m in models)


def ask(model, prompt, cwd):
    r = subprocess.run(["claude", "-p", prompt, "--model", model["id"], "--permission-mode", "acceptEdits", "--output-format", "json"],
                       cwd=cwd, capture_output=True, text=True, timeout=900)
    try: return json.loads(r.stdout)
    except ValueError: return {"result": r.stdout, "is_error": True}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slug"); ap.add_argument("--runs", type=int, default=3); ap.add_argument("--provider", default="anthropic"); ap.add_argument("--yes", action="store_true")
    a = ap.parse_args(argv)
    cfg = switcher.load()
    models = [m for m in cfg["models"] if m["provider"] == a.provider]
    judge = next(m for m in models if m["tier"] == "standard")
    base = os.path.join(ROOT, "autopilots", a.slug)
    samples = sorted(glob.glob(os.path.join(base, "examples", "golden", "*", "input.md")))
    if not samples: print(f"no sample inputs under {base}/examples/golden/"); return 1
    runs = max(a.runs, 3)
    print(f"{a.slug}: {len(samples)} samples x {runs} runs x {len(models)} levels. Estimated cost about ${estimate(len(samples), runs, models, judge):.2f} (rough; yours may differ).")
    if not a.yes: print("Nothing was run. Add --yes to run it."); return 0
    if a.provider != "anthropic" or not shutil.which("claude"): print("Running is only built for the `claude` command line tool."); return 1
    with open(os.path.join(base, "autopilot.json"), encoding="utf-8") as f: checks = json.load(f)["done_when"]
    results = {}
    for m in models:
        passed = total = 0; spent = secs = 0.0
        for s in samples:
            for _ in range(runs):
                with tempfile.TemporaryDirectory() as d:
                    shutil.copy(os.path.join(base, "SKILL.md"), os.path.join(d, "plan.md")); shutil.copy(s, os.path.join(d, "input.md"))
                    t = time.time()
                    made = ask(m, "Follow plan.md as written, taking every answer from input.md. Skip the judge and connect steps. Save the result files in ./out/.", d)
                    secs += time.time() - t
                    os.remove(os.path.join(d, "plan.md"))
                    scored = ask(judge, "You are a strict judge. Using only input.md and the files in out/, check each line and reply with just PASS if all hold, else FAIL.\n"
                                 + "\n".join(f"- {c['check']}" for c in checks), d)
                    total += 1; passed += str(scored.get("result", "")).strip().upper().startswith("PASS")
                    spent += made.get("total_cost_usd", 0) or 0
        results[m["tier"]] = {"pass_rate": passed / total, "cost": spent / total, "seconds": secs / total, "runs": total}
    best = switcher.cheapest_good(results, cfg["threshold_points"])
    out = os.path.join(ROOT, "reports", "model-bench"); os.makedirs(out, exist_ok=True)
    path = os.path.join(out, f"{a.slug}-{dt.date.today()}.json")
    with open(path, "w", encoding="utf-8") as f: json.dump({"slug": a.slug, "date": str(dt.date.today()), "results": results, "cheapest_good_level": best}, f, indent=2)
    print(f"Saved {path}. Cheapest level within {cfg['threshold_points']} points of the best: {best}. Change labels in a pull request if you agree.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
