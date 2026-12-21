# Map (autopilot inherit-a-codebase step 1: map; saved here instead of ./inherit-a-codebase-output/)
Modules: shop/pricing.py (total, total_with_tax), shop/db.py (sqlite users), shop/config.py (load JSON). No entry point, no README, no tests, no CI. Run/test: `python3 -m unittest` (none existed). Data flow: callers -> pricing (pure) ; callers -> db (module-level connection).
