"""verify_literature_search.py

Counts the records in each database export, finds duplicates across databases
and checks that every study in the final corpus appears in the exports.

Put the exports in data/literature/search_exports/:
  scopus_export.ris, acm_export.bib (or .ris), sciencedirect_export.ris, ieee_export.csv
"""
import csv
import re
from pathlib import Path

import pandas as pd

EXPORTS = Path("data/literature/search_exports")
CORPUS = Path("data/literature/zotero_corpus.csv")


def norm_title(t):
    return re.sub(r"[^a-z0-9]", "", (t or "").lower())[:80]


def norm_doi(d):
    return (d or "").lower().replace("https://doi.org/", "").replace("http://dx.doi.org/", "").strip()


def read_ris(path):
    recs, cur = [], {}
    for line in open(path, encoding="utf-8-sig"):
        m = re.match(r"^([A-Z][A-Z0-9])  - ?(.*)", line.rstrip("\n"))
        if not m:
            continue
        k, v = m.groups()
        if k == "TY":
            cur = {}
        elif k == "ER":
            recs.append({"title": norm_title(cur.get("TI") or cur.get("T1")), "doi": norm_doi(cur.get("DO"))})
        elif k not in cur:
            cur[k] = v
    return recs


def read_bib(path):
    text = open(path, encoding="utf-8-sig").read()
    recs = []
    for entry in re.split(r"\n@", "\n" + text)[1:]:
        t = re.search(r"\btitle\s*=\s*[{\"](.+?)[}\"],?\s*\n", entry, re.S | re.I)
        d = re.search(r"\bdoi\s*=\s*[{\"](.+?)[}\"]", entry, re.I)
        recs.append({"title": norm_title(t.group(1) if t else ""), "doi": norm_doi(d.group(1) if d else "")})
    return recs


def read_ieee_csv(path):
    rows = csv.DictReader(open(path, encoding="utf-8-sig"))
    return [{"title": norm_title(r["Document Title"]), "doi": norm_doi(r["DOI"])} for r in rows]


def load(name):
    for ext, reader in ((".ris", read_ris), (".bib", read_bib), (".csv", read_ieee_csv)):
        p = EXPORTS / f"{name}_export{ext}"
        if p.exists():
            return reader(p)
    return None


def main():
    order = ["scopus", "acm", "sciencedirect", "ieee"]
    seen_t, seen_d, total, dups = set(), set(), 0, 0
    print(f"{'Database':<15}{'Records':>8}{'Duplicates':>12}")
    for name in order:
        recs = load(name)
        if recs is None:
            print(f"{name:<15}{'missing':>8}")
            continue
        d = 0
        for r in recs:
            if r["title"] in seen_t or (r["doi"] and r["doi"] in seen_d):
                d += 1
            seen_t.add(r["title"])
            if r["doi"]:
                seen_d.add(r["doi"])
        total += len(recs)
        dups += d
        print(f"{name:<15}{len(recs):>8}{d:>12}")
    print(f"{'Total':<15}{total:>8}{dups:>12}   unique: {total - dups}")

    corpus = pd.read_csv(CORPUS)
    found = sum(
        1 for t, d in zip(corpus["Title"].map(norm_title), corpus["DOI"].fillna("").map(norm_doi))
        if t in seen_t or (d and d in seen_d)
    )
    print(f"Final corpus studies found in the exports: {found} / {len(corpus)}")


if __name__ == "__main__":
    main()
