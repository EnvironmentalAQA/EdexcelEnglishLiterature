# Pearson Edexcel A level English Literature (9ET0) revision site

Built the same way as the other Stanley Studying Section sites: everything in `site/` is generated – never edit it by hand.

## Rebuild

```
python tools/fetch_edexcel.py              # every public 9ET0 paper, mark scheme and examiners' report (June 2017 – June 2025)
python tools/past.py --crops --pdfdata     # split every paper into questions; crops + print data (always pass both flags)
python build.py                            # whole site (add --no-pdf for a fast HTML-only build)
python tools/context.py                   # after build.py: re-cut the questions in data/context.json so each shows its own scenario / insert page
```

Preview: the `edxlit-site` launch configuration in `.claude/launch.json` (port 8814). localStorage prefix `edxlit:`.

## What is where

- `bank/conf.py` – everything site-specific the shared generator reads; `bank/topics.py` – 36 topics: 8 Shakespeare plays, 8 other drama texts,
  6 prose themes, Poems of the Decade, 12 poetry options and coursework.
- `bank/lit.py` – Pearson-style five-level grids per question type; `bank/q_drama.py`, `bank/q_prose_poetry.py` – 176 practice questions.
- `bank/notes_lit.py` – context, themes, moments to know and quick checks for every text and option.
- Real questions are sorted onto topics by the text heading Pearson prints above them; questions on withdrawn texts (The Home Place,
  The Pitmen Painters) stay on the paper pages only.

No set text, anthology poem or unseen poem is reproduced: questions name texts, poems and line ranges. Paper 3 Section A practice asks for an
unseen post-2000 poem chosen by the teacher. Pearson's PDFs are linked at qualifications.pearson.com, not copied.

## Old-specification papers

The legacy kit is in place (`bank/legacy_spec.py`, `tools/fetch_legacy.py`, `tools/legacy.py --crops --pdfdata`) but has no sources: Pearson no
longer hosts the 6ET01–6ET04 question papers (only scattered mark schemes survive online) and their set texts differ. The AS papers (8ET0,
2016–2023, on the same set texts) are a possible addition as extra real questions.

Real Pearson papers, mark schemes and reports are © Pearson and linked for private revision; everything else is original.

## A* deep dives

`deep/*.py` holds the A* deep dives: step-by-step breakdowns, SVG diagrams, step-through animations, full-marks model answers
and self-tests (the block types are listed at the top of `tools/deepdive.py`; `deep/_svg.py` has the drawing helpers).
`python tools/deepdive.py` injects them into the built notes and topic pages and adds `site/deep.css` and `site/deep.js`;
`build.py` runs it at the end, and running it again replaces what it added.
