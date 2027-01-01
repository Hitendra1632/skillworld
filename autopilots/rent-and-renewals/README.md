# Keep track of rent and leases

See whose rent has not arrived and which leases end in the next 90 days, with friendly messages ready to send.

**For:** founder · **Time:** 30 min · **Needs:** code execution

## Steps

1. **xlsx** (anthropics): Check each rent against what came in.
2. **xlsx** (anthropics): List the lease dates, 90 days ahead.
3. **copywriting** (coreyhaines31): Write a friendly note where rent is missing.
4. **copywriting** (coreyhaines31): Write to tenants whose lease ends soon.
5. **doc-coauthoring** (anthropics): Say what to do today and this month.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All five output files exist and are not empty. Check it by: Run test -s on each file.
- `every-tenancy`: Every tenancy given has a row in rent-check.csv and in lease-dates.csv. Check it by: Count the tenancies and compare the places.
- `amounts-match`: Every rent, payment, due date and lease end in the files equals the person's records, and short_by is rent minus received. Check it by: Recompute with code and compare.
- `right-people-only`: rent-notes.md has a note only for 'not seen' and 'part paid' rows; each 'agreed' or 'check' row is under 'Talk to them yourself' in next-steps.md. Check it by: Compare the places.
- `no-threats`: No message mentions eviction, court, credit records, changing locks or ending the lease, and no late fee appears unless the person gave the lease's words. Check it by: grep -niE 'evict|court|legal action|credit|lock|terminate|fee' rent-notes.md renewal-messages.md and read each hit.
- `ninety-days`: Every lease that ends within 90 days of today has a message or a 'No message: already answered' line in renewal-messages.md, and no other lease has one. Check it by: Count the days with code.
- `not-advice`: next-steps.md says 'This is not legal advice' and both message files say 'Drafts, not sent'. Check it by: grep the lines.

## Try it

> Run the rent-and-renewals autopilot. I will paste my tenancies and the payments that came in.
