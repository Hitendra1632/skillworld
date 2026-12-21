# EXAMPLE assumptions (invented business "TidyDesk", a booking tool for yoga studios)
SC = {"conservative": dict(new=5, churn=0.06, arpu=45),
      "base": dict(new=8, churn=0.04, arpu=49),
      "optimistic": dict(new=12, churn=0.03, arpu=52)}
CASH0, COGS, FIXED = 60000, 0.15, 6500   # fixed opex per month (EXAMPLE)
out = {}
for name, a in SC.items():
    cust, cash, rows = 0.0, CASH0, []
    for m in range(1, 13):
        cust = cust * (1 - a["churn"]) + a["new"] * (1 + 0.05) ** (m - 1)   # new adds grow 5% a month
        rev = cust * a["arpu"]; cost = rev * COGS + FIXED + a["new"] * (1.05) ** (m - 1) * 120  # 120 = EXAMPLE acquisition cost per customer
        cash += rev - cost; rows.append((m, cust, rev, cost, cash))
    out[name] = rows
    last = rows[-1]
    burn = [r[3] - r[2] for r in rows if r[3] > r[2]]
    print(f"{name:12s} m12 customers {last[1]:6.0f}  MRR {last[2]:8.0f}  cash {last[4]:9.0f}  min cash {min(r[4] for r in rows):9.0f}  months with burn {len(burn)}")
print("base monthly rows (m, customers, revenue, costs, cash):")
for r in out["base"]: print(f"{r[0]:2d} {r[1]:6.1f} {r[2]:8.0f} {r[3]:8.0f} {r[4]:9.0f}")
# LTV/CAC for base
a = SC["base"]; ltv = a["arpu"] * (1 - COGS) / a["churn"]; print("base LTV", round(ltv), "CAC 120 ->", round(ltv / 120, 1))
