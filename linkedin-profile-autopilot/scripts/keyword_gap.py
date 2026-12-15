#!/usr/bin/env python3
"""Keyword gap: which terms from target job postings are missing from a LinkedIn profile.

Usage:
  python3 keyword_gap.py --postings postings_dir_or_file [...] --profile profile.md [--top 40] [--csv out.csv]

Postings: .txt/.md files (one posting per file) or a folder of them.
Profile: plain text of the profile (backup file from the read pass).
Output: table of terms (1 to 3 words) ranked by how many postings use them,
with whether the profile has them. No network access; standard library only.
"""
import argparse, csv, re, sys
from collections import Counter
from pathlib import Path

STOP = set("""a an and are as at be by for from has have in is it its of on or our the this to we will with you your
they their them who what which when where how all any can may must should would could also more other such
than that these those into about over under per not no yes job role position team work working company years year
experience required preferred ability skills skill strong including include etc well new using use within across
including plus one two three able candidate candidates apply application responsibilities qualifications duties
equivalent minimum related knowledge environment opportunity opportunities based """.split())

def words(text):
    return re.findall(r"[a-z0-9][a-z0-9+#./-]*[a-z0-9+#]|[a-z0-9]", text.lower())

def ngrams(tokens, n):
    for i in range(len(tokens) - n + 1):
        gram = tokens[i:i + n]
        if gram[0] in STOP or gram[-1] in STOP or any(len(t) < 2 for t in gram):
            continue
        yield " ".join(gram)

def terms(text):
    out = set()
    # phrases never cross punctuation or line breaks
    for seg in re.split(r"[,;:()\[\]!?\n]|\.(?:\s|$)| - | \| ", text):
        toks = words(seg)
        for n in (1, 2, 3):
            out.update(ngrams(toks, n))
    return out

def load(paths):
    docs = []
    for p in paths:
        p = Path(p)
        files = sorted(p.glob("*.txt")) + sorted(p.glob("*.md")) if p.is_dir() else [p]
        for f in files:
            docs.append((f.name, f.read_text(encoding="utf-8", errors="ignore")))
    return docs

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--postings", nargs="+", required=True)
    ap.add_argument("--profile", required=True)
    ap.add_argument("--top", type=int, default=40)
    ap.add_argument("--min-postings", type=int, default=2)
    ap.add_argument("--csv")
    a = ap.parse_args()

    docs = load(a.postings)
    if not docs:
        sys.exit("No postings found.")
    profile = " ".join(words(Path(a.profile).read_text(encoding="utf-8", errors="ignore")))
    df = Counter()
    for _, text in docs:
        df.update(terms(text))
    minp = min(a.min_postings, len(docs))
    rows = []
    for term, n in df.items():
        if n < minp:
            continue
        have = re.search(r"(?<![a-z0-9])" + re.escape(term) + r"(?![a-z0-9])", profile) is not None
        rows.append((term, n, have))
    # rank: more postings first, then longer phrases (more specific)
    rows.sort(key=lambda r: (-r[1], -len(r[0].split()), r[0]))
    # drop single words already covered by a kept phrase with the same count
    kept = []
    for t, n, h in rows:
        if any(kn == n and f" {t} " in f" {k} " for k, kn, _ in kept):
            continue
        kept.append((t, n, h))
    kept = kept[:a.top]

    total = len(docs)
    print(f"Postings: {total}   Terms shown: {len(kept)}   Missing: {sum(1 for r in kept if not r[2])}")
    print(f"{'term':40} {'postings':>8}  in profile")
    for t, n, h in kept:
        print(f"{t[:40]:40} {n:>4}/{total:<3}  {'yes' if h else 'MISSING'}")
    if a.csv:
        with open(a.csv, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["term", "postings", "total_postings", "in_profile", "put_it_in"])
            for t, n, h in kept:
                w.writerow([t, n, total, "yes" if h else "no", ""])

if __name__ == "__main__":
    main()
