# Make a documentary

Turn a true story into a 60 to 90 second narrated film, with its sources and photo credits.

**For:** creator · **Time:** 60 min · **Needs:** code execution, a computer with Python 3.9 or newer and ffmpeg

## Steps

1. **content-strategy** (coreyhaines31): Find the angle and check the facts.
2. **cinematic-film** (Moh4696): Write the narration and its timing table.
3. **cinematic-film** (Moh4696): Lay out the timing table.
4. **cinematic-film** (Moh4696): Find archive photos and record each licence.
5. **cinematic-film** (Moh4696): Write the picture credits.
6. **cinematic-film** (Moh4696): Show stills and the first 30 seconds.
7. **cinematic-film** (Moh4696): Make the full film with sound and captions.
8. **cinematic-film** (Moh4696): Write the captions.
9. **social** (coreyhaines31): Write the title, description and one post.

## Works better connected (optional)

- **Google Drive**: Your own photos and notes for the story. Without it: Asks you to put the photos and notes in a folder.

## Done when

Every check must hold before the job counts as done:

- `film-plays`: documentary.mp4 plays, has sound and lasts 60 to 90 seconds. If facts.md starts with 'FILM: not made' and a reason, it passes when there is no .mp4 in the folder. Check it by: ffprobe the duration and streams
- `facts-sourced`: Every date, number, name and quote in the script is in facts.md with a source link that opens. Check it by: match each against facts.md and open the links
- `pictures-credited`: Every picture in the film is in credits.md with source, author and licence, or marked as the person's own. Check it by: compare photos.json with credits.md
- `licences-free`: No picture has a missing or non-free licence, except those marked as the person's own. Check it by: read the licence column of credits.md
- `recreations-labelled`: Every recreated document shows its Recreation label on screen. Passes if facts.md starts with 'FILM: not made'. Check it by: look at the stills of each one
- `captions-match`: captions.srt matches the narration word for word and ends before the film does (if facts.md starts with 'FILM: not made', only the words are checked). Check it by: compare with script.json and the duration
- `no-black`: No black stretch is longer than 1 second. Passes if facts.md starts with 'FILM: not made'. Check it by: ffmpeg blackdetect with d=1
- `post-credits`: post.md includes the sources and the photo credits. Check it by: read post.md

## Try it

> Run the make-a-documentary autopilot about: <a true story>
