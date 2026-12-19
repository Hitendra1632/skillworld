SIMULATED: no spreadsheet library or LibreOffice in this run, so this is an outline of financial-model.xlsx instead of the real file. Numbers are EXAMPLE.

Sheet "Assumptions": blue input cells for the table in assumptions.md, a scenario switch cell (1 conservative, 2 base, 3 optimistic), a legend naming which cells to edit, one example row.
Sheet "Monthly": rows M1 to M12. Columns: new customers `=B2*(1+growth)^(month-1)`, customers `=prev*(1-lost)+new`, revenue `=customers*price`, costs `=revenue*cogs+fixed+new*cac`, cash `=prev+revenue-costs`.
Sheet "Scenarios": the three cases side by side (values copied by formula from Monthly using a data table is not possible; so three Monthly blocks).
Sheet "Metrics": run-rate, LTV, LTV/CAC, month cash runs out `=MATCH(TRUE, INDEX(cash<0,0),0)` (checked to evaluate; otherwise use a helper column).
Check cells: cash change = revenue - costs for every month; zero formula errors after recalculation.
