# Render and delivery

## Before rendering
- Run `npx hyperframes check video` and expect 0 errors. Warnings about Studio lanes or file size are cosmetic.
- Snapshot the middle of every shot with `--no-browser-gpu`, because that is the path the render uses, and review the frames.
- Time a 2 s sample to estimate: `npx hyperframes render video --start 14 --end 16 --fps 60 --workers 1 -o bench.mp4`, then frames × seconds per frame. Tell the user the estimate.

## Speed facts (laptop CPU, integrated GPU)
- The render workers draw WebGL with SwiftShader on the CPU. That beat forcing `--browser-gpu` (2.5× slower, because ReadPixels stalls on the integrated GPU) and beat `--gpu` encoding (encoding is only about 4% of the time).
- Use `antialias:false`, a 75% internal resolution (810×1440 stretched by CSS), and canvas textures uploaded once per page. Together these give about 38% faster capture with no visible loss on a phone.
- 1–2 workers is the sweet spot. Using 4 starves them. Splitting into parallel chunks doesn't help, because the CPU is already saturated.
- Measured: a 55 s Short at 60 fps (3,219 frames) with PBR, shadows and crowds took about 70 minutes with `--workers 2`. Busy city shots cost about 1.3 s per frame, interiors less.

## The single render
```
npx hyperframes render video --fps 60 --workers 2 -o raw.mp4 > render.log 2>&1   # run in background
bash scripts/render_progress.sh render.log                                          # as a monitor: 20/40/60/80% + DONE/ERROR
```
The trace line `"framesCompleted":N` is the real progress. The `pct` in `@hf-progress` includes setup steps, so it looks ahead of the frames.

## Audio finishing
- Default delivery: `ffmpeg -i raw.mp4 -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -movflags +faststart <Title>.mp4`.
- **Voice louder, effects unchanged** (the most common request): `python scripts/voice_boost.py <Title>_original.mp4 video/assets/voiceover.wav <Title>.mp4 --gain 2.6`. This lands about +7 dB on the voice. Don't apply loudnorm afterwards, because that would pull the effects down. Always boost from the original file, never from an already boosted one.
- Better still, mix the voice hotter in `build.py` from the start.

## Fix one shot without a full re-render
Render only the broken range with `--start/--end`. Then splice it into the full video with an ffmpeg trim/concat filter, keeping the original audio.

## Sending to a phone
Many chat and file tools cap uploads around 30 MB. A 55 s 60 fps Short is about 38 MB. Either give the file path and suggest sending it as a *Document* in WhatsApp (so it isn't recompressed), or make a 720×1280 copy at about 3 Mbps with ffmpeg two-pass encoding.
