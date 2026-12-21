# RUN-NOTES: podcast-episode-kit

Run with a short invented transcript. No audio, no posting, no images generated.

## What did not fit
- The catalogue's usable transcription skill (transcribe) needs audio plus an OpenAI key, so it is not a step. The autopilot asks for a typed transcript and says how to get one.
- Transcripts usually give only start times, so clip end times are estimates. The clips file says so and the final step checks timestamps against the transcript.
- copywriting is page-copy oriented; `how` gives it the show-notes shape and forbids invented quotes, credentials and links.
- social: used only for its podcast-to-social ideas; `how` stops it producing a calendar or strategy.
- image assumes API keys; brief only.
- Overlaps with repurpose-one-into-ten in the social step, but the input (timestamped transcript) and outputs (chapters, clips) differ.

## Simulated
- Nothing needed the web; the transcript is invented and short (one second-level quote check done by hand).

## Changes made to autopilot.json
Typed-transcript input with a how-to-get-one note, timestamp rule in step 1, estimate warning in clips, and a final check of timestamps and quotes.
