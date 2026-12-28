"""Four rules for every autopilot that changes code ("code_rules": true in its autopilot.json).

Shortened from the karpathy-guidelines skill (multica-ai/andrej-karpathy-skills, MIT). It is based on Andrej Karpathy's public notes; he did not write it.
autopilots.py puts them in the conductor, build_portable.py in the copy-and-paste version. Change the wording here only.
"""
RULES = [
    "Say what you are assuming before you change code. If the request could mean two things, ask which.",
    "Make the smallest change that does the job. Add no features, options or layers nobody asked for.",
    "Touch only the lines this job needs, in the project's own style. Point out other problems, do not fix them.",
    "Decide how you will prove the change works before you make it, then check it before moving on.",
]
CREDIT = ("Shortened from the `karpathy-guidelines` skill (multica-ai/andrej-karpathy-skills, MIT), which is based on Andrej Karpathy's notes and was not written by him. "
          "Where a step below asks for something more specific, the step wins.")


def section(r):
    return "## When you change code\n\n" + "\n".join(f"{n}. {t}" for n, t in enumerate(RULES, 1)) + f"\n\n{CREDIT}\n\n" if r.get("code_rules") else ""


def lines(r):
    return ["", "WHEN YOU CHANGE CODE", *[f"- {t}" for t in RULES]] if r.get("code_rules") else []
