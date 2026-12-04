"""Racehorse treatment proof: trainer risk model.

Joins two public New York datasets at the trainer level:
  - NY Gaming Commission horse racing rulings (data.ny.gov igam-2tkj)
  - NY Gaming Commission equine death and breakdown (data.ny.gov q6ts-kwhk)
plus Jockey Club New York starts by year (fact book, page 8).

Question: does a trainer's history of drug and medication rulings predict that
one of their horses dies the next year?

Leakage rules:
  - Every feature for year t uses only records dated before January 1 of t.
  - Rulings whose text mentions a death, necropsy or breakdown are dropped,
    because those rulings can be caused by the outcome we predict.

Run:  .venv/bin/python model/build.py
Writes app/data.json and model/drug_tag_sample.csv.
"""

import csv
import hashlib
import hmac
import secrets
import json
import re
import subprocess
from collections import defaultdict
from pathlib import Path

import warnings

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import roc_auc_score
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
OUT = ROOT / "app" / "data.json"
SAMPLE = ROOT / "model" / "drug_tag_sample.csv"
HANDCHECK = ROOT / "model" / "handcheck.json"

TRAIN_END, VALID_END = 2020, 2022          # train <= 2020, validate 2021-2022, test 2023+
FIRST_YEAR, LAST_YEAR = 2011, 2025

DRUG = re.compile(
    r"POSITIVE|DRUG|MEDICAT|TCO2|BLOOD GAS|MILKSHAK|CLENBUTEROL|FLUNIXIN|PHENYLBUT|\bBUTE\b|"
    r"METFORMIN|COBALT|DEXAMETH|BETAMETH|TRIAMCIN|LIDOCAINE|MEPIVIC|ACEPROM|CORTICO|STEROID|"
    r"ILLEGAL SUBST|PROHIBITED SUB|FOREIGN SUB|OVERAGE|NSAID|LASIX|FUROSEMIDE|SHOCK WAVE|"
    r"\bNEEDLES?\b|SYRINGE|INJECT|OUT OF COMPETITION|ELIGIBILITY TEST|THRESHOLD",
    re.I,
)
NOT_HORSE = re.compile(r"HUMAN|MARIJUANA|BREATHALYZER|ALCOHOL|URINE TEST OF|NEEDLESSLY", re.I)
OUTCOME_LEAK = re.compile(
    r"POST.?MORTEM|NECROPS|DEATH|DIED|DECEASED|EUTHAN|FATAL|BREAKDOWN|BROKE DOWN|DESTROYED", re.I
)
DRUG_NAMES = [
    "flunixin", "phenylbutazone", "clenbuterol", "metformin", "cobalt", "dexamethasone",
    "betamethasone", "triamcinolone", "lidocaine", "mepivacaine", "acepromazine", "furosemide",
    "tco2", "methocarbamol", "ketoprofen", "firocoxib", "omeprazole", "procaine", "caffeine",
]


def norm(name):
    """First and last name tokens, uppercase, no nicknames or suffixes."""
    n = re.sub(r"\(.*?\)", " ", (name or "").upper())
    toks = [w for w in re.sub(r"[^A-Z ]", " ", n).split()
            if len(w) > 1 and w not in ("JR", "SR", "II", "III", "IV")]
    return (toks[0], toks[-1]) if len(toks) >= 2 else None


def year_of(date_str, fallback):
    m = re.match(r"(\d{1,2})/(\d{1,2})/(\d{4})", date_str or "")
    if m:
        return int(m.group(3))
    try:
        return int(fallback)
    except (TypeError, ValueError):
        return None


def _anon_key():
    # Keyed hash so trainer codes can't be reversed from the public list of names.
    # The key lives in data/raw/ (gitignored) and stays on the team's machines.
    path = ROOT / "data" / "raw" / "anon_key.txt"
    if not path.exists():
        path.write_text(secrets.token_hex(16))
    return path.read_text().strip().encode()


ANON_KEY = None


def anon(key):
    global ANON_KEY
    if ANON_KEY is None:
        ANON_KEY = _anon_key()
    return "T-" + hmac.new(ANON_KEY, " ".join(key).encode(), hashlib.sha256).hexdigest()[:6].upper()


