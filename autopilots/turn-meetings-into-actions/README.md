# Turn meetings into actions

From a recording or transcript, get who does what by when, each tied to the words that were said.

**For:** pm · **Time:** 20 min · **Needs:** code execution, a transcript, or an OpenAI account set up on your computer to make one

## Steps

1. **transcribe** (davila7): Get a clean text of the meeting.
2. **planning-and-task-breakdown** (addyosmani): Pull out the promised actions, who owns them and when.
3. **doc-coauthoring** (anthropics): Write a short recap people will read.
4. **planning-and-task-breakdown** (addyosmani): Prepare the tasks for your task tool without creating them.

## Works better connected (optional)

- **Zoom or Google Meet transcripts**: Uses the transcript your meeting tool already made, with speaker names. Without it: Asks you to attach or paste the transcript file.
- **Google Calendar**: Checks dates against your calendar. Without it: Works out dates from the meeting date you give.
- **Notion, Linear or Todoist**: Spots tasks that already exist and can add drafts after you say yes. Without it: Gives you a list of drafts to copy in yourself.

## Done when

Every check must hold before the job counts as done:

- `every-action-complete`: Every row of actions.csv has an owner or [ADD] and a due date (YYYY-MM-DD) or [ADD]. Check it by: read actions.csv with a script
- `quotes-verbatim`: Every quote in actions.csv appears word for word in transcript.txt on the line number given. Check it by: script: quote is a substring of that line
- `owners-grounded`: Every owner other than [ADD] is a name that appears in transcript.txt or in the people input, or was given by the person at a checkpoint. Check it by: search both, and the person's checkpoint replies, for each owner name
- `dates-explained`: Every dated action has non-empty said_when words that appear in its quote or in transcript.txt (or is 'from you' for a date the person gave at the checkpoint), and no due date is before meeting_date. Check it by: script comparing said_when with the transcript and due with meeting_date
- `same-actions`: meeting-recap.md and task-drafts.md list every action id from actions.csv and no others. Check it by: grep the ids A1, A2, ... in all three files
- `nothing-created`: task-drafts.md says 'Drafts, not created', or lists each created item next to the person's yes. Check it by: read task-drafts.md and the run record

## Try it

> Run the turn-meetings-into-actions autopilot on the attached transcript. The meeting was on <date>.
