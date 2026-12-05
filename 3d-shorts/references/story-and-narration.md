# Story and narration

Two story shapes. **Use A by default**, because it's the one with real results ("Restart at 5": ~20K Instagram views vs 1K–3K for everything else; see `strategy/11-why-restart-at-5-worked.md`). Use B only when the user asks for a power fantasy.

## A. "Real Life, Replayed" (default)

### Idea test (all must be yes)
1. Is it about the viewer's **own real life** (childhood, family, grandparents, school, first love, best friend, money regrets, wasted time), not a superpower or lore?
2. Can the premise be shown in **1 second** with one picture + one number or label ("AGE 25 → AGE 5 ⏪", "1 DAY LEFT", "MOM · AGE 27")?
3. Are there **4–6 universal "that's so me" memories** to replay or fix?
4. Is the payoff **one simple, bittersweet twist about a relationship** that anyone gets on first listen? (A logical cost, like the butterfly effect, not a monster or a secret organisation.)
5. Is the ending question a **real 50/50 about the viewer's life**, one people answer with a personal story?
6. Is there **one specific person they'll send it to** (best friend, mom, sibling, partner)? Name them in the script's header.
7. Is the tone **warm → bittersweet**? Avoid horror, gore, sexual edge or real-world politics as the main engine; those get watched but not sent.

### Beat sheet (140–170 words → 40–50 s after the 1.3× speed-up)
1. **Hook** (1–2 lines): the premise plus the "but": "Imagine you wake up… and you're five years old again. But you remember your whole life."
2. **Warm wishes** (4–6 short lines, one per shot, each with a 2–4 word label on screen):
   - family ("Your grandma is still alive. She's making your favorite food.");
   - school/status ("you know every answer");
   - fixing a pain ("that embarrassing moment… this time it never happens");
   - money ("you know which coin will explode");
   - time ("every Sunday with grandma").
3. **"Life is perfect. Until…"** One line, then drop the music.
4. **The loss** (1–2 lines, slow): "He walks in… looks right at you… and walks past."
5. **The reason** (1 line, whispered): "Because you changed everything… you never became the person he met."
6. **The question** (1 line, slow, with a YES / NO card): "So… would you restart your life… if it meant losing everyone you met the first time?"

Don't explain the twist early. Don't add a part 2 unless the question genuinely needs one. A question that's complete on its own gets more comments than a cliffhanger.

### Script header (fill in before writing)
```
PREMISE IN 1 SECOND (picture + label): ...
4–6 MEMORIES (one line each):          ...
THE RELATIONSHIP TWIST (one sentence):   ...
THE 50/50 QUESTION:                      ...
WHO THEY SEND IT TO:                     ...
DREAM TOP COMMENT (a personal story):    ...
PINNED COMMENT:                          ...
```

## B. Power fantasy (second choice)

### Idea test
- Can it start with "Imagine you…", with the viewer as the hero?
- Is there a visual shock in the first line (big, physical, instantly drawable)?
- Is there a power/fun phase (fame, money, records, being admired)?
- Is there a real-world fact or a clear cost that turns it dark?
- Does it end on a choice with no obvious answer?
- Can you keep it **under 55 s and 200 words with zero lore**? If you need to explain rules, cut it.

### Beat sheet (about 160–200 words)
1. **Hook**: the impossible situation plus one sensory detail. "Imagine you wake up… and your feet are hanging off the end of the bed."
2. **Reality check**: "Yesterday you were just a normal bro. Today… you're nine feet tall."
3. **Physical comedy / shock** (3–4 quick sentences): what breaks, who screams.
4. **Escalation into power** (4–6 sentences): numbers, status, respect.
5. **Cheeky beat** (optional, one line): a wink, never explicit.
6. **The turn**: "But that night… something feels wrong."
7. **Fact twist**: one real fact, said slowly. "He died at twenty-two."
8. **Kicker**: one whispered line that makes it worse.
9. **Question**: "So… would you keep X… or Y forever?" Tie it back to real life if possible.

Lower performers to learn from:
- IQ 10,000 had too much lore (739, the notebook, a portal, a reset).
- Last Man was horror, 86 s long.
- The Number was edgy, so people won't send it to family.
- 9 ft tall had no personal stake.

## Writing rules (both shapes)
- Simple words, short lines, second person, present tense. If a 12-year-old can't follow it on the first listen, rewrite it.
- One image per sentence. Every line must be drawable.
- Hold the payoff for the last 10 seconds; raise the stakes every few seconds.

## Google AI Studio speech format
Write a file with two parts:

**Style** (paste into the style box): describe the narrator and the emotional arc. Example:
"Warm, calm storyteller, close to the mic, like talking to a friend at night. Soft and amazed at the start, playful and proud in the middle, slow and quiet near the end. Whisper the last two lines."

**Narration**: the script with inline tags. Prefer the tags that are usually silent: `[softly]`, `[warm]`, `[laughing]`, `[sigh]`, `[nervous]`. AI Studio has read `[shocked]`, `[excited]`, `[serious]` and even `[whispering]` out loud, so always scan the transcript and cut any spoken tag. Keep `…` and `—`, because they create natural pauses.

Also add:
- a **plain-text version** without tags, so the user can proofread it;
- a **fact-check** section when facts are used;
- **tips**: type `<` to see the supported tags, and export as WAV.

Always let the user review and edit the narration before they generate the voice. Fold their beats in and rewire the twist so it still lands.

## Titles, caption, pinned comment
- **Titles:** 3–5 options, under 60 characters. Lead with the premise in the "Imagine…" series format; add one emotional or "send this" option. A title that reads well in a DM preview helps shares.
- **Caption:** repeat the question and name the person to send it to ("Send this to your best friend 💛").
- **Pinned comment:** a personal answer that invites stories ("I'd restart just for one more Sunday with my grandma… you?"), or a rewatch clue if the video hides one.