def num(s):
    try:
        return float(str(s).replace(",", "").replace("$", "") or 0)
    except ValueError:
        return 0.0


def drug_label(text):
    t = text.lower()
    for d in DRUG_NAMES:
        if d in t:
            return d
    if "positive" in t:
        return "positive test"
    if "needle" in t or "syringe" in t or "inject" in t:
        return "needle or injection"
    return "medication rule"


# ---------------------------------------------------------------- load
def load():
    rulings = list(csv.DictReader(open(RAW / "ny_rulings.csv", encoding="utf-8-sig")))
    incidents = list(csv.DictReader(open(RAW / "ny_equine.csv", encoding="utf-8-sig")))

    R = defaultdict(list)          # key -> list of ruling dicts
    stats = {"rulings_total": len(rulings), "trainer_rulings": 0, "drug_rulings": 0, "dropped_leak": 0}
    drug_rows = []
    for r in rulings:
        if "TRAINER" not in (r.get("Occupation") or "").upper():
            continue
        key = norm(r.get("Full Name"))
        y = year_of(r.get("Notice Date"), r.get("Fine Year"))
        if not key or not y:
            continue
        stats["trainer_rulings"] += 1
        text = f"{r.get('Ruling Text', '')} {r.get('Rules', '')}"
        if OUTCOME_LEAK.search(text):
            stats["dropped_leak"] += 1
            continue
        is_drug = bool(DRUG.search(text)) and not NOT_HORSE.search(text)
        stats["drug_rulings"] += is_drug
        rt = (r.get("Race Type") or "").lower()
        R[key].append({
            "y": y, "drug": is_drug, "fine": num(r.get("Fine Amount")),
            "susp": num(r.get("Days Suspended")), "tb": 1 if "thorough" in rt else 0 if "harness" in rt else None,
            "label": drug_label(text) if is_drug else None,
        })
        if is_drug:
            drug_rows.append({"year": y, "ruling_text": r.get("Ruling Text", ""), "rules": r.get("Rules", "")})

    D = defaultdict(list)          # key -> death years
    I = defaultdict(list)          # key -> other incident years
    TB = defaultdict(list)
    racing_deaths_by_year = defaultdict(int)
    for e in incidents:
        y = year_of(e.get("Incident Date"), e.get("Year"))
        is_death = "DEATH" in (e.get("Incident Type") or "").upper()
        if (is_death and y and e.get("Division") == "Thoroughbred"
                and (e.get("Racing Type Description") or "") == "Racing"):
            racing_deaths_by_year[y] += 1
        key = norm(e.get("Trainer"))
        if not key or not y:
            continue
        (D if is_death else I)[key].append(y)
        TB[key].append(1 if e.get("Division") == "Thoroughbred" else 0)

    death_keys = {k for k in D}
    stats["trainers_with_death"] = len(death_keys)
    stats["matched_to_rulings"] = len(death_keys & set(R))
    stats["incidents_total"] = len(incidents)
    stats["deaths_total"] = sum(len(v) for v in D.values())
    return R, D, I, TB, racing_deaths_by_year, stats, drug_rows


def jockey_club_starts():
    """Thoroughbred starts per year in New York, from the Jockey Club fact book page 8."""
    pdf = RAW / "jc_newyork.pdf"
    if not pdf.exists():
        return {}
    txt = subprocess.run(["pdftotext", "-layout", "-f", "8", "-l", "8", str(pdf), "-"],
                         capture_output=True, text=True).stdout
    starts = {}
    for line in txt.splitlines():
        m = re.match(r"\s*(20\d\d)\s+([\d,]+)\s+([\d,]+)\s+([\d,]+)\s+([\d,]+)\s+", line)
        if m:
            starts[int(m.group(1))] = int(m.group(5).replace(",", ""))
    return starts


# ---------------------------------------------------------------- panel
FEATURES = ["drug_all", "drug_3y", "yrs_since_drug", "other_3y", "fines_3y", "susp_3y",
            "deaths_prev", "deaths_3y", "inc_3y", "tenure", "tb_share"]


