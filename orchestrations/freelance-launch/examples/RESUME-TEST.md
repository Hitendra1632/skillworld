# Resumption test (simulated new session after stage 2)
Conductor reads STATE-2-brand.md (stand-in for ./freelance-launch/STATE.md) and says:
> You're at **stage 3 of 5: Portfolio site**. Done: profile and case studies, brand basics (poster is an outline only). Next I'll draft the portfolio site from your case studies and brand colours, then ask if you're happy. Continue?
Person: "Yes." -> carries on with stage 3 using only files named in STATE.
Finding: works, but the STATE lists files by autopilot folder (brand-kit-output/), so the conductor must know where each autopilot saved. The conductor rule says "save into ./freelance-launch/", which the autopilots do not do.
