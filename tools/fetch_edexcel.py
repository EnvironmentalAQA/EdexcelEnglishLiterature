"""Download every public Pearson Edexcel A level English Literature (9ET0) question paper, mark scheme and examiners' report
into official-papers/ (June 2017 to June 2025, October 2020 and October 2021; June 2026 is behind Pearson's secure login).

Papers: 01 Drama (60 marks, 2 h 15), 02 Prose (40 marks, 1 h 15), 03 Poetry (60 marks, 2 h 15); 04 coursework (report only).
File paths come from the Exam materials list on Pearson's course-materials page (an Angular app), saved in
tools/pearson_9et0_paths.txt.  Clean names: EDX-9ET0-{01|02|03}-{QP|MS|ER}-{SERIES}.pdf
Usage: python tools/fetch_edexcel.py
"""
import os, re, json, sys, urllib.parse, urllib.request
sys.stdout.reconfigure(encoding="utf-8")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "official-papers")
HOST = "https://qualifications.pearson.com"
UA = {"User-Agent": "Mozilla/5.0"}
SPECIAL = {"9ET0_01_2010-revised-ms": "01-MS-OCT20", "9ET0_02_2010-revised-ms": "02-MS-OCT20", "9ET0_03_2010-revised-ms": "03-MS-OCT20",
           "9ET0_03_pef_201001217": "03-ER-OCT20", "9ET0_02_pef_201001217": "02-ER-OCT20"}


def clean_name(f):
    if f in SPECIAL:
        return f"EDX-9ET0-{SPECIAL[f]}.pdf"
    m = re.match(r"9et0[-_](01|02|03)[-_](que|rms|msc|pef)[-_](\d{4})(\d\d)\d\d$", f, re.I)
    if not m:
        return None
    paper, kind, year, month = m.group(1), m.group(2).lower(), m.group(3), int(m.group(4))
    kind = {"que": "QP", "rms": "MS", "msc": "MS", "pef": "ER"}[kind]
    if kind == "QP":
        series = ("OCT" if month in (10, 11) else "JUN") + year[2:]
    else:
        series = ("OCT" if month == 12 else "JUN") + year[2:]
    return f"EDX-9ET0-{paper}-{kind}-{series}.pdf"


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180).read()


def main():
    os.makedirs(OUT, exist_ok=True)
    paths = [l.strip() for l in open(os.path.join(ROOT, "tools", "pearson_9et0_paths.txt"), encoding="utf-8") if l.startswith("/")]
    rows = []
    for p in paths:
        stem = p.rsplit("/", 1)[1][:-4]
        n = clean_name(stem)
        if n:
            rows.append({"name": n, "url": HOST + urllib.parse.quote(p)})
    for r in rows:
        path = os.path.join(OUT, r["name"])
        if os.path.exists(path) and os.path.getsize(path) > 10000:
            continue
        try:
            data = get(r["url"])
        except Exception as e:
            print("  ! failed:", r["name"], e)
            continue
        if not data.startswith(b"%PDF"):
            print("  ! not a PDF:", r["name"])
            continue
        open(path, "wb").write(data)
        print(f"  {r['name']:30s} {len(data) // 1024:6d} KB")
    json.dump(rows, open(os.path.join(OUT, "manifest.json"), "w"), indent=1)
    print(len(rows), "documents")


if __name__ == "__main__":
    main()
