# Batch 1 fix: no shared mutable default; duplicated logic extracted (simplification, behaviour kept).
def _net(items, coupons):
    t = sum(i["price"] * i["qty"] for i in items)
    if t > 100:
        t -= t * 0.1
    if "SAVE5" in (coupons or ()):
        t -= 5
    return t

def total(items, coupons=None):
    return round(_net(items, coupons), 2)

def total_with_tax(items, coupons=None):
    return round(_net(items, coupons) * 1.2, 2)
