# A chat with no files (made up; one tester played both sides)

The AI can read jobs/run-my-company.md and jobs/<job>.md. It can save nothing.

## Chat 1, Friday 8 January 2027

**Person:** [pastes run-my-company.md]

**AI:** I can help you run the company from this chat, starting with three jobs. I cannot save files here, so I will show each result under its name for you to keep. First: what kind of company is it, what do you sell, and how many people work there?

**Person:** Fernlight Signs. Shop signs from 400 pounds, repairs 60 an hour. Six people. Customers are small shops here in town.

**AI:** Who does what, and who may decide about money?

**Person:** I am Mira, I own it and decide on money. Jonas builds, Pia does the office and answers customers, and three fitters.

**AI:** How should messages sound and who signs? And is there a rule you never break?

**Person:** Short and friendly, "Mira, Fernlight Signs". No work without a signed offer. Pay within 14 days, no late fees.

**AI:** # company.md (made up)
- Name: Fernlight Signs
- What we sell and for how much: shop signs, from 400 GBP; repairs 60 GBP an hour
- Who buys: small shops and practices in our town
- How we sound and sign: short and friendly, signed "Mira, Fernlight Signs"
- Team and who may decide what: Mira (owner, decides on money), Jonas (builds), Pia (office, answers customers), three fitters
- Rules we never break: no work without a signed offer; payment within 14 days; no late fees
- Still to ask: who stands in for Mira when she is away

These are the 20 jobs:

Steer: read the week, plan the quarter, update investors.
Win customers: write the week's content, check the ads, find new customers, answer new questions, make an offer.
Look after customers: welcome a new client, check every project, answer customers, learn from reviews, win customers back.
Money: get paid, check the bills, look at the cash ahead, close the month.
People: hire someone, welcome a new colleague.
Stay out of trouble: watch the deadlines.

Which three cost you the most time or worry?

**Person:** Start all of them.

**AI:** Three first; the rest when these work. What kept you busy last week?

**Person:** People not paying, customer messages, and will the money last.

**AI:** Then: get paid, answer customers, look at the cash ahead. What is today's date?

**Person:** Friday 8 January 2027.

**AI:** # setup.md (made up)
| job | rhythm | first date | have ready |
|---|---|---|---|
| chase-unpaid-invoices | weekly | 2027-01-08 | list of unpaid invoices, what was said |
| customer-support-desk | daily | 2027-01-11 | new customer messages |
| cash-forecast | weekly | 2027-01-12 | bank balance with its date, what must be paid |

Nothing runs by itself: you come back, or set a schedule in your own AI app. Are these facts right, and are these the three to start with?

**Person:** Yes. And you check my mail every morning, right?

**AI:** No. I cannot see your mail, and I only work when you write to me here. Each morning, paste the new messages and say "morning brief". Shall we start with getting paid?

**Person:** Yes.

**AI:** Paste your unpaid invoices: customer, number, amount and currency, invoice date, due date, anything paid. Leave out bank details.

**Person:** Brookline Bakery INV-201, 1200 GBP, sent 1 Dec, due 15 Dec 2026, nothing paid. Tamarind Yoga INV-204, 640 GBP, sent 16 Dec, due 30 Dec 2026, paid 200. Oakhouse Dental INV-207, 2000 GBP, sent 6 Jan, due 20 Jan 2027, nothing paid.

**AI:** For each one, what happened: reminders, replies, promises, complaints?

**Person:** The bakery said on 5 January they pay on Monday the 11th. The yoga studio wrote on 4 January that the sign hangs crooked. Nothing from the dentist.

**AI:** Terms and signature I have from company.md: 14 days, no late fees, "Mira, Fernlight Signs".

**overdue.csv**
```
customer,invoice,amount,paid,balance,currency,due date,days overdue,state,missing
Brookline Bakery,INV-201,1200,0,1200,GBP,2026-12-15,24,overdue,
Tamarind Yoga,INV-204,640,200,440,GBP,2026-12-30,9,disputed,
Oakhouse Dental,INV-207,2000,0,2000,GBP,2027-01-20,0,not yet due,
```
Today is 8 January 2027. Open in total: 3,640 GBP. INV-204 has a complaint, so we talk first and send no reminder. Right so far?

**Person:** Yes.

**AI:** **reminders.md**

Drafts only. Nothing has been sent.

### INV-201
Friendly (only if nothing came on 11 January): Hello, thank you for telling us that payment of INV-201 would come on 11 January. We cannot see it yet. 1,200 GBP is open, due since 15 December 2026. Could you check? Mira, Fernlight Signs

Firmer: Hello, INV-201 for 1,200 GBP was due on 15 December 2026 and is still open. Please tell us on which day you will pay. Mira, Fernlight Signs

Final: Hello, we have written twice about INV-201. 1,200 GBP has been open since 15 December 2026. Please pay it or call us this week. Mira, Fernlight Signs

### INV-204
Hello, you told us the sign hangs crooked. When may we come and look at it? Mira, Fernlight Signs

### INV-207
Hello, a short note that INV-207 for 2,000 GBP is due on 20 January 2027. Nothing to do if it is already planned. Mira, Fernlight Signs

**payment-tracker.csv**
```
invoice,customer,balance,currency,next action,on date,last contact,promised date,status,notes
INV-201,Brookline Bakery,1200,GBP,look in the bank for the payment,2027-01-11,2027-01-05,2027-01-11,promised,reminder only if it has not come
INV-204,Tamarind Yoga,440,GBP,talk about the sign first,2027-01-08,2027-01-04,,disputed,no reminder while the complaint is open
INV-207,Oakhouse Dental,2000,GBP,courtesy note,2027-01-15,,,not chased,not due until 2027-01-20
```
You send these yourself. Are you done, or should something change?

**Person:** Done.

_[Tester: chase-plan.md, call-notes.md and next-steps.md were left out under the test rules, so this job's own "all six files" check was not met.]_

## Same chat, Monday 11 January

**Person:** Morning brief. It is Monday the 11th.

**AI:** # brief.md, Monday 11 January 2027 (made up)
**Needs you now**
- INV-201: payment promised for today. Since 5 January. From payment-tracker.csv
**Waits for your yes**
- INV-204: one question about the crooked sign, not approved. Since 8 January. From reminders.md
- INV-201: three reminders, not approved; only needed if the money does not come. Since 8 January. From reminders.md
- INV-207: courtesy note, not approved. Since 8 January. From reminders.md
- company.md: one thing still to ask (who stands in for Mira). Since 8 January
**Due today**
- customer-support-desk: first date 11 January. From setup.md
**Coming up**
- cash-forecast: 12 January. From setup.md
- chase-unpaid-invoices: 15 January (done 8 January, plus one week). From this chat
17 jobs are not set up.

Which one do you want to do now? You can also stop here.

**Person:** Stop here.

**AI:** Fine. Nothing was sent or changed. Keep the texts above: a new chat cannot see this one.

## Chat 2, Tuesday 12 January, a new chat

**Person:** [pastes only run-my-company.md] We did the set-up and the invoices. Morning brief please.

**AI:** I cannot see the earlier chat, so I do not know what waits or what is due, and I will not guess. Can you paste company.md, setup.md and the last payment-tracker.csv from it? If they are gone, we do the set-up again.

**Person:** I only have this text. What was due today?

**AI:** I cannot tell you that from this text. Let us set up again: what kind of company is it, what do you sell, and how many people work there?

