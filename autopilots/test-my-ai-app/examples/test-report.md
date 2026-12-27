# Test report

**Score: 20.0% (10 of 50 right).** Two runs gave the same score and the same failed questions.

Time: about 25 ms per question on this computer. Cost per question: 0 (no AI model).

The 50 questions are made up, not real customer questions, so the score says how the app handles these cases, not how often real customers get a right answer.

## Failed questions (40)

q09, q10, q11, q12, q13, q14, q15, q16, q17, q18, q19, q20, q21, q22, q23, q24, q27, q28, q29, q30, q31, q32, q33, q34, q35, q36, q37, q38, q39, q40, q41, q42, q43, q44, q45, q46, q47, q48, q49, q50

## Worst failures

- q37 "Do you pay your staff a living wage?" answers with payment methods.
- q42 "How often should I water a cactus?" gives snake plant advice, which may harm a cactus.
- q24 "Are your plants safe for cats?" answers with delivery time.

## Top 3 fixes, in order

1. When nothing matches, say "I don't know" instead of the delivery answer (aimed at q09-q24, 16 questions).
2. Match whole words and require the topic to fit (snake plant, not any "water") (aimed at q34-q42).
3. Add other wordings (parcel, refund, close, Visa, card) and answer every topic that matches (aimed at q27-q33, q43-q50).

## Run it again after a change

    python3 run_tests.py --bar 90

It exits with 0 when the score is at or above the bar, and 1 when it is below. The bar of 90 is a suggestion. Add --answers to see every answer. It looks for the app at ../app/faq.py; use --app to point elsewhere.
