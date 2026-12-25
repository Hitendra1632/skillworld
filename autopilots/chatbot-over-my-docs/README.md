# Chatbot over my docs

Build a chatbot that runs on your computer, answers from your documents with sources, and comes with a test that says how often it is right.

**For:** developer · **Time:** 90 min · **Needs:** code execution, your documents, a language model: a local one, or your own provider account

## Steps

1. **rag-architect** (Jeffallan): Choose how to split, search and answer.
2. **eval-harness-first** (wshobson): Write 20 or more test questions from the documents before building.
3. **rag-architect** (Jeffallan): Build the chatbot and run it locally.
4. **prompt-engineering-patterns** (wshobson): Write the answering instructions.
5. **eval-harness-first** (wshobson): Run every test question and report the scores.

## Works better connected (optional)

- **Notion**: Answers from your current pages. Without it: Asks you to export the pages as Markdown into a folder.
- **Google Drive**: Reads the documents from the folder you name. Without it: Asks you to download the files into a folder.
- **Confluence**: Reads the spaces you name. Without it: Asks you to export the pages into a folder.
- **GitHub wiki or repo docs**: Reads the docs kept with your code. Without it: Asks you to copy the Markdown files into a folder.

## Done when

Every check must hold before the job counts as done:

- `runs-locally`: python3 chatbot.py with one question exits with code 0 and prints an answer. Check it by: run it from the output folder
- `eval-size`: eval-set.jsonl has at least 20 lines with different questions (fewer only if eval-report.md says the documents cannot support 20, and why), and on every answerable line expected_source is a document that exists and contains each must_contain phrase. Check it by: parse the file and search each source document
- `scores-reported`: eval-report.md states answer accuracy and citation rate as counts and percentages that equal a fresh run of evaluate.py. Check it by: run evaluate.py again and compare
- `every-answer-cites`: Every answer in eval-results.jsonl either names a source document that exists or says it is not in the documents. Check it by: check each result line against the document list
- `limits-stated`: eval-report.md names the model or says no model was used, lists every missed question id, and says where document text was sent. Check it by: open the report and compare missed ids with eval-results.jsonl
- `no-secrets`: No output file holds a key, password or access token; chatbot.py reads any of them from environment variables only. Check it by: grep the output folder for key shaped strings and read chatbot.py

## Try it

> Run the chatbot-over-my-docs autopilot on: <folder of documents>
