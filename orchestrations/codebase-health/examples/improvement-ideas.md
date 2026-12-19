# Ideas (codebase-design vocabulary)
- Pricing: one deep module, `total(items, coupons)` + `total_with_tax`, sharing a private net-price function (done in batch 1). Seam: pricing public functions.
- db: wrap connection in a small Repository module so tests can inject a connection (shallow, global conn today).
- config.load: raise a clear error instead of returning None.
