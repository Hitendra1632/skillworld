#!/usr/bin/env python3
"""Rewrite data/autopilots_health.json from the reports that exist as GitHub issues (see autopilot_triage.py). Run by the daily workflow.

Counts only failure issues (and their 'Another report' comments) and feedback issues; with none, every count is zero. If GitHub cannot be
reached the existing file is kept. Usage: python3 scripts/autopilot_health.py [--repo owner/name] [--issues-file issues.json] [--health-file path]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import autopilot_triage as T

if __name__ == "__main__":
    sys.exit(T.main(["--health-only"] + sys.argv[1:]))
