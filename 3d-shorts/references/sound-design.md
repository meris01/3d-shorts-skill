# Sound design (Epidemic Sound)

Use the Epidemic Sound connector: `SearchSoundEffects` / `SearchRecordings` → `DownloadSoundEffect` / `DownloadRecording` (MP3). Then download the signed URLs with curl into `video/assets/sfx/<short-name>.mp3`.

Download tips:
- The CDN can be slow. Run the downloads in parallel in the background with retries.
- Afterwards, check every file with `ffprobe`. A 0-byte or 0 s file means it failed, so request a fresh URL and download again.
- Don't copy signed URLs through shell heredocs with complex quoting. Write a list file (name + URL per line) with a file-writing tool and loop over it.

## Music
- **"Real Life, Replayed" (default):** a warm, nostalgic track for the wishes (soft piano/guitar, light pulse), a hard drop to silence on "Until…", then soft sad piano or strings for the loss and the question. No horror stingers or braams here; the emotion comes from the quiet. Use soft foley (kitchen sizzle, school bell, birds, café murmur, a door chime) more than cinematic hits.
- **Fun/power phase:** confident hip-hop with no vocals (search "confident swagger hip hop beat fun", filter `vocals:false`). Use FULL, or the INSTRUMENTS stem if it clashes with the voice.
- **Dark phase:** a dark ambient drone (search "dark suspense cinematic drone tension"), INSTRUMENTS stem.
- Start the music under the "Today…" reveal and cut it hard at "But that night". Bring in the dark track there with a low boom.
- Typical levels: fun bed 0.27, dark 0.42, voice 1.0 (mix the voice hotter; see `render-and-delivery.md`).

## Effects (about 60 clips for 55 s)
Place each effect on its trigger word with `tr(name, start, dur, vol, ms, fin, fout)` in `build.py`. Useful searches:
- **Ambience beds:** "morning birds suburban ambience", "night city ambience quiet".
- **Body and room:**
  - "head hit ceiling thud" plus "Car, Hand Or Body Part Hit, Rub Ceiling"
  - "debris plaster falling dust small", "bed creak springs"
  - "clothes fabric rip tear" (use a short and a long version layered)
  - "door frame wood creak squeeze", "heavy giant footsteps"
  - "knee joint crack", "heartbeat slow heavy", "man swallow gulp" (the real one, not cartoon)
- **People:** "woman scream short", "women ooh crowd impressed", "female impressed wow", "crowd cheering excited".
- **Phone and social:** "phone camera shutter" (single and burst), "notification ping" (stack 5 of them rising in volume for a counter), "phone vibrate ringing", "keyboard typing".
- **Hype:** "victory fanfare orchestra", "confetti cannon", "basketball dunk rim net".
- **Cinema glue:** "whoosh medium transition" on cuts, "cinematic sub boom low hit", "cinematic dark sting horror hit", "riser tension build". For a riser, start partway in (`ms`) so its peak lands on the reveal word.

To find where an effect's hit is (so you can align it), print sample peaks with ffmpeg:
`ffmpeg -i dunk.mp3 -af "astats=metadata=1:reset=0.1,ametadata=print:key=lavfi.astats.Overall.Peak_level" -f null -`

Avoid: cartoon boings, error buzzers, glitch noise, and the bundled/free libraries. Creators notice cheap sounds immediately.
