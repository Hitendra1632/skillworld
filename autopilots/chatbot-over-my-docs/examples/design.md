# Design (example)

- Documents: doc-leave.md, doc-expenses.md, doc-laptop.md, doc-hours.md (12 sections).
- Split: one passage per `##` section.
- Search: keyword ranking (BM25) in chatbot.py. So few passages need no vector database.
- Answering: top 3 passages go to llama3.1:latest on a local Ollama server, with answer-prompt.md. An answer without a source among those passages is replaced by a refusal.
- Where text goes: nowhere outside this computer.
- Run: `CHATBOT_MODEL=llama3.1:latest python3 chatbot.py "your question"`. Without the variable it quotes the closest passage and says so.
