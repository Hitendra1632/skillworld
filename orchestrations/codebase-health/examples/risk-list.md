# Risks (security-audit, focused read-only pass; its heavy multi-agent workflows NOT run)
1. HIGH db.py: SQL built with % formatting in add_user/find_user (injection).
2. MED pricing.py: mutable default `coupons=[]` mutated in total() (state leaks across calls: wrong prices).
3. MED pricing.py: discount/coupon logic duplicated in 2 functions (drift risk).
4. MED db.py: hardcoded DB_PASSWORD string; bare except hides errors.
5. LOW config.py: bare except returns None silently; file handle never closed.
6. Process: zero tests, no CI.
