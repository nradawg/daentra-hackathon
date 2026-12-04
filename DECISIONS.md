# Decisions

Prelint reviews every pull request against this file, and so do our AI agents. Keep it current. One line per decision: date, the decision, why.

## Product spec (filled 2026-12-04 in the racehorse PR, team to confirm)
- **One sentence pitch:** Daentra's exam room box, on the treatment light in an equine clinic where racehorses are treated, writes a verified HISA Rule 2251 treatment record at the moment of treatment, so rules run before the race instead of after a positive test.
- **The person with the problem (a real one):** The racetrack vet who must report every treatment to HISA, and HISA, which spends about $51M a year proving after the race what was given. Real case: Bill Mott's Authorize tested positive for flunixin that was never declared or entered in the HISA portal (TDN, July 30, 2024).
- **The wow moment:** Say a treatment out loud and the HISA report fills itself. Say the wrong drug and it flags against the vial label. Edit the dose after sealing and the hash breaks.
- **Demo path (90 seconds, step by step):** 1) The Mott case and Rule 2251. 2) The finding: trainers with an earlier drug ruling lose horses 2.55 times as often. 3) The model: 51.5% vs 39.1%. 4) Live record demo: heard, seen, sealed, edited. 5) Race entry check and the trainer priority score. Deck and demo: app/index.html.
- **Data sources:** see data/sources.csv
- **Model:** Logistic regression on a trainer by year panel, New York 2011 to 2025. Features use only records dated before each year. Trained on 2011 to 2020, tuned on 2021 to 2022, tested once on 2023 to 2025. Code: model/build.py.
- **The one number we'll show:** 51.5% of 2023 to 2025 horse deaths came from the top 10% of trainers we flagged before each year, vs 39.1% for last year's deaths (lift 95% interval: 5.4 to 17.5 points).
- **Out of scope, on purpose:** A camera the vet wears for stall-side barn work (the next build, not week one), real camera vision (the label reads in the demo are staged and labeled), filing to HISA, states other than New York, naming trainers, and real stand-down windows (the demo uses an example window).

## Log
- 2026-12-01: This repo is the one source of truth, and code goes in through pull requests. Why: keeps three people in sync and qualifies us for the Prelint prize.
- 2026-12-01: Feature freeze Thu 12/3 at 9pm, submit Fri 12/4 at 11am. Why: a submitted ugly version beats a perfect unsubmitted one, and the hour of buffer protects it.
- 2026-12-01: Public data only, every source logged in data/sources.csv. Why: the brief requires public data and judges will ask where it came from.
- 2026-12-04: Build racehorse treatment proof for HISA, not a hospital or pet product. Why: the council (Claude, Grok, Codex) was unanimous; a federal rule already requires the record; there are named cases; and Daentra's box works unchanged.
- 2026-12-04: Headline is 2.55x, not the earlier 5x. Why: the 5x version let a death cause a ruling. The panel now uses only records dated before each year, and rulings that mention a death are dropped.
- 2026-12-04: Trainer codes are a keyed hash, with the key in data/raw/ (gitignored). Why: a plain hash of public names can be reversed by anyone with the name list.
- 2026-12-04: In the demo, camera reads are staged and say so on screen. Spoken-word parsing, the rule check and the SHA-256 seal run live. Why: never fake model output.
- 2026-12-04: Talk track set by Nick, same for the 1-minute video and the final: don't start with hospitals (time, effort, adoption), start with racehorses (what and why), then the proof and demo, then the barn as the way into hospitals: wealthy owners open those rooms, Daentra earns and proves it out while hospitals catch up, and it keeps selling to dentists. Owners being a way into hospitals is labeled our bet, not a fact.
- 2026-12-04: Nick's calls after grilling the pitch. (1) The data slide is "What the data shows", not proof. Real proof is a buyer saying they would pay, and we have none yet. (2) Week one runs in an equine clinic treatment room with Daentra's box as is; stall-side barn work needs a camera the vet wears, which is the next build. Why: Daentra's box mounts on a treatment light in a room (daentra.com/how-it-works), and Rule 2251(c) covers vets treating covered horses away from the track. (3) Who pays first is our bet: racetrack and clinic vets, with owners funding it through the vet bill; reach vets through AAEP, NAARV and vet software linked to HISA. HISA and insurers are why it matters, not the first buyer. (4) Hospital headline is "Hospitals are the goal, not the next step", because Daentra already started with dentists.
