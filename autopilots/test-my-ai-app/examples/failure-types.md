# What goes wrong

The app was run on 50 questions made up from its code (you had no real past questions). Cost: nothing, it runs on your computer. 40 of 50 answers were wrong. Question ids point into test-set.jsonl.

Main cause: when no keyword matches, the app gives the delivery answer. It never says it does not know.

| Group | What happens | Failed | Question ids |
|---|---|---|---|
| off_topic_answered | A question not about the shop gets the delivery answer | 8 of 8 | q09-q16 |
| unknown_shop_fact | A shop question the app has no fact for gets the delivery answer | 8 of 8 | q17-q24 |
| keyword_false_match | A keyword inside another word or meaning picks a wrong answer (waterproof, Payton, cactus) | 9 of 9 | q34-q42 |
| two_questions_one_answer | Two questions in one, only one is answered | 8 of 8 | q43-q50 |
| rephrased_not_understood | A shop question in other words gets the delivery answer | 7 of 9 (q25, q26 are right by luck) | q27-q33 |
| control_plain_keyword | Not a failure: plain questions, kept so a later change cannot break them unnoticed | 0 of 8 | (passing: q01-q08) |
