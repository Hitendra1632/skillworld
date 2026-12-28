# How often the chatbot is right

| Score | Result |
|---|---|
| Accuracy | 23 of 24 (95.8%) |
| Citation rate (names the expected file) | 20 of 21 answerable (95.2%) |

**Model:** no model was used. The chatbot quotes the best matching line. These scores say nothing about how a model would do.
**Where document text was sent:** nowhere. Everything ran on this computer.
**Size:** 24 questions: 21 answerable, 3 not. All were written by the builder, not by real members.

## Missed (1)
- **e15** "What do I need before using the laser cutter?" was refused. The words "before" and "using" are not in the laser line, so it fell under the refusal limit.

## Read with care
A right phrase is a rough test. The limit for refusing (half of the question's important words) was a first guess and was not tuned on these questions.
A question outside this set, "Can children come?", was also refused although the documents cover children. Expect more misses of this kind.

## Fix first
1. Short or loosely worded questions being refused (e15).
2. Add refunds.md: refund questions are refused until then.

Run a question: `python3 chatbot.py "When do you open?"`. Run the test: `python3 evaluate.py`.