def panel(R, D, I, TB):
    keys = sorted(set(R) | set(D) | set(I))
    rows = []
    for t in range(FIRST_YEAR, LAST_YEAR + 1):
        for k in keys:
            rul = [r for r in R.get(k, []) if r["y"] < t]
            dy = [y for y in D.get(k, []) if y < t]
            iy = [y for y in I.get(k, []) if y < t]
            recent = [y for y in [r["y"] for r in rul] + dy + iy if t - 3 <= y < t]
            if not recent:
                continue
            drug = [r for r in rul if r["drug"]]
            r3 = [r for r in rul if t - 3 <= r["y"]]
            first = min([r["y"] for r in rul] + dy + iy)
            tbs = [r["tb"] for r in rul if r["tb"] is not None] + TB.get(k, [])
            rows.append({
                "key": k, "t": t,
                "drug_all": len(drug),
                "drug_3y": sum(1 for r in r3 if r["drug"]),
                "yrs_since_drug": min(20, t - max(r["y"] for r in drug)) if drug else 20,
                "other_3y": sum(1 for r in r3 if not r["drug"]),
                "fines_3y": float(np.log1p(sum(r["fine"] for r in r3))),
                "susp_3y": float(np.log1p(sum(r["susp"] for r in r3))),
                "deaths_prev": sum(1 for y in dy if y == t - 1),
                "deaths_3y": sum(1 for y in dy if y >= t - 3),
                "inc_3y": sum(1 for y in iy if y >= t - 3),
                "tenure": min(30, t - first),
                "tb_share": float(np.mean(tbs)) if tbs else 0.5,
                "y": int(any(y == t for y in D.get(k, []))),
            })
    return rows


def topk_capture(rows, scores, frac=0.10):
    """Share of deaths caught when flagging the top `frac` of trainers in each year.
    Tied scores at the cutoff get fractional credit, so the result does not depend on row order."""
    caught = total = 0.0
    by_year = defaultdict(list)
    for r, s in zip(rows, scores):
        by_year[r["t"]].append((float(s), r["y"]))
    for t, lst in by_year.items():
        n = max(1, int(round(len(lst) * frac)))
        groups = defaultdict(list)
        for s, y in lst:
            groups[s].append(y)
        slots = n
        for s in sorted(groups, reverse=True):
            g = groups[s]
            if slots <= 0:
                break
            take = min(slots, len(g))
            caught += sum(g) * take / len(g)
            slots -= take
        total += sum(y for _, y in lst)
    return caught / total if total else 0.0


def bootstrap(rows, s_model, s_base, reps=1000, seed=7):
    rng = np.random.default_rng(seed)
    keys = sorted({r["key"] for r in rows})
    idx_by_key = defaultdict(list)
    for i, r in enumerate(rows):
        idx_by_key[r["key"]].append(i)
    diffs, ms, bs = [], [], []
    for _ in range(reps):
        pick = rng.choice(len(keys), len(keys), replace=True)
        idx = [i for p in pick for i in idx_by_key[keys[p]]]
        rr = [rows[i] for i in idx]
        m = topk_capture(rr, [s_model[i] for i in idx])
        b = topk_capture(rr, [s_base[i] for i in idx])
        ms.append(m); bs.append(b); diffs.append(m - b)
    q = lambda a: [round(float(np.percentile(a, 2.5)), 3), round(float(np.percentile(a, 97.5)), 3)]
    return {"model_ci": q(ms), "baseline_ci": q(bs), "diff_ci": q(diffs)}


def baseline_score(r):
    return r["deaths_prev"] * 100 + r["deaths_3y"]


