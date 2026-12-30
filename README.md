# AQA A-level Psychology (7182) revision site

Built the same way as the other Stanley Studying Section sites: everything in `site/` is generated — never edit it by hand.

## Rebuild

```
python tools/fetch_aqa.py                # papers, mark schemes, reports (specimens, Nov 2020 – June 2025)
python tools/past.py --crops --pdfdata     # split every paper into questions; crops + print data (always pass both flags)
python build.py                            # whole site (add --no-pdf for a fast HTML-only build)
python tools/context.py                   # after build.py: re-cut the questions in data/context.json so each shows its own scenario / insert page
```

Preview: the `aqapsy-site` launch configuration (port 8800).

## What is where

- `bank/topics.py` – 17 sections, 62 topics: Papers 1 and 2 compulsory content and the three Paper 3 option groups (one option from each).
- `bank/q_paper1.py`, `q_paper2.py`, `q_paper3a.py`, `q_paper3b.py` – practice questions; extended answers use `lv(marks, kind)` levels plus AO1/AO2/AO3 content.
- `bank/notes_p1p2.py`, `notes_p3.py` – notes, key studies, quick checks.
- `tools/past.py` – AQA splitter ("0 1 . 1", "[n marks]"), section and option headings.
- `gen/mocks.py` – each section exactly 24 marks (subset-sum over question units); Paper 3 per option combination.
- `technique.html` – AO weightings and how 16-mark essays are marked.

Real AQA papers, mark schemes and reports are © AQA and linked for private revision; everything else is original.

## Old-specification papers

Questions from the AQA Psychology A 2180 (PSYA1-PSYA4) papers that still test the current specification sit beside the current ones:
on the topic pages, in an "Older specification papers" section of past.html with one page per paper in `site/old/`,
and in the paper builder (its old-specification select: current papers first, old ones fill gaps, by default).
The old PDFs are linked at their source, not copied.

```
python tools/fetch_legacy.py              # download the old papers + mark schemes listed in bank/legacy_spec.py (official-papers/legacy/)
python tools/legacy.py                    # split them into questions -> data/legacy_raw.json
python tools/legacy.py --crops --pdfdata  # question / mark-scheme crops + print data
python build.py                           # gen/legacy.py matches each question to the current topics
```

`bank/legacy_spec.py` holds the sources, OFFSPEC patterns (content no longer on the specification, always left out)
and keyword tweaks; a question is kept only when most of its marks match a current topic. Papers whose marks do not
add up, or whose mark scheme cannot be matched, are skipped.

## A* deep dives

`deep/*.py` holds the A* deep dives: step-by-step breakdowns, SVG diagrams, step-through animations, full-marks model answers
and self-tests (the block types are listed at the top of `tools/deepdive.py`; `deep/_svg.py` has the drawing helpers).
`python tools/deepdive.py` injects them into the built notes and topic pages and adds `site/deep.css` and `site/deep.js`;
`build.py` runs it at the end, and running it again replaces what it added.
