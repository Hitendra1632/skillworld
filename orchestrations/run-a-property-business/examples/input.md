# Input (made up)

Everything here is invented: the company, people, flats, payments and bills.

places: Harbour Row Homes. I look after 14 flats in Harbour Row for five owners.
where: Flat 4 comes free, repairs are piling up, and I need to check January's rent.
sign_off: Jo, Harbour Row Homes

## Stage 1, 4 January 2027
business: Flat 4, one bedroom, second floor, no lift. 925 pounds a month, free from 6 February 2027. Viewings Saturday 9 January, 10:00 to 12:00. Pets: not decided.
good_lead: skip

E1, 2 Jan, Nia, nia@mail.example: Is the one-bed still free? I can pay up to 950 and move on 8 February.
E2, 2 Jan, Tomas, tomas@mail.example: Looking for a 1 bed for me and my daughter, about 925, from mid February.
E3, 3 Jan, Ivy, ivy@mail.example: Hello, is there a lift? Budget 1,000. Any date in February.
E4, 3 Jan, Sam, sam@mail.example: I get housing benefit. 925 is fine for me. Can I see it on Saturday?
E5, 3 Jan, Lena, lena@mail.example: Need a place from 15 January, max 850.
E6, 4 Jan, Raj, raj@mail.example: Do you take a small dog? Moving 1 March, budget 930.

## Stage 2, run 1, 4 January 2027
requests:
- 4 Jan 7:10, Flat 3 (Mr Adeyemi): no heating since last night, we have a baby.
- 4 Jan 8:02, Flat 9: water is running down the wall next to the fuse box in the hall.
- 4 Jan 9:15, Flat 3: still no heating!!
- 4 Jan 10:40, Flat 12: kitchen drawer front came off. Key is in the box, code 4471. Ring me on 07700 900123.
- 4 Jan 11:20, Flat 7: the bathroom tap drips all night.
properties: Flats 1 to 14, Harbour Row. The owner pays for heating, water, electrics. Tenants pay for what they break. 24 hours' notice before going in unless it is an emergency.
contractors: Heating: Coldwell, up to 200 pounds without asking. Stair rail: Bram. Electrics: nobody.
open_repairs: Flat 6, loose stair rail, reported 11 December, waiting for a price from Bram.

## Stage 3, run 1, 6 January 2027, checking January
tenancies (place, initials, rent in pounds, due day, lease start, lease end, notice):
```csv
Flat 1,DH,960,1,2025-08-01,2027-07-31,
Flat 2,MV,975,1,2025-10-01,2027-09-30,
Flat 3,OA,950,1,2025-03-01,2027-02-28,2 months
Flat 4,PN,925,1,2025-02-01,2027-01-31,1 month
Flat 5,GR,1040,1,2026-06-01,2027-05-31,
Flat 6,BK,880,1,2024-12-01,2026-11-30,
Flat 7,ES,985,1,2025-11-01,2027-10-31,
Flat 8,TF,1010,1,2023-05-01,,
Flat 9,LS,910,1,2025-09-01,2027-08-31,
Flat 10,HC,930,1,2025-04-07,2027-04-06,1 month
Flat 11,YW,1025,1,2025-04-08,2027-04-07,1 month
Flat 12,CM,870,1,2025-04-03,2027-04-02,
Flat 13,RD,900,1,2026-07-01,2027-06-30,
Flat 14,WJ,900,15,2025-07-01,2027-06-30,
```
payments:
```csv
2027-01-01,960.00,FLAT 1 DH
2027-01-01,975.00,FLAT 2 JAN
2027-01-01,950.00,OA FLAT 3
2027-01-01,925.00,FLAT 4 PN
2027-01-02,1040.00,GR FLAT 5
2027-01-02,900.00,RENT
2027-01-02,985.00,FLAT 7
2027-01-04,1010.00,FLAT 8 TF
2027-01-04,930.00,HC FLAT 10
2027-01-05,1025.00,FLAT 11 YW
2027-01-05,45.00,KEY FOB
```
agreed: CM in Flat 12 lost their job in December, we said we would talk. PN in Flat 4 is leaving on 31 January, told me in November.

## Stage 3, run 2, 18 January 2027 (after "revise")
More payments:
```csv
2027-01-12,880.00,BK FLAT 6
2027-01-14,870.00,FLAT 12 CM
2027-01-15,900.00,WJ FLAT 14
```

## Stage 2, run 2, 29 January 2027
requests: 29 Jan 9:05, Flat 5: the bathroom fan is very noisy.
What happened since: see gate-answers.md.

## Stage 4, 1 February 2027
categories: use the flat number, or "whole building". Period: January 2027.
- Coldwell Heating, 6 Jan 2027, CH-118, Flat 3 heating repair, 186.00 GBP, paid by card
- Sparrow Electrical, 4 Jan 2027, SE-2041, Flat 9 emergency visit: call-out 180.00, parts 130.00, TOTAL 331.00 GBP, bank transfer
- Tideway Plumbing, 5 Jan 2027, TP-77, Flat 9 pipe, 245.50 GBP, paid by card
- Brightstep Cleaning, 15 Jan 2027, 0931, stairs, 120.00 GBP, bank transfer
- Marlow Safety, 20 Jan 2027, MS-310, yearly safety checks, all flats, 420.00 GBP, bank transfer
- Keel Insurance, 21 Jan 2027, KI-5520, building cover, 385.00 GBP, direct debit
- Gutter clearing: "attached" (no file arrived)
- Bram, 22 Jan 2027: "I can do the Flat 6 stair rail for 240." (a price, not a bill)
Gutter bill, pasted when asked: Highline Gutters, 25 Jan 2027, HG-64, 237.50 GBP, bank transfer

## Stage 5, 1 February 2027
December 2026, from my old sheet: rent in 13,260.00; costs 1,610.00; open repairs 1 on 31 December.
reader: me and the five owners. targets: skip. notes: pipe leak in Flat 9 on 4 January.
