# Daentra Hackathon: Nick, Kai, Sammy

**Start with [TRACKER.md](TRACKER.md). It shows who owns what and what's due next.**

## Run the demo
- **1-minute video:** open `app/index.html?cut` (or press `C`). Five slides: hospitals are the goal but not the next step, racehorses are next, what the data shows, the live record, and the path from dentists to equine clinics to barns to hospitals. Notes timed to about 60 seconds.
- Open `app/index.html` in Chrome. Arrow keys or a clicker move through it. `N` shows speaker notes, `P` opens a presenter window with a timer, `O` shows every slide, `R` resets the demo.
- For the Speak button, serve it locally so Chrome allows the mic: `python3 -m http.server 8000 -d app`, then open http://localhost:8000.
- Rebuild the numbers: put the two data.ny.gov CSVs (`ny_rulings.csv`, `ny_equine.csv`) and the Jockey Club New York PDF (`jc_newyork.pdf`) in `data/raw/`, then run `.venv/bin/python model/build.py`. Links are in `data/sources.csv`.

## The challenge
Use public data to build a product that tells a hospital something about a population's health, or a model of a network of healthcare providers. Full text in [BRIEF.md](BRIEF.md).

Judges score three things:
1. **Creativity with data.** An unexpected source, or two datasets nobody looks at together.
2. **Original modeling.** We train our own model on real data.
3. **Useful results.** Why a hospital should care.

The brief's example is Pentagon pizza orders predicting military strikes. We want data that weird.

## Who we're building for
**Daentra** (Dental Agent, Inc., [daentra.com](https://daentra.com)). Their line: *"Healthcare runs on what people say happened."* Sensors in the exam room build one verified record of each visit, "read by everyone who depends on it": the provider, the payer, the employer, the government. They call themselves "the layer underneath" and "the eyes and ears of healthcare." They're starting with dental offices, not hospitals.

**Our angle (draft, locks Wed noon):** don't pitch the hospital first. Win everyone around it so the hospital has to join.

## Clock (Mountain time)
| When | What has to be true |
|---|---|
| Tue 12/1 night | Repo set up, all three have access, Prelint connected |
| Wed 12/2 noon | Idea locked, demo path written, every dataset downloaded once |
| Wed 12/2 9pm | Ugly version works end to end: data in, model out, one screen |
| Thu 12/3 noon | Model trained, one real number against a baseline |
| Thu 12/3 8pm | A version we could submit exists, ugly is fine |
| Thu 12/3 9pm | **Feature freeze.** No new features after this |
| Fri 12/4 9am | Final Loom recorded, memo final, every link checked in incognito |
| Fri 12/4 11am | **SUBMIT** (one hour before the noon deadline) |
| Fri 12/4 night | Rehearse the demo twice, drill judge questions |
| Sat 12/5 morning | Live demo |

## What we submit Friday
- The presentation: [app/presentation.html](app/presentation.html). Three slides, one file. Open it in a browser, arrow keys to move, F for full screen
- Short memo: [MEMO.md](MEMO.md). The call, the proof, who pays, what Daentra builds, and who to reach
- Outreach engine: [outreach/](outreach/). Drafts the first email to each buyer. Drafts only
- This repo (made public before Friday)
- A two minute Loom

## Prizes
- **$3,000 pool**, main judging. About 28 people registered, so we're competing with roughly 8 to 10 teams.
- **Prelint prize.** Sign up at [prelint.com](https://prelint.com), connect this repo, then at [app.prelint.com/settings/billing](https://app.prelint.com/settings/billing) click Redeem Code and enter `BYU26`. After that every pull request gets a Prelint review against [DECISIONS.md](DECISIONS.md), so we only get value (and a shot at the prize) if code goes in through pull requests. Say "Prelint" out loud in the demo.

## How we work
1. **TRACKER.md is the truth.** A task isn't done until it's checked off with proof (a link, file, or screenshot).
2. **Checkpoints.** At every clock time above, each of us posts three lines in the group chat: Done / Next / Stuck.
3. **Stuck for 30 minutes? Say so.** Waiting quietly is the only wrong move.
4. **Code goes in by pull request**, never straight to main.
5. **Every product decision gets one line in DECISIONS.md.**
6. **AI agents** (Claude Code, Codex, Cursor) read [AGENTS.md](AGENTS.md) on their own. **ChatGPT users** paste the context box at the top of [SAMMY.md](SAMMY.md) first.
7. **Public data only.** Every dataset gets a row in `data/sources.csv`.
