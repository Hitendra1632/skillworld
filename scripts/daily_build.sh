#!/usr/bin/env bash
# Everything a daily run generates, in order. The workflow runs it once; commit_update.py runs it again when main moved meanwhile.
# Needs GITHUB_TOKEN (fetch) and GH_TOKEN (gh). A failing required step stops the run; optional ones only warn.
set -euo pipefail
cd "$(dirname "$0")/.."
step() { echo "::group::$*"; "$@"; echo "::endgroup::"; }
optional() { echo "::group::$* (optional)"; "$@" || echo "::warning::$* failed"; echo "::endgroup::"; }

optional python3 scripts/usage.py          # download counts, before the release is replaced
step python3 scripts/fetch.py
step python3 scripts/evaluate.py
optional python3 scripts/autopilot_health.py --repo "${GITHUB_REPOSITORY:-Hitendra1632/skillworld}"
step python3 scripts/cards.py --build
step python3 scripts/package.py
step python3 scripts/packs.py
step python3 scripts/autopilots.py
step python3 scripts/orchestrations.py
step python3 scripts/scout_index.py
step python3 scripts/check_zips.py
step python3 scripts/build_portable.py
step python3 scripts/check_portable.py
step python3 scripts/build_master.py
step python3 scripts/build_site.py
optional python3 scripts/autopilot_audit.py --out data/autopilots_audit.json   # its WARNs and ERRORs never stop the publish
