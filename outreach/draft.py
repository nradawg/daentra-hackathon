"""Draft cold emails for a list of leads. Drafts only: this never sends anything.

    python draft.py leads.example.csv --offline     # no API key, plain template
    python draft.py my_leads.csv                    # Groq writes each draft (needs GROQ_API_KEY)

Leads CSV columns: segment, org, first_name, website, notes
segment is one of: clinic_vet, track_vet, owner, trainer, insurer (blank = guess from notes)
Drafts land in drafts/ as one .txt per lead plus drafts.csv for review.
"""
import argparse
import csv
import re
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "app"))
from offers import Offers  # noqa: E402
from utils import clean_text  # noqa: E402

OUT = Path(__file__).resolve().parent / "drafts"


def template_mail(lead, offer):
    org, name = lead["org"].strip(), lead.get("first_name", "").strip()
    if name:
        opener = f"Hi {name},\n\nI run Daentra."
    else:
        opener = (f"I was looking at {org}. Could you put me in contact with "
                  f"whoever runs treatments there?\n\nI run Daentra.")
    return (
        f"Subject: Treatment records for {org}\n\n"
        f"{opener} We put a camera and a small computer on the treatment light in "
        f"dental exam rooms, and it writes the record with nobody pressing anything. "
        f"We are bringing the same box to horses.\n\n"
        f"{offer['offer']}\n\n"
        f"Why now: {offer['proof']}\n\n"
        f"Would you be open to {offer['ask']}?\n\n"
        f"If this is worth a look, reach back out to me.\n\n"
        f"Daentra founder"
    )


def page_text(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        return clean_text(r.read().decode("utf-8", "ignore"))


def check(draft):
    problems = []
    if re.search(r"[\u2013\u2014]", draft):
        problems.append("has a dash")
    if "reach back out to me" not in draft:
        problems.append("missing the closing line")
    if re.search(r"^(Hey|Hi),", draft, re.M):
        problems.append("greeting with no name")
    return problems


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("leads")
    ap.add_argument("--offline", action="store_true", help="template drafts, no LLM, no web")
    args = ap.parse_args()

    offers = Offers()
    chain = None
    if not args.offline:
        from chains import Chain
        chain = Chain()

    OUT.mkdir(exist_ok=True)
    rows = []
    with open(args.leads, newline="", encoding="utf-8") as f:
        for lead in csv.DictReader(f):
            offer = offers.pick(lead.get("segment", ""), lead.get("notes", ""))
            if chain:
                info = dict(lead)
                if lead.get("website"):
                    info.update(chain.extract_lead(page_text(lead["website"])))
                draft = chain.write_mail(info, offer)
            else:
                draft = template_mail(lead, offer)
            problems = check(draft)
            slug = re.sub(r"[^a-z0-9]+", "-", lead["org"].lower()).strip("-")
            (OUT / f"{slug}.txt").write_text(draft + "\n", encoding="utf-8")
            rows.append({"org": lead["org"], "segment": offer["segment"],
                         "file": f"drafts/{slug}.txt", "problems": "; ".join(problems) or "ok"})
            print(f"{offer['segment']:<11} {lead['org']:<32} {rows[-1]['problems']}")

    with open(OUT / "drafts.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["org", "segment", "file", "problems"])
        w.writeheader()
        w.writerows(rows)
    print(f"\n{len(rows)} drafts in {OUT}. Nothing was sent. Read each one before you send it yourself.")


if __name__ == "__main__":
    main()
