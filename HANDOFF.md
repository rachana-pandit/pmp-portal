# PMP Prep Portal — handoff / context pack

Paste this file into a new Claude chat to pick up where the previous one left off.
Everything Claude needs to keep building is either in this zip or in the GitHub repo.

---

## 1. What this is

A personal PMP exam-prep study portal for Rachana. Two parts:

- **Practice questions** — 33 quizzes, 2,020 questions, scored, with explanations,
  per-question notes, flagging, and "contradiction" warnings where a source's answer
  key looked wrong.
- **Study files** — 8 study pages built from her course material (StarAgile class
  notes, a shared Google Doc repository, EVM notes, case studies, a formula cheat sheet).

It is a **single self-contained `index.html`** (~67 KB) plus a `library.json` data file
and some images. No framework, no build step for the app itself.

## 2. Where it lives

| Thing | Where |
|---|---|
| Live site | https://pmp-portal-a488e.web.app |
| GitHub repo | `rachana-pandit/pmp-portal` (files at repo ROOT) |
| Firebase project | `pmp-portal-a488e` |
| Google account | panditprachi100@gmail.com |
| Auto-deploy | GitHub Actions → Firebase Hosting, on every push to `main` |

**Deploy loop (no terminal, no laptop):** edit a file on github.com → Commit →
`.github/workflows/firebase-deploy.yml` runs → live in ~2 minutes.
The workflow authenticates with a repo secret `FIREBASE_SERVICE_ACCOUNT`
(a Firebase service-account JSON).

Installable as a PWA on Android and desktop (manifest + service worker included).

## 3. Sign-in and data

- **Google sign-in** via Firebase Auth (popup, with redirect fallback).
- All user data lives in Firestore under `data/users/{uid}/…`, locked to that uid
  by `firestore.rules`.
  - `data/users/{uid}/state` — the single state doc (see below)
  - `data/users/{uid}/lists/uploads` — legacy uploaded-content collection (still read
    and merged in, no longer written to)
- The app was originally a Claude artifact and still calls `claude.use("db" | "user" |
  "downloads")`. In the standalone build a **shim** near the bottom of `index.html`
  maps those to Firebase/browser equivalents. Keep that shim intact — the rest of the
  app code is written against it.

### The `st` state object
```
st = { ans, pos, examDate, qlog, runs, runSig, tnotes,
       whyEdit, hideFlag, docNotes, docHtml, hl, secNotes, secEdits }
```
The important one is **`secEdits`**.

## 4. Per-section editing — the thing NOT to break

There is history here. An earlier design stored a whole-page HTML override
(`docHtml`) that was signature-gated: when the underlying page content was
regenerated, the user's edits silently disappeared. She lost real work that way
(notes on motivation theories) and it was not recoverable.

The fix, and the current design:

- Every content section renders inside
  `<div class="secedit" data-sk="KEY" contenteditable="true">`
- `KEY = "n" + hashStr(heading)` — a hash of the section's **heading text**, so it is
  position-independent. Adding, removing or reordering sections does not orphan edits.
- Edits save to `st.secEdits[pageId][secKey]`, which lives in **user state**, never in
  `library.json`. Regenerating `library.json` therefore cannot touch them.
- Editable kinds: `p`, `defs`, `olist`, `table`, `html`. Not editable: `qa`, `links`.
- "Undo my edits on this page" uses `data-resetsec`.

**Rule for any future change: never key user edits to content, position, or a
content signature. Heading hash only, stored separately from the library.**

A "Your saved data" panel (in the Study files tab) lets her download everything as
JSON — that is the recovery hatch. Don't remove it.

## 5. `library.json` schema

```jsonc
{
  "updated": "<ISO date>",
  "quizzes": [{
    "id": "mock1-p9", "name": "...", "group": "Mock tests",
    "origin": "...", "url": "...", "count": 20, "summary": "...",
    "questions": [{
      "id": "...", "n": 1,
      "stem": "...",
      "options": ["...", "..."],
      "answer": 2,            // int, or array of ints when multi
      "why": "explanation",
      "multi": true,          // select-all
      "flag": "...",          // warning banner
      "contra": "...",        // source answer looks wrong
      "table": {...},         // embedded table
      "chart": {...},         // embedded chart
      "match": [...], "choices": [...],  // scored matching question
      "imgs": ["mq9/img1.png"],          // embedded chart/table images
      "fig": "...",
      "case": "...", "caseTitle": "...", // shared scenario stem
      "ask": "...", "ref": "...", "reveal": true
    }]
  }],
  "files": [{
    "id": "staragile", "name": "...", "origin": "...", "url": "...", "summary": "...",
    "sections": [{ "h": "heading", "kind": "p|defs|olist|table|links|qa|html", ... }]
  }]
}
```

