---
name: 3d-shorts
description: Make complete viral "Imagine you…" 3D-animated YouTube Shorts / Instagram Reels end to end, defaulting to the proven "Real Life, Replayed" formula (warm relatable memories → one bittersweet relationship twist → a 50/50 question about the viewer's own life, 40–55 s). Covers the story and narration script (with Google AI Studio speech tags), cutting the gaps from the generated voice and speeding it to 1.3x, word-timed transcripts, a Three.js 3D world with expressive cartoon characters (blinking eyes, brows, mouth shapes, a full body rig) built in HyperFrames, emotion graphics and captions synced to each word, dense Epidemic Sound music and SFX, a single smooth 60 fps render, and a voice-volume fix after the render. Use it whenever someone wants an "imagine you…", "what if you woke up…" or second-person what-if story Short, a 3D cartoon Short with voiceover, a narration they can paste into Google AI Studio, or to turn a generated voiceover into a finished vertical video, even if they don't say "skill", "HyperFrames" or "Three.js".
---

# 3D Shorts

Turn a one-line "Imagine you…" idea into a finished 1080×1920, 60 fps, **40–55 s** 3D-animated Short. The viewer is "you". The default story shape is the one that has actually performed: **"Real Life, Replayed"**. Warm, relatable memories from the viewer's own life lead to one simple bittersweet twist about a relationship, then a 50/50 question about the viewer's real life. Power-fantasy stories (shock → fame → dark turn) are the second option.

A worked example (the "Imagine You Wake Up 9 Feet Tall" Short) lives in `assets/example/`. **Copy it and adapt it instead of starting from a blank file.** It already contains the whole engine: rendering setup, sets, the character builder, expressions, poses, cameras, overlays, the caption builder and the audio placement.

## Requirements (check once, tell the user what's missing)
- Node.js (for `npx hyperframes`, which downloads on first use), Python 3, and ffmpeg/ffprobe on PATH.
- The Epidemic Sound connector, connected in Claude, for music and SFX. Without it, ask the user to connect it rather than falling back to free sound libraries.
- A Google AI Studio account for the voice (the user generates it themselves and gives you the WAV).
- Before the first render, check if the HyperFrames skills (`hyperframes`, `hyperframes-cli`) are available. Load them for CLI details if they are.

## Pipeline (each step hands a file to the next)

1. **Idea + story** → `narration-google-ai-studio.md`. See `references/story-and-narration.md`.
2. The user generates the **voice** in Google AI Studio (speech) and gives you the WAV.
3. **Tighten the voice**: `python scripts/cut_gaps.py voice_raw.wav video/assets/voiceover.wav`. This cuts every gap to 0.22 s and speeds the read to 1.3×, so a 84 s raw read becomes about 50 s.
4. **Transcribe for word timings**: `npx hyperframes transcribe video/assets/voiceover.wav`, which writes `video/assets/transcript.json`. Fix obvious ASR slips in `build.py`, not in the transcript.
5. **Sound**: search and download Epidemic Sound music and SFX into `video/assets/sfx/`. See `references/sound-design.md`.
6. **Scene**: adapt `scene_template.html` (3D world, characters, shot logic, HTML emotion graphics) and `build.py` (word anchors, shot list, captions, audio clips). See `references/scene-engine.md`.
7. **Check by looking**: `python build.py`, then `npx hyperframes snapshot video --no-browser-gpu --at <mid-time of every shot>`. Read the contact sheets and fix what's wrong. Repeat until every shot reads at a glance. This loop is where the quality comes from (see "Review checklist" below).
8. **Render once**: `npx hyperframes render video --fps 60 --workers 2 -o raw.mp4`. Run it in the background with `scripts/render_progress.sh` as a monitor if the user wants progress updates. See `references/render-and-delivery.md`.
9. **Deliver**: run loudnorm or a voice boost (`scripts/voice_boost.py`), then put the MP4 in the production folder.

Project layout per video:
```
productions/<date>-<slug>/
  narration-google-ai-studio.md
  scene_template.html   # copied from assets/example, then adapted
  build.py              # copied from assets/example, then adapted (reads transcript, writes video/index.html)
  video/                # HyperFrames project: index.html, compositions/captions.html, assets/{voiceover.wav,transcript.json,sfx/}
  <Title>.mp4
```
Start the `video/` folder with `hyperframes.json` and `package.json` from `assets/example/`.

## What actually performed (read this before picking an idea)

Real numbers from the channel (2026-12): **"Imagine You Restart at 5"** got ~20K views on Instagram, with lots of comments and shares. Every other video (9 ft tall, IQ 10,000, The Number, Last Man…) got 1K–3K. On YouTube, everything stays at 1K–3K. The full breakdown is in `strategy/11-why-restart-at-5-worked.md`. It wasn't the most produced video: it had the fewest shots and sounds. It won on **idea + feeling**:
- **The viewer's real life, not a superpower.** Grandma alive, mom young, the bully, the embarrassing moment, the coin you didn't buy, Sundays you wasted. Each line is a "that's so me" memory.
- **Warm, then bittersweet, never scary.** Nostalgia → wins → "Life is perfect. Until…" → a quiet loss. People *send* things that move them, not things that scare them, and Instagram ranks Reels by watch time, likes per reach and **sends per reach**.
- **One simple twist about a relationship** ("your best friend walks past you, because you never became the person he met"). No lore.
- **A 50/50 question about the viewer's own life**, one they can answer with a story ("YES for my grandma 😭 / NO, my kids").
- **A built-in person to send it to** (best friend, mom, sibling).
- **Short: 44 s and 160 words.** Our 76–86 s videos with ~300 words lose people.
- **The premise is readable in 1 second on mute:** "AGE 25 → AGE 5 ⏪ REWINDING…", then a 2–4 word label on every beat ("GRANDMA IS ALIVE", "NOT THIS TIME 😎", "LIFE: PERFECT ✅"), and a YES/NO card at the end.
- **Bright, cozy, cute:** daylight kitchens, classrooms, gardens and cafés; a big-headed kid and a grandma; ~2.2 s per shot, so each beat lands.

On YouTube, the feed decides in 1–2 s ("viewed vs. swiped away") and by % watched. So keep it ≤ 45 s, make the first frame self-explanatory, and end on a line that loops back to the start.

## What makes these Shorts work (general rules)

- **First 3 seconds = a feeling and a question.** Open on a striking image of "you" in the situation plus a label or counter that explains the premise (AGE 25 → 5), not on a title.
- **Second person, present tense, short sentences.** Every line is something happening to *you*. The 1.3× speed-up makes it feel urgent.
- **Escalation, then a turn.** Real-life replay: wish → wish → wish → "Until…" → loss → question. Power fantasy (second choice): shock → fun/fame → "But…" danger turn → twist → question.
- **Design the top comment first.** Write the comment you want pinned ("bro is still growing 💀") and make the script set it up. End on a genuine 50/50 choice ("keep it… or go normal forever?") so both sides argue.
- **Real facts as anchors** (Robert Wadlow 8'11", died at 22) make fiction feel true. Fact-check them.
- **A cheeky joke is fine, explicit is not.** "Yes… that too." plus a smirk and a wink is YouTube-safe.
- **One image per sentence.** Each sentence gets its own shot or visual beat, timed to its words.

## Quality bar for visuals (things that looked bad before and were fixed)

- **Environments sell the video.** Build real, furnished sets (walls with texture, floors, windows with sun, props, posters, a rug, lamps), not empty boxes. Use soft PBR lighting: an environment map, a hemisphere light, a shadow-casting sun and ACES tone mapping. A flat toon look with inked outlines reads as cheap.
- **Characters need faces.** Use big 3D eyes with visible irises, pupils and highlights, eyelids that blink and widen, brows that move, and a mouth shape per emotion. Use thick, rounded limbs and real hands and feet. Thin limbs look like a mannequin.
- **Scale must be real.** The 9 ft character is actually 2.74 m tall (the builder solves leg length from the target height). Indoors, a solver bends him until his head clears the 2.45 m ceiling, so he never clips through it.
- **Cameras show faces.** Put close-up cameras relative to the character's facing direction (`rel(h, …)`), not at fixed world points. Fixed points end up behind the head or inside walls.
- **Graphics carry emotion.** Use a height meter, "BANG!" and "RIIIP!" comic text, a view counter, notification cards, a certificate, a DM counter with hearts, an ECG line with BPM, a comparison bar chart, "DIED AT 22", and a final two-button question. Keep them in the top third, and keep captions at about y 1290.

## Review checklist (run on every contact sheet)

For each shot, ask:
- Does the beat read **on mute** (the picture plus a 2–4 word label)?
- Is a face close-up shot from about 0.8 m at fov 40? At 0.4–0.6 m the cartoon heads look stretched.
- In portrait the frame is only about 30° wide at fov 50. Is everything that matters within ±15° of where the camera looks?
- Can I see the character's face, and does the expression match the line?
- Is anything clipping through a wall or ceiling?
- Is the camera inside a wall or behind a head?
- Is an overlay covering the face?
- Is the set lit, and is it the right time of day?
- Does the sentence's key word have its visual?
- Are captions readable?

A shot that throws an error leaves the previous frame on screen. If a snapshot shows the wrong scene, look for a JS error in that shot's branch first (for example, a variable used after you moved it).

## Hard-won rules

- **Sound:** Epidemic Sound only, and a lot of it (50–65 clips for a 55 s Short). Tie every clip to something on screen. Never use cheap gimmicks (cartoon boings, error buzzers, glitch noise). Drop the music out hard at the dark turn.
- **Mix the voice hot from the start.** Creators always ask for "voice louder, not the effects". If they ask after the render, use `scripts/voice_boost.py` (no re-render, effects unchanged).
- **Render exactly once.** Do all checking with snapshots. If one shot breaks after the render, render only that range (`--start/--end`) and splice it in with ffmpeg rather than re-rendering everything.
- Say up front how long the render takes. With the default GPU mode and `--workers 2`, it runs at about 1.6 frames/s: 76 s at 60 fps (4,555 frames) took 48 minutes of capture. Don't pass `--no-browser-gpu` to render; it's fine for snapshots.
- **AI Studio can read any tag aloud,** even `[whispering]`. After transcribing, always scan for tag words and cut them out with silencedetect boundaries.
- **Reusable helpers** from the Save One production (`productions/2026-12-02-save-one/parts/tail.js`):
  - `ik()`: two-bone arm IK, so hands really hold phones, bottles, passes and each other.
  - `gaze()`: head and eye look-at.
  - `crowdRun()` and `panic()`: crowds running in panic.
  - `skyFx()` and `embers()`: missile trails and horizon flashes that auto-face the camera, plus floating embers.
  - `sunglasses()`, `passCard()` and `carX()`: props, plus cars with open doors and hazard lights.
  - Copy them instead of re-writing.
