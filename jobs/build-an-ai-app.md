# skillworld job: Build an AI app

Workflow `build-an-ai-app`, version 1.0.0.

Build a chatbot over your documents, give it one task, test it, protect it, put it online and then cut what it costs. This is several jobs in a row (2 weeks, about 1 hour a day).

Do the stages in order. For each job named in a stage, get its file the same way you got this one (`jobs/<name>.md`) and follow it.
Reuse earlier answers and results, never ask twice, and never invent what is missing. Where a stage says STOP, ask and wait; after the other stages, show the result and carry on only when the person says so.
A plan or a draft is not proof that something was done. If the chat ends, the person says which stage they reached.

STAGES
1. Answer from documents. Feed `app_idea` to audience and docs_folder. Ask for model_choice; never put a key in chat.
   - Use job `chatbot-over-my-docs`.
   STOP and ask: Continue, revise, or skip the next one (do one task)?
2. Do one task. Ask which one task the app should do beyond answering. Feed that to task. Offer chatbot-over-my-docs/chatbot.py as a read-only tool for looking things up. Ask for access and stack. Skippable if answering is enough.
   - Use job `build-an-ai-agent`.
   STOP and ask: Continue, revise, or skip the next one (test it)?
3. Test it. Test the agent, or chatbot.py if the agent was skipped. Feed its run command to how_to_run and the misses in agent-report.md or eval-report.md to the failure groups. Ask for good_answer and real_questions; label made-up questions as made up.
   - Use job `test-my-ai-app`.
   STOP and ask: Continue, revise, or skip the next one (protect it)?
4. Protect it. Only on a test copy the person owns: ask ownership first. Feed build-an-ai-agent/tools.md to reach and test-my-ai-app/run_tests.py as the normal-use test. With no agent, test chatbot.py for tricks hidden in documents.
   - Use job `guard-my-ai-agent`.
   STOP and ask: Continue, revise, or skip the next one (put it online)?
5. Put it online. Feed the app folder to project_path and test-my-ai-app/run_tests.py to the checks before deploying. Show what still gets through at the top of guard-my-ai-agent/after.md first. Ask for host. Nothing goes to production without a yes.
   - Use job `deploy-my-app`.
   STOP and ask: Continue, revise, or skip the next one (cut the bill)?
6. Cut the bill. Only when there is real usage: ask for a usage export or logs and the bill for the same period; without them, stop here and come back later. Feed the app folder to code and test-my-ai-app/run_tests.py to quality.
   - Use job `cut-my-ai-bill`.
   STOP and ask: Are you done, or should this be revised?

FINAL CHECK
Each job's own final check, then tell the person which stages are done, skipped or still open.
