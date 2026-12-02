# Instructions for AI agents (Claude Code, Codex, Cursor, any)

Before doing anything, read README.md, DECISIONS.md, and TRACKER.md.

- This is a three day hackathon. Demo first: a simple path that works on screen beats a big one that half works. Never fake the model's output.
- Stay inside the product spec in DECISIONS.md. If a request conflicts with it, stop and ask the human.
- Work on a branch and open a pull request. Never push to main. Prelint reviews every pull request.
- Public data only. Save raw downloads to `data/raw/` (it's gitignored) and add a row to `data/sources.csv` for each source.
- No keys or passwords in the repo. They go in `.env`, which is gitignored.
- When a task in TRACKER.md is done, check it off and add proof.
- Write in plain English. No em dashes or en dashes.
