# Replaces portfolio.py from codebasics/project-genai-cold-email-generator (MIT).
# The original loaded a portfolio CSV into ChromaDB and matched links to job skills.
# Five offers do not need a vector store, so this matches a lead to an offer
# by its segment, or by tag overlap when the segment is blank.
import csv
from pathlib import Path

OFFERS_FILE = Path(__file__).resolve().parent.parent / "offers.csv"


class Offers:
    def __init__(self, file_path=OFFERS_FILE):
        with open(file_path, newline="", encoding="utf-8") as f:
            self.rows = list(csv.DictReader(f))
        self.by_segment = {r["segment"]: r for r in self.rows}

    def segments(self):
        return list(self.by_segment)

    def pick(self, segment="", text=""):
        if segment in self.by_segment:
            return self.by_segment[segment]
        words = set(text.lower().split())
        scored = [(len(words & set(r["tags"].split())), r) for r in self.rows]
        best, row = max(scored, key=lambda s: s[0])
        return row if best else self.by_segment["clinic_vet"]
