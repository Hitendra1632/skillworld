# EXAMPLE input (fictional)

Everything below is made up. "Pantry Pal", "orders-api" and all times and counts are invented for this example.

- timeline: "Friday, times in UTC.
  09:10 Deploy of orders-api v88 finished (it added a new search endpoint).
  09:14 Database connections hit 100 of 100.
  09:16 Alert fired: more than 20% of order requests failing.
  09:25 On-call asked the database team for help.
  09:31 Connection limit raised from 100 to 150 (config change).
  09:33 v88 rolled back to v87.
  09:36 Failure rate back under 1%.
  Nobody has reproduced it yet. Half the team thinks v88, half thinks the limit was always too low. Sam said they would write the follow-up."
- impact: "Customers could not place orders for about 20 minutes. Roughly 300 failed order attempts (EXAMPLE figure, [to confirm])."
- cause_evidence: "not yet"
- existing_runbook: "none"
