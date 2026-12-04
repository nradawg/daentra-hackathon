# Daentra outreach engine

Drafts the first cold email to each buyer in the racehorse plan. Drafts only. Nothing in here sends.

## Run it

No setup, plain Python:

```
python3 draft.py leads.example.csv --offline
```

With an LLM writing each draft from the lead's own website (needs a free Groq key in `.env` as `GROQ_API_KEY`):

```
pip install -r requirements.txt
python3 draft.py my_leads.csv
streamlit run app/main.py     # paste one website, get one draft
```

Every draft is checked for dashes, a missing closing line, and a greeting with no name. Results land in `drafts/` with a `drafts.csv` to review.

## Who it writes to

| Segment | Who | What we offer |
|---|---|---|
| clinic_vet | Equine clinic and hospital vets | One unit on the treatment light in one room. Writes the record and drafts the HISA report. |
| track_vet | Racetrack vets | A clinic room now, and a design partner seat for the barn camera. |
| owner | Racehorse owners | Verified records on their horses, itemized on the vet bill. |
| trainer | Trainers | A record that protects the honest barns. |
| insurer | Equine insurers | Verified records that cut disputed claims. |

Offers and proof lines live in `offers.csv`. Edit that file, not the code.

## Who pays (our proposal)

The vet buys the box: a one time install per room, like Daentra's $695 per dental room. A small per treatment fee goes on the vet bill the owner already pays, like Daentra's $1 per dental visit. Later, insurers pay or give a discount, because a verified record lowers their risk. No horse prices are set yet.

## Where it came from

Copied from [codebasics/project-genai-cold-email-generator](https://github.com/codebasics/project-genai-cold-email-generator) (MIT, 142 stars, commit `6dfa167`, Sept 2024), then reworked. Its license and copyright notice are kept in `LICENSE`.

| File | From the original | What changed |
|---|---|---|
| `app/chains.py` | `app/chains.py` | Reads a lead's website instead of a careers page, writes as Daentra, current Groq model, our voice rules |
| `app/main.py` | `app/main.py` | Same Streamlit flow, plus a buyer type picker |
| `app/offers.py` | `app/portfolio.py` | Dropped ChromaDB. Five offers match by segment or keywords |
| `app/utils.py` | `app/utils.py` | Unchanged |
| `draft.py` | new | Batch mode, offline mode, and the draft checker |

Honest notes: 142 stars is below the 300 we wanted, but it was the most popular cold email repo with a clear license. The offline path was tested end to end. The Groq path was not run, since it needs a key.
