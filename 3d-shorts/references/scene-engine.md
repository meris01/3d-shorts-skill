# Scene engine (assets/example/scene_template.html + build.py)

## Contents
1. How the page is wired
2. build.py: anchors, shots, captions, audio
3. World building
4. Characters: `human()`, `expr()`, poses
5. Shot logic and cameras
6. HTML emotion graphics
7. Pitfalls we already hit

## 1. Wiring
- `build.py` reads `video/assets/transcript.json`, computes word times `E{…}`, a shot list, captions and `<audio>` clips. It replaces `__END__`, `__DATA__`, `__AUDIO__`, `__RW__` and `__RH__` in `scene_template.html` and writes `video/index.html`, plus `video/compositions/captions.html`.
- Page structure:
  - a `<canvas id="world">` for Three.js (r184 via jsdelivr ESM);
  - `#ovl` for HTML overlays animated by one paused GSAP timeline (`window.__timelines.main`);
  - the captions sub-composition;
  - the audio clips.
- The GSAP timeline tweens a `clock` from 0 to END and calls `host.render(t)`. All 3D is a **pure function of t**, because frames are rendered out of order by several workers. Never keep state between frames except caches.
- `window.__hf.buildReady[...]` resolves after the first render, so HyperFrames waits for the scene.
- Canvas textures are uploaded on the first 3 renders of each worker page (`host.__n`). `redraw()` flags its own texture. This avoids the black-texture bug in render workers and keeps frames fast.

## 2. build.py
- `at("phrase")` returns the start time of a word sequence. Pass `after=` to pick a later occurrence. Fix ASR slips (for example "then" → "and") on `WORDS` before anchoring.
- `SHOTS = [(name, start), …]`: each shot usually starts 0.05–0.25 s before its sentence's first word.
- Captions are groups of up to 4 words, broken at punctuation or gaps over 0.22 s. They're dropped before the final question, because the on-screen question card replaces them.
- `tr()` places audio. It clamps to the file length and the video end, and skips missing or 0-length files with a printed "missing" line, so check the output.
- CLI: `python build.py [RW RH]` sets the internal 3D resolution (default 810×1440, which CSS stretches to 1080×1920 and roughly halves the render time).

## 3. World building
- Helpers:
  - `ctex(w,h,draw,rep)` makes procedural canvas textures (wood planks, wall paint, tiles, rug, posters, facades with windows, road, grass, siding, court, certificate, tape measure);
  - `rbox()` makes a rounded box;
  - `M(color, roughness, extra)` makes a MeshStandardMaterial;
  - `mesh()` and `box()` create meshes, with shadows on by default.
- **Lighting:**
  - a PMREM environment from a tiny procedural "room" (no extra imports), `scene.environmentIntensity` about 0.5;
  - a HemisphereLight;
  - one shadow-casting DirectionalLight (`setSun()` re-aims its shadow box at the current set);
  - ACESFilmic tone mapping.
  - Per-set presets: house day, house night (blue moon), city, yard night (porch light).
- **Sets live side by side in one scene** (house at the origin, backyard behind it, city at x=60 with a plaza stage at the north end and a park court at the south end). `setWorld(set, night)` toggles groups, sky colours, stars and day/night facade textures (only when they change).
- Build rooms from thin boxes with real openings (the window cut-out lets the sun cast its frame on the floor; the doorway has a real opening). Keep cameras inside rooms.

## 4. Characters
`human({h, headR, skin, shirt, pants, hair, hairStyle: short|long|bob|bald, fem, beard, bun, eye, shorts, longSleeve, bigHands})` returns a rig:
- **Hierarchy:** `g` (feet on the ground) → `hips` → `spine` → `chest` → `neck` → `head`. `arms[i].{sh, el, hand, sleeve}`, `legs[i].{hp, kn, ft, shoe, bare}`, `props` (attached to the right hand).
- **True height:** leg length = h − torso − neck − head, so a 2.74 m character really is 9 ft.
- **Face:**
  - eyes: a sclera sphere, an iris and pupil that sit *in front of* the sclera surface (otherwise they disappear), and a highlight;
  - eyelids: skin hemispheres rotated by openness;
  - brows: capsules that move and tilt;
  - mouth: a canvas-texture decal on a sphere patch with shapes `neutral, smile, grin, o, scream, frown, smirk, pain, worry, angry`.
