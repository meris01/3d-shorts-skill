# 3D Shorts: a Claude Code skill

Make complete "Imagine you…" 3D-animated YouTube Shorts and Instagram Reels end to end with Claude Code:

- **Story and narration script:** written for Google AI Studio speech.
- **Voice cleanup:** cuts the gaps out of the generated voice and speeds it up.
- **Captions:** word-timed captions and emotion graphics.
- **3D world:** a Three.js scene with expressive cartoon characters (blinking eyes, brows, mouth shapes, tears, blush, a full body rig), built in [HyperFrames](https://hyperframes.heygen.com).
- **Sound:** dense Epidemic Sound music and SFX.
- **Output:** one smooth 60 fps render (1080×1920), plus a voice-volume fix afterwards.

The skill defaults to the **"Real Life, Replayed"** formula, the one that performed best in testing:

1. Warm, relatable memories.
2. One bittersweet twist about a relationship.
3. A 50/50 question about the viewer's own life.
4. A runtime of 40–55 seconds.

## Install

Copy the `3d-shorts` folder into one of these:

- your project's `.claude/skills/` folder, for one project only
- `~/.claude/skills/`, for all your projects

```
git clone https://github.com/meris01/3d-shorts-skill.git
cp -r 3d-shorts-skill/3d-shorts ~/.claude/skills/
```

Then ask Claude Code something like *"make an Imagine you wake up 5 years old again Short"*, and the skill loads automatically.

## Requirements

- [Claude Code](https://claude.com/claude-code)
- Node.js, which runs `npx hyperframes`
- Python 3
- ffmpeg and ffprobe on your PATH
- The Epidemic Sound connector in Claude, for music and SFX
- A Google AI Studio account; you generate the voice there and give Claude the WAV

## What's inside

```
3d-shorts/
  SKILL.md                 the pipeline, quality rules and review checklist
  references/              story & narration, 3D scene engine, sound design, render & delivery
  scripts/cut_gaps.py      cut silences and speed up the voice
  scripts/voice_boost.py   raise the voice over the music after rendering
  scripts/render_progress.sh
  assets/example/          a full worked example (scene template, build script, narration)
```

## Pipeline

1. **Idea and narration:** Claude writes `narration-google-ai-studio.md`.
2. **Voice:** you generate the voice in Google AI Studio and give Claude the WAV.
3. **Edit:** Claude cuts the gaps (1.2× speed by default) and transcribes the voice for word timings.
4. **Sound:** Claude picks the music and SFX from Epidemic Sound.
5. **Build:** Claude builds the 3D scenes and shots, then checks snapshots of every shot and fixes the framing.
6. **Render:** Claude renders once at 60 fps, then boosts the voice and makes a phone-sized copy.
