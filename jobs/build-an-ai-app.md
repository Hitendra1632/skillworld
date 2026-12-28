# skillworld job: Build an AI app

Workflow `build-an-ai-app`, version 1.0.0.

Build a chatbot over your documents, give it one task, test it, protect it, put it online and then cut what it costs. This is several jobs in a row (2 weeks, about 1 hour a day).

Do the stages in order. For each job named in a stage, get its file the same way you got this one (`jobs/<name>.md`) and follow it.
Reuse earlier answers and results, never ask twice, and never invent what is missing. Where a stage says STOP, ask and wait; after the other stages, show the result and carry on only when the person says so.
A plan or a draft is not proof that something was done. If the chat ends, the person says which stage they reached.

STAGES
1. Answer from documents. Feed `app_idea` to audience and docs_folder. Ask for model_choice; never put a key in chat. Save the whole output folder with the documents and answer-prompt.md; chatbot.py needs them.
   - Use job `chatbot-over-my-docs`.
   STOP and ask: Continue, revise, or skip the next one (do one task)?
2. Do one task. Ask which one task the app should do beyond answering; feed it to task. Copy chatbot.py, its documents and answer-prompt.md beside agent.py as a read-only tool: this is the app folder from now on. Ask for access and stack. Skippable if answering is enough.
   - Use job `build-an-ai-agent`.
   STOP and ask: Continue, revise, or skip the next one (test it)?
3. Test it. Test the agent, or chatbot.py if the agent was skipped. Feed its run command to how_to_run and the misses in agent-report.md or eval-report.md to the failure groups. Ask for good_answer and real_questions; label made-up questions as made up. After a fix, say the score is on questions the fix has seen.
   - Use job `test-my-ai-app`.
   STOP and ask: Continue, fix the app first, revise the test, or skip the next one (protect it)?
4. Protect it. Only on a test copy the person owns: ask ownership first. Feed build-an-ai-agent/tools.md to reach and test-my-ai-app/run_tests.py as the normal-use test. With no agent, test chatbot.py for tricks hidden in documents.
   - Use job `guard-my-ai-agent`.
   STOP and ask: Continue, revise, or skip the next one (put it online)?
5. Put it online. First, after a yes, apply guard-my-ai-agent/guards.diff to the app folder: until then only the test copy is protected. Show what still gets through in after.md. If the app is only a command, add a small web page with a health address. Feed the app folder to project_path and run_tests.py to the checks. Ask for host. Nothing goes to production without a yes.
   - Use job `deploy-my-app`.
   STOP and ask: Continue, revise, or skip the next one (cut the bill)?
6. Cut the bill. Only when the app calls a paid model and has real usage: ask for a usage export or logs and the bill for the same period; without them, stop and come back later. Feed the app folder to code and test-my-ai-app/run_tests.py to quality.
   - Use job `cut-my-ai-bill`.
   STOP and ask: Are you done, or should this be revised?

FINAL CHECK
Each job's own final check, then tell the person which stages are done, skipped or still open.
