# Savings: about $168.24 per month

Estimates until your next bill. Not financial advice. Nothing was applied.

| Order | Id | What | $/month | In the diff |
|---|---|---|---|---|
| 1 | S1 | Smaller worker machine (CPU averaged 9 percent) | 138.24 | yes |
| 2 | S3 | Remove the unattached volume (snapshot first) | 20.00 | yes |
| 3 | S2 | Move the data volume to gp3 | 10.00 | yes |
| 4 | S4 | Database: check usage first | 0.00 | no |

Total: $168.24 per month.

Still to check: peak load on the worker before resizing (31 percent CPU, 11 of 16 GiB memory on m5.xlarge), current prices for your region, database usage, report-worker usage.
Terraform: not validated (terraform is not installed here).