Section shapes: `p` → `body`; `defs` → `rows: [[term, definition]]`;
`olist` → `rows: [string]`; `table` → `head: []`, `rows: [[]]`;
`qa` → collapsible Q&A; `links` → list of links; `html` → raw HTML.

## 6. Build pipeline (in `pmp-build/`)

`library.json` is **generated**, not hand-edited. The full pipeline ships as its own
folder, `pmp-build/`, with a README. It has been verified to regenerate the live
`library.json` byte for byte.

```bash
cd pmp-build
python3 -I build/restructure.py items.json library.json
```

Paths resolve relative to that folder (override with `PMP_ROOT`). `openpyxl` is the
only third-party dependency.

- **`build/restructure.py`** — the generator. Start here. It pulls in ~15 sibling
  modules (`ace_q`, `crack_q`, `shift_q`, `sheet2_q`–`sheet4_q`, `mt1p5_q`, `contra`,
  `fix180`, `matches`, `acs`, `ocrfix`, `theory`, …) and data from `mocks/`, `m180/`,
  `drive/` — all included.
- **`build/newquiz.py`** — parses StarAgile-style `.xlsx` quiz files. Handles a
  separate answer tab (found by name containing "answer", else the last sheet),
  header-row detection, and answer-key-only files (`"N. X"` format) with no
  explanations.
- **`build/newquiz_data.json`** — every quiz already parsed, so the original
  spreadsheets are not needed to rebuild.

To add a new quiz: parse the xlsx → append to `newquiz_data.json` → register it in the
quiz spec list in `restructure.py` → regenerate → replace `library.json` in the repo.

Image-bearing questions: trimmed PNGs go in `mq9/` and attach via `q.imgs`
(see `_M9IMGS` in `restructure.py` for the pattern).

Note: `python3 -I` keeps the script's folder off `sys.path`; `restructure.py` re-adds
it itself, so `-I` is safe.

## 7. Other app features worth knowing

- **Highlighter** — select any text to highlight it; stored in `st.hl`. Fires on
  `selectionchange`, not just `mouseup` (double-click word selection lands after
  mouseup, which is why the first implementation appeared broken).
- **Image paste** — paste an image directly into a study page.
- Highlighting works while editing.
- Countdown to her exam date.
- Quiz notes, per-question flagging, run history.

## 8. Decisions already made (don't re-litigate)

- **No AI file-upload in the app.** There was an Upload tab that sent files to Claude
  for auto-analysis. In the standalone build that needed either an API key in the
  browser (unsafe — public site, her billing) or a Cloudflare Worker proxy holding the
  key as a secret. She didn't want to pay for Anthropic API credits, so **the Upload tab
  was removed entirely**. The agreed workflow is: she sends a file to Claude in chat,
  Claude returns an updated `library.json`, she commits it on GitHub.
- **Never put an API key in `index.html`.** The site is public.
- The Firebase `apiKey` in `index.html` IS safe to commit — it's public by design and
  protected by Auth + Firestore rules.
- GitHub is not just backup: it's the deploy trigger. A Firebase deploy and a GitHub
  push are now the same action.
- She wants to be **laptop-independent** — everything must be doable from a browser
  on any device.

## 9. The working loop

1. She sends a `.xlsx` / notes / PDF in chat
2. Claude parses it and regenerates `library.json`
3. She uploads `library.json` to GitHub (repo → file → upload → Commit)
4. GitHub Actions deploys; live in ~2 minutes on phone and laptop

## 10. What's in this zip

```
HANDOFF.md          this file
app/                exactly what's in the GitHub repo (the live site)
  index.html        the whole app
  library.json      generated content
  firebase.json, .firebaserc, firestore.rules
  manifest.webmanifest, sw.js, icon-*.png
  mq9/, img180/     question images
  .github/workflows/firebase-deploy.yml
pmp-build/           complete, runnable build pipeline (see its README.md)
  items.json, pmiqa.json
  build/             restructure.py + all helper modules + parsed quiz data
  mocks/, m180/, drive/   source data
```

## 11. Known rough edges

- `vmock1`–`vmock6` and Mock 1 Part 6 have thin or missing explanations — the source
  material only gave an answer key. Flagged in the UI, not yet filled in.
- The Agile Question Series (60 Qs) is answer-key-only for the same reason.
- `restructure.py` is large (~96 KB) with a lot of inline content. Read the quiz spec
  lists near the mock-parts loop before adding anything.