# ---------------------------------------------------------------- main
def main():
    warnings.filterwarnings("ignore")
    R, D, I, TB, racing_deaths, stats, drug_rows = load()
    rows = panel(R, D, I, TB)
    X = np.array([[r[f] for f in FEATURES] for r in rows], dtype=float)
    y = np.array([r["y"] for r in rows])
    t = np.array([r["t"] for r in rows])
    tr, va, te = t <= TRAIN_END, (t > TRAIN_END) & (t <= VALID_END), t > VALID_END

    # pick model on validation years
    cands = {
        "logistic": make_pipeline(StandardScaler(), LogisticRegression(C=1.0, max_iter=2000)),
        "boosted_trees": HistGradientBoostingClassifier(max_depth=3, learning_rate=0.05,
                                                        max_iter=300, random_state=0),
    }
    va_rows = [rows[i] for i in np.where(va)[0]]
    val = {}
    for name, m in cands.items():
        m.fit(X[tr], y[tr])
        p = m.predict_proba(X[va])[:, 1]
        val[name] = {"auc": round(roc_auc_score(y[va], p), 3), "top10": round(topk_capture(va_rows, p), 3)}
    best = max(val, key=lambda n: (val[n]["top10"], val[n]["auc"]))

    # refit on train + validation, score the held-out test years
    model = cands[best]
    fit = tr | va
    model.fit(X[fit], y[fit])
    te_idx = np.where(te)[0]
    te_rows = [rows[i] for i in te_idx]
    p_te = model.predict_proba(X[te])[:, 1]
    b_te = np.array([baseline_score(r) for r in te_rows], dtype=float)
    test = {
        "years": f"{VALID_END + 1} to {LAST_YEAR}",
        "trainer_years": int(len(te_rows)),
        "deaths": int(y[te].sum()),
        "base_rate": round(float(y[te].mean()), 4),
        "model_auc": round(roc_auc_score(y[te], p_te), 3),
        "baseline_auc": round(roc_auc_score(y[te], b_te), 3),
        "model_top10": round(topk_capture(te_rows, p_te), 3),
        "baseline_top10": round(topk_capture(te_rows, b_te), 3),
    }
    test.update(bootstrap(te_rows, list(p_te), list(b_te)))

    # ablation: what the drug features add on top of the rest of the record
    ablation = []
    sets = [("Full record", FEATURES),
            ("Record without drug rulings", [f for f in FEATURES if f not in ("drug_all", "drug_3y", "yrs_since_drug")]),
            ("Past deaths plus drug rulings", ["deaths_prev", "deaths_3y", "drug_all", "drug_3y", "yrs_since_drug"]),
            ("Past deaths only", ["deaths_prev", "deaths_3y"])]
    for name, feats in sets:
        cols = [FEATURES.index(f) for f in feats]
        m = make_pipeline(StandardScaler(), LogisticRegression(C=1.0, max_iter=2000)).fit(X[fit][:, cols], y[fit])
        pp = m.predict_proba(X[te][:, cols])[:, 1]
        ablation.append({"features": name, "auc": round(roc_auc_score(y[te], pp), 3),
                         "top10": round(topk_capture(te_rows, pp), 3)})

    # headline: next-year death rate with vs without a prior drug ruling
    def rate(sel):
        sel = list(sel)
        return (round(sum(r["y"] for r in sel) / len(sel), 4), len(sel)) if sel else (None, 0)
    with_drug, n_with = rate(r for r in rows if r["drug_all"] > 0)
    without, n_without = rate(r for r in rows if r["drug_all"] == 0)
    strata = []
    for lo, hi, label in [(0, 0, "No other rulings"), (1, 2, "1 to 2 other rulings"), (3, 999, "3 or more other rulings")]:
        a, na = rate(r for r in rows if lo <= r["other_3y"] <= hi and r["drug_all"] > 0 and r["deaths_prev"] == 0)
        b, nb = rate(r for r in rows if lo <= r["other_3y"] <= hi and r["drug_all"] == 0 and r["deaths_prev"] == 0)
        strata.append({"band": label, "with_drug": a, "n_with": na, "without": b, "n_without": nb})

    # coefficients (logistic refit on all years, for explanation only)
    lr = make_pipeline(StandardScaler(), LogisticRegression(C=1.0, max_iter=2000)).fit(X, y)
    coefs = sorted(
        [{"feature": f, "odds_per_sd": round(float(np.exp(c)), 2)}
         for f, c in zip(FEATURES, lr[-1].coef_[0])], key=lambda d: -abs(np.log(d["odds_per_sd"])))

    # yearly deaths per 1,000 starts (Thoroughbred racing deaths only)
    starts = jockey_club_starts()
    yearly = [{"year": yr, "deaths": racing_deaths.get(yr, 0), "starts": starts[yr],
               "per_1000": round(1000 * racing_deaths.get(yr, 0) / starts[yr], 2)}
              for yr in sorted(starts) if 2009 <= yr <= LAST_YEAR]

    # anonymized top 20 for the last test year, and two example timelines
    last = [i for i, r in enumerate(te_rows) if r["t"] == LAST_YEAR]
    order = sorted(last, key=lambda i: -p_te[i])
    n_last = len(last)
    top = []
    for rank, i in enumerate(order[:20], 1):
        r = te_rows[i]
        top.append({"id": anon(r["key"]), "rank": rank, "pct": round(100 * (1 - rank / n_last), 1),
                    "score": round(float(p_te[i]), 3), "drug_all": r["drug_all"],
                    "deaths_3y": r["deaths_3y"], "died_this_year": bool(r["y"])})

    def timeline(key):
        ev = [{"year": r["y"], "kind": "drug", "label": r["label"]} for r in R.get(key, []) if r["drug"]]
        ev += [{"year": yy, "kind": "death", "label": "horse death"} for yy in D.get(key, [])]
        return sorted(ev, key=lambda e: (e["year"], e["kind"] != "drug"))

    examples = []
    decile = order[:max(1, n_last // 10)]
    def window(r):
        return [e for e in timeline(r["key"]) if r["t"] - 12 <= e["year"] <= r["t"]]
    def n_events(r):
        return len(window(r))
    hits = [te_rows[i] for i in decile if te_rows[i]["y"] and te_rows[i]["deaths_prev"] == 0
            and any(e["kind"] == "drug" for e in window(te_rows[i]))]
    misses = [te_rows[i] for i in decile if not te_rows[i]["y"]
              and any(e["kind"] == "drug" for e in window(te_rows[i]))]
    flagged_hit = min(hits, key=n_events) if hits else None
    flagged_miss = min(misses, key=n_events) if misses else None
    for r, note in [(flagged_hit, "Flagged before the year began, with no death the year before. A horse died that year."),
                    (flagged_miss, "Flagged. No death that year. The score is a priority list, not a verdict.")]:
        if r:
            i = te_rows.index(r)
            examples.append({"id": anon(r["key"]), "year": r["t"], "score": round(float(p_te[i]), 3),
                             "pct": round(100 * (1 - order.index(i) / n_last), 1) if i in order else None,
                             "note": note,
                             "events": window(r)})

    # sample 100 drug-tagged rulings for a hand check
    rng = np.random.default_rng(42)
    pick = rng.choice(len(drug_rows), size=min(100, len(drug_rows)), replace=False)
    with open(SAMPLE, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["n", "year", "ruling_text", "rules", "is_drug_or_medication"])
        w.writeheader()
        for n, i in enumerate(pick, 1):
            w.writerow({"n": n, **drug_rows[i], "is_drug_or_medication": ""})
    handcheck = json.loads(HANDCHECK.read_text()) if HANDCHECK.exists() else None

    out = {
        "stats": stats, "panel": {"trainer_years": len(rows), "deaths": int(y.sum()),
                                  "years": f"{FIRST_YEAR} to {LAST_YEAR}"},
        "headline": {"with_drug": with_drug, "n_with": n_with, "without": without, "n_without": n_without,
                     "ratio": round(with_drug / without, 2), "strata": strata},
        "validation": val, "model": best, "test": test, "coefficients": coefs,
        "ablation": ablation, "yearly": yearly, "top20": top, "examples": examples, "handcheck": handcheck,
        "features": FEATURES,
    }
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(out, indent=1))
    # data.js lets app/index.html open straight from disk, no server needed
    (OUT.parent / "data.js").write_text("window.DATA = " + json.dumps(out) + ";\n")
    print(json.dumps({k: out[k] for k in ["stats", "panel", "headline", "validation", "model", "test"]}, indent=1))
    print("yearly:", yearly[-5:])
    print("coefs:", coefs[:6])


if __name__ == "__main__":
    main()
