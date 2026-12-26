#!/usr/bin/env python3
"""Which model runs a step. The rules in one place, so they can be tested with made-up providers at no cost.

An autopilot is followed by an AI, not by this file: scripts/autopilots.py writes the same rules into each conductor in words.
scripts/model_bench.py and tests/test_models.py use these functions. Model names live only in models.json.
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TIERS = ["fast", "standard", "deep"]
LONG_CONTEXT = 200000
# Failures a stronger model cannot fix.
NOT_THE_MODEL = {"missing-login", "missing-file", "missing-tool", "no-permission", "no-input"}


def load(path=None):
    with open(path or os.path.join(ROOT, "models.json"), encoding="utf-8") as f: return json.load(f)


def meets(model, needs, proven=()):
    """Can this model do what the step needs? An unknown (null) ability does not count."""
    for n in needs or []:
        if n == "vision" and not model.get("vision"): return False
        if n == "long_context" and (model.get("context") or 0) < LONG_CONTEXT: return False
    return True


def order(tier):
    """The step's level first, then stronger ones, then weaker ones."""
    i = TIERS.index(tier)
    return TIERS[i:] + TIERS[:i][::-1]


def choose(step, available, main=None, user_model=None, current=None, can_switch=True, proven=None):
    """{model, switched, why} for one step.

    available: model dicts the person already has connected. main: the provider they are using now.
    proven: {step id: provider} where tests showed another connected provider is clearly better.
    Never asks for a new account: only `available` is ever considered.
    """
    if user_model: return {"model": user_model, "switched": True, "why": "you named it"}
    if not can_switch or not available: return {"model": current, "switched": False, "why": "this app keeps one model"}
    needs, tier = step.get("needs"), step.get("model_tier") or "standard"
    main = main or available[0]["provider"]
    fits = [m for m in available if meets(m, needs)]
    best = (proven or {}).get(step.get("id"))
    pools = ([[m for m in fits if m["provider"] == best]] if best else []) + [[m for m in fits if m["provider"] == main],
                                                                                [m for m in fits if m["provider"] != main]]
    for pool in pools:
        for t in order(tier):
            for m in pool:
                if m["tier"] == t: return {"model": m, "switched": True, "why": f"{t} model for this step"}
    return {"model": current, "switched": False, "why": "nothing connected can do this step better"}


def step_up(step, model, available, failure="quality", already=False, can_switch=True):
    """The one stronger model to retry a failed check with, or None."""
    if already or not can_switch or not model or failure in NOT_THE_MODEL: return None
    i = TIERS.index(model["tier"])
    for t in TIERS[i + 1:]:
        for m in sorted(available, key=lambda m: m["provider"] != model["provider"]):
            if m["tier"] == t and meets(m, step.get("needs")): return m
    return None


def cheapest_good(results, threshold_points):
    """results: {tier: {"pass_rate": 0..1, "cost": float}}. The cheapest tier within threshold_points of the best pass rate."""
    if not results: return None
    top = max(r["pass_rate"] for r in results.values())
    ok = [(r["cost"], TIERS.index(t), t) for t, r in results.items() if (top - r["pass_rate"]) * 100 <= threshold_points + 1e-9]
    return min(ok)[2]
