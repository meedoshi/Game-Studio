# Claude Game Studio

Browser games built entirely in cloud sessions. The owner installs nothing and
may only have a browser, so never ask them to run a command.

## Layout
- `games/<name>/index.html`: one self-contained game (HTML, CSS, JS inline)
- `games/<name>/brief.md`: what the game is and what to keep
- `index.html`: list of games, updated whenever one is added
- `scripts/check.py`: headless browser check

## Rules
- No build step, package manager, CDN or external asset. Draw with canvas or CSS.
- Design for a phone first: touch and mouse, 390x844, text at least 14px.
- Original names, art and mechanics presentation. No copies of other games.
- Before committing, run `python scripts/check.py`. If no browser is available,
  say so; GitHub Actions runs the same check on every push to `main`.
- Never report a game as playtested. A script tapping it is not a person playing.
- Commit and push only when the owner asks.
