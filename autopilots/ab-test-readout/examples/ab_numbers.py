from math import sqrt, erf
def phi(z): return 0.5 * (1 + erf(z / sqrt(2)))
nA, cA, nB, cB = 4800, 288, 4800, 336       # EXAMPLE numbers (invented)
pA, pB = cA / nA, cB / nB
pp = (cA + cB) / (nA + nB)
z = (pB - pA) / sqrt(pp * (1 - pp) * (1 / nA + 1 / nB))
p = 2 * (1 - phi(abs(z)))
se = sqrt(pA * (1 - pA) / nA + pB * (1 - pB) / nB)
lo, hi = (pB - pA) - 1.96 * se, (pB - pA) + 1.96 * se
print(f"A {pA:.4%}  B {pB:.4%}  diff {pB-pA:+.4%}  relative {(pB/pA-1):+.1%}")
print(f"z {z:.3f}  p {p:.4f}  95% CI diff [{lo:+.4%}, {hi:+.4%}]")
