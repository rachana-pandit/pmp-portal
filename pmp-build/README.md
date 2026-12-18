# PMP portal — build pipeline

Regenerates `library.json` (the portal's content file) from source material.
Verified: produces output identical to the live `library.json`.

## Run it

```bash
cd pmp-build
python3 -I build/restructure.py items.json library.json
```

That's it. No install step; `openpyxl` is the only third-party package
(`pip install openpyxl --break-system-packages` if missing).

Paths resolve relative to this folder, so it works wherever you put it.
Override with `PMP_ROOT=/some/path` if you ever need to.

## Layout

```
items.json            source corpus for the study pages
pmiqa.json            PMI Authorized Exam Prep questions
build/
  restructure.py      the generator — start here
  newquiz.py          parses StarAgile-style .xlsx quiz files
  newquiz_data.json   quizzes already parsed (so you don't need the .xlsx)
  recent.json         "recently asked" question data
  *_q.py              per-source question builders (ace, crack, shift, sheet2-4, mt1p5)
  contra.py           flags source answers that look wrong
  fix180.py, ocrfix.py, matches.py, acs.py, theory.py   cleanup + content helpers
mocks/parsed.json, mocks/m6.json      mock test data
m180/final.json                       the 180-question set
drive/acecrack.xlsx                   source spreadsheet
```

## Adding a new quiz

1. Parse the `.xlsx` with `newquiz.py`
2. Append the parsed questions to `build/newquiz_data.json`
3. Register the quiz in the spec list in `restructure.py` (search for the
   mock-parts loop and the `blt`/`agile-series` entries for the pattern)
4. Regenerate, then replace `library.json` in the GitHub repo

## Note on `python3 -I`

Isolated mode keeps the script's own folder off `sys.path`, which would break
the sibling imports. `restructure.py` puts it back on the path itself, so `-I`
is safe to use.