- `expr(h, t, {ex, mouth, open, raise, wink, look, noBlink})` drives the eyes, lids, brows and mouth, with automatic blinking.
- **Poses** (call `resetPose` through `show(h)` first):
  - `idle(h,t)` (breathing and sway), `walk(h,t,speed,amp)`;
  - `heroHunch(h,a)`;
  - direct joint rotations: shoulder `rotation.x` negative raises the arm forward, `rotation.z` swings it sideways; elbow `rotation.x` negative bends; hip `rotation.x` negative lifts the leg; knee `rotation.x` positive bends.
- **Ceiling solver:** indoors, after posing, it bends the spine and neck until the head clears the ceiling.
- Hair: "short" is 40-odd curl spheres on a cap (it reads as real hair; cones looked like a helmet).

## 5. Shots and cameras
- One `if (sh.name === …)` branch per shot: show the cast, place and pose them, set expressions and props, then `cam(pos, look, fov, roll, up)`. `p` is the shot progress from 0 to 1, `lt` is the time inside the shot, and `E.word` gives anchor times for motion beats.
- Use `rel(h, base, forward, side, up)` for close-ups, so the camera is always in front of the face whatever the character's rotation.
- When the solver changes the pose, compute the camera in `CAM.after = () => …`. It runs after the solver.
- Overhead lying shot: camera above the bed with `up = (0,0,-1)` so the face reads upright.
- Phones: `phone.lookAt(target)` after the matrices update, so the screen faces the camera or the holder.
- Particles: dust Points from the ceiling, cloth shreds, instanced confetti. Glows: depth-tested emissive spheres (heart, knees) plus a weak point light. Don't use depthTest:false, because it draws through everything.

## 6. HTML emotion graphics
- Patterns: pills, comic text, cards, counters (`counter(id, t, dur, from, to, fmt)`), an SVG ECG stroke-dash draw, a bar comparison, a stamp, and the final question with two buttons.
- Helpers: `pop()`, `slide()`, `flashAt()`.
- On multi-tween layers use `immediateRender:false`, or the first frame can show a stuck overlay.
- Keep text readable for at least 0.5 s plus 0.3 s per word; `hyperframes check` warns otherwise.
- Keep overlays in the top ~620 px, captions at y ≈ 1290, and faces in between.

## 7. Pitfalls already hit (check these first)
- The iris was inside the eyeball, so the eyes looked blank: push the iris and pupil forward.
- The character was 2.45 m instead of 2.74 m: proportions must be solved from height.
- Head through the ceiling: use the solver.
- Camera behind the head after the solver bent the body: use `CAM.after`.
- A variable moved into a closure but still used later threw an error, and the snapshot showed the previous shot: check each branch.
- A fixed camera ended up outside the room or inside a wall.
- Crowds out of frame (portrait frames are narrow; at 5 m the half-width is only about 1.1 m): put extras within about 1.6 m sideways.
- An overlay card covered the face: aim the camera so the head sits below y ≈ 650.
- Heart or knee glows with depthTest off drew huge red balls: keep depth testing on and the glows small.
- Facade colours from random hues looked candy-like: use a brick/cream/terracotta/grey-blue palette.
- The engine's "bob" hair hung below the chin and read as a beard from the front. It's fixed in the Save One `assemble.py`: a back sphere plus side locks. Reuse that patch.
- Closed eyelids still showed the white eye highlight (it pokes through the lid): hide `eye.children[3]` when `open < .3`.
- An open door panel or a passer-by blocked the shot: in run/crowd shots, filter out extras on the camera's side.

## 8. The look that performed ("Restart at 5")
- **Bright, warm, cozy daylight sets:** kitchen, classroom, garden, grandma's living room, café. Save night or red-sky looks for the twist moment only.
- **Cute, readable characters:** a big-headed kid, a grandma with glasses and a grey bun, family members. Expressions you can read at phone size.
- **One idea per shot, about 2 s each,** with medium shots that show the action (holding hands, cooking, the class turning around). Clarity beats speed; 1.2 s cuts are for action, not emotion.
- **A premise counter in the first frame** ("AGE 25 → AGE 5 ⏪ REWINDING…"), then a **2–4 word label on every beat** ("GRANDMA IS ALIVE", "NOT THIS TIME 😎", "+48,000%", "LIFE: PERFECT ✅"). The whole story should work on mute.
- **End card:** the question in big white text plus two buttons (⏪ YES / 💔 NO). Keep it simple.
