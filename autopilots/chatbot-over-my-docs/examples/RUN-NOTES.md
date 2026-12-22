# RUN-NOTES: chatbot-over-my-docs

The company, handbook and questions are made up. The person's yes at the design checkpoint and their check of the questions are simulated. The questions were written before chatbot.py, and answer-prompt.md was not tuned on them.

## done_when checks tested with tools
- runs-locally: PASS (`python3 chatbot.py "How many paid leave days do I get?"` exit 0, with llama3.1:latest).
- eval-size: PASS (23 different questions; a script found every must_contain phrase in its source file).
- scores-reported: PASS (two runs of evaluate.py gave the same results file, 23/23 and 20/20).
- every-answer-cites: PASS (20 answers name a doc-*.md file, 3 say it is not in the documents).
- limits-stated: PASS (model, missed ids and where text went are in eval-report.md).
- no-secrets: PASS (no key or token in any file; chatbot.py uses only CHATBOT_MODEL from the environment).

## Not tested
Provider-hosted models, vector search, large or scanned documents, and the Notion, Google Drive, Confluence and wiki connections.
