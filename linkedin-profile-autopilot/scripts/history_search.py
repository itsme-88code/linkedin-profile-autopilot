#!/usr/bin/env python3
"""Search AI chat exports for career facts the user stated.

Usage:
  python3 history_search.py EXPORT [...] --out candidates.csv [--terms "Acme,Red Seal"] [--include-assistant]

Reads: ChatGPT conversations.json (mapping format), Claude conversations.json
(chat_messages format), generic JSON lists of {role/sender, content/text},
and .md/.txt transcripts. Keeps the user's own messages by default.
Outputs candidate sentences with a category guess, source, chat title and date.
Every row is a CANDIDATE: the user must confirm it before it enters the fact base.
"""
import argparse, csv, json, re
from datetime import datetime, timezone
from pathlib import Path

CATS = {
    "role": r"\b(i work(ed)? (as|at|for)|my (job|role|position|title)|i('m| am) (a|an|the) [a-z ]{3,40}(technician|analyst|engineer|manager|agent|owner|lead|specialist|developer|accountant|consultant))\b",
    "employer": r"\b(hired (by|at)|joined|started (at|with)|left|quit|my (employer|company|boss|manager))\b",
    "achievement": r"\b(i (built|led|created|launched|reduced|increased|cut|saved|grew|improved|trained|managed|designed|automated|won)|\d+(\.\d+)?\s?%|\$\s?\d[\d,]*(k|m)?)\b",
    "credential": r"\b(certif\w*|licen[cs]e\w*|red seal|ase|cpa|pmp|diploma|degree|bcom|bachelor|master'?s|mba|graduat\w*|course|exam)\b",
    "skill": r"\b(i (know|use|used|can)|experience (with|in)|proficient|skilled|tools?:)\b",
    "target": r"\b(i want (a|to)|looking for|target role|apply(ing)? (for|to)|dream job|move (to|into))\b",
    "language": r"\b(i speak|fluent|native speaker|bilingual)\b",
}
SENSITIVE = re.compile(r"\b(sin|ssn|passport|social insurance|account number|routing|diagnos\w*|therapy|medication)\b", re.I)

def ts(v):
    try:
        if isinstance(v, (int, float)):
            return datetime.fromtimestamp(v, timezone.utc).date().isoformat()
        return str(v)[:10]
    except Exception:
        return ""

def text_of(c):
    if isinstance(c, str):
        return c
    if isinstance(c, dict):
        if "parts" in c:
            return " ".join(p for p in c["parts"] if isinstance(p, str))
        return c.get("text", "") or ""
    if isinstance(c, list):
        return " ".join(text_of(x) for x in c)
    return ""

def messages(path):
    """Yield (title, date, speaker, text)."""
    if path.suffix.lower() in {".md", ".txt"}:
        for para in path.read_text(encoding="utf-8", errors="ignore").split("\n\n"):
            sp = "assistant" if re.match(r"(?i)\s*(assistant|claude|chatgpt|ai)\s*:", para) else "user"
            yield path.stem, "", sp, para
        return
    data = json.loads(path.read_text(encoding="utf-8", errors="ignore"))
    if isinstance(data, dict):
        data = data.get("conversations", [data])
    for conv in data:
        title = conv.get("title") or conv.get("name") or path.stem
        date = ts(conv.get("create_time") or conv.get("created_at") or "")
        if "mapping" in conv:  # ChatGPT
            for node in conv["mapping"].values():
                m = node.get("message") or {}
                role = (m.get("author") or {}).get("role", "")
                if role in ("user", "assistant"):
                    yield title, ts(m.get("create_time") or date), role, text_of(m.get("content"))
        elif "chat_messages" in conv:  # Claude
            for m in conv["chat_messages"]:
                role = "user" if m.get("sender") == "human" else "assistant"
                t = m.get("text") or text_of(m.get("content"))
                yield title, ts(m.get("created_at") or date), role, t
        elif "messages" in conv:  # generic
            for m in conv["messages"]:
                role = m.get("role") or m.get("sender") or ""
                role = "user" if role in ("user", "human") else "assistant"
                yield title, ts(m.get("created_at") or date), role, text_of(m.get("content") or m.get("text"))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("exports", nargs="+")
    ap.add_argument("--out", required=True)
    ap.add_argument("--terms", default="", help="comma list of extra names to match (employers, credentials)")
    ap.add_argument("--include-assistant", action="store_true")
    a = ap.parse_args()
    extra = [t.strip() for t in a.terms.split(",") if t.strip()]
    pats = {k: re.compile(v, re.I) for k, v in CATS.items()}
    if extra:
        pats["named"] = re.compile("|".join(re.escape(t) for t in extra), re.I)
    seen, rows, skipped = set(), [], 0
    for e in a.exports:
        for title, date, sp, text in messages(Path(e)):
            if sp != "user" and not a.include_assistant:
                continue
            for sent in re.split(r"(?<=[.!?])\s+|\n+", text or ""):
                s = sent.strip()
                if not (15 <= len(s) <= 400):
                    continue
                cats = [k for k, p in pats.items() if p.search(s)]
                if not cats:
                    continue
                if SENSITIVE.search(s):
                    skipped += 1; continue
                key = s.lower()
                if key in seen:
                    continue
                seen.add(key)
                rows.append([";".join(cats), s, sp, title, date, Path(e).name, "candidate"])
    rows.sort(key=lambda r: (r[0], r[4]))
    with open(a.out, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["categories", "sentence", "speaker", "chat_title", "date", "export_file", "status"])
        w.writerows(rows)
    print(f"{len(rows)} candidate sentences -> {a.out}  (skipped {skipped} with sensitive words)")
    by = {}
    for r in rows:
        for c in r[0].split(";"):
            by[c] = by.get(c, 0) + 1
    for c, n in sorted(by.items(), key=lambda x: -x[1]):
        print(f"  {c:12} {n}")

if __name__ == "__main__":
    main()
