---
name: new-game
description: Turn a game idea into a playable single-file browser game. Use when the owner describes a new game.
---

1. Ask one round of up to four questions: core action, goal and failure, feel,
   visual style. Offer a default for each. Skip what the idea already answers.
2. Write `games/<name>/brief.md`: the owner's words, the first minute of play,
   the difficulty curve, what is left for later. Wait for approval.
3. Build `games/<name>/index.html` following CLAUDE.md. Include start,
   playing and game-over states, with restart.
4. Add a link in the root `index.html`.
5. Run `python scripts/check.py`, look at the screenshots, fix what is wrong.
6. Report what was built, what was checked, what was guessed.
