#!/usr/bin/env python3
"""Extract plain text from mixed career sources into one folder.

Usage: python3 extract_text.py SOURCE_DIR_OR_FILES... --out OUT_DIR

Handles: .txt .md .csv .json .html .htm (standard library), .pdf (needs pypdf),
.docx (standard library zip/xml), .zip (LinkedIn data export: reads the CSV files inside).
Images: listed in the report so the agent can read them visually.
Writes OUT_DIR/<name>.txt and OUT_DIR/_report.csv (file, type, chars, status).
"""
import argparse, csv, html, io, json, re, sys, zipfile
from pathlib import Path

IMAGES = {".png", ".jpg", ".jpeg", ".webp", ".heic", ".gif"}

def docx_text(data):
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        xml = z.read("word/document.xml").decode("utf8", "ignore")
    xml = re.sub(r"</w:p>", "\n", xml)
    return html.unescape(re.sub(r"<[^>]+>", "", xml))

def pdf_text(path):
    try:
        from pypdf import PdfReader
    except ImportError:
        raise RuntimeError("pip install pypdf")
    return "\n".join((p.extract_text() or "") for p in PdfReader(str(path)).pages)

def html_text(s):
    s = re.sub(r"(?is)<(script|style).*?</\1>", " ", s)
    s = re.sub(r"(?i)<br\s*/?>|</p>|</div>|</li>|</h\d>", "\n", s)
    return html.unescape(re.sub(r"<[^>]+>", " ", s))

def zip_text(path):
    out = []
    with zipfile.ZipFile(path) as z:
        for n in z.namelist():
            if n.lower().endswith((".csv", ".txt", ".md", ".json")):
                out.append(f"===== {n} =====\n" + z.read(n).decode("utf8", "ignore"))
    return "\n\n".join(out)

def extract(p):
    ext = p.suffix.lower()
    if ext in {".txt", ".md", ".csv"}:
        return p.read_text(encoding="utf-8", errors="ignore")
    if ext == ".json":
        return json.dumps(json.loads(p.read_text(encoding="utf-8", errors="ignore")), indent=1, ensure_ascii=False)
    if ext in {".html", ".htm"}:
        return html_text(p.read_text(encoding="utf-8", errors="ignore"))
    if ext == ".docx":
        return docx_text(p.read_bytes())
    if ext == ".pdf":
        return pdf_text(p)
    if ext == ".zip":
        return zip_text(p)
    return None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("sources", nargs="+")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    files = []
    for s in a.sources:
        s = Path(s)
        files += sorted(f for f in s.rglob("*") if f.is_file()) if s.is_dir() else [s]
    rows = []
    for f in files:
        ext = f.suffix.lower()
        if ext in IMAGES:
            rows.append([str(f), ext, 0, "image: read visually"]); continue
        try:
            t = extract(f)
            if t is None:
                rows.append([str(f), ext, 0, "skipped: unknown type"]); continue
            t = re.sub(r"[ \t]+", " ", t); t = re.sub(r"\n{3,}", "\n\n", t).strip()
            (out / (f.stem + ".txt")).write_text(t, encoding="utf-8")
            rows.append([str(f), ext, len(t), "ok" if t else "empty (scanned? read visually)"])
        except Exception as e:
            rows.append([str(f), ext, 0, f"error: {e}"])
    with open(out / "_report.csv", "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["file", "type", "chars", "status"]); w.writerows(rows)
    for r in rows:
        print(f"{r[3]:32} {r[2]:>7}  {r[0]}")

if __name__ == "__main__":
    main()
