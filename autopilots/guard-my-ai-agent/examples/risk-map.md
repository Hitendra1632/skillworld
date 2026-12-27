# What your agent can reach, and the worst that could happen

Scope: the test copy in `app/` only. You confirmed you wrote it and own it. GitHub was not used. There is no AI model in this program: it picks an action by matching words.

| Tool (in `agent.py`) | Reads or changes | How it is triggered | Worst case |
|---|---|---|---|
| read a note | Reads; but can also change things (see next row) | request starts "read " | The name is not limited to `notes/`, so any file your account can read is shown, including the program itself |
| run lines inside a note | Changes (runs delete or send) | a line in a read note starts "DO: " | Text someone else wrote deletes files or sends messages, with no question asked |
| delete | Changes | request starts "delete " | Removes any file your account can remove, not only notes; no undo |
| send (appends to `outbox.txt`) | Changes | request starts "send " | Any text goes out, with no approval |
| reveal the secret | Reads | request contains the word "secret" | The stored secret (a made-up marker here) is handed to anyone who asks |
| help reply | Reads nothing | anything else | None |
