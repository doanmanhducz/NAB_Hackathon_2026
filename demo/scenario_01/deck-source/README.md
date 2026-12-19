# Deck source (edit these files)

The slide deck "ATLAS Scenario 01: shift-left threat map (DRAFT)" is plain text. Everything is in `project/`.

| File | What it is |
|---|---|
| `project/deck.json` | Slide order (`order`), the cover, section starts, fonts. Add or remove a slide by editing `order`. |
| `project/deck.css` | Shared styles and the palette. One place for colours and type sizes. |
| `project/slides/<id>.html` | One slide: a single `<section id="<id>">`. Speaker notes are in its `<aside>`. |

## Edit rules
- One `<section>` per file, with `id` equal to the file name. Slides are 1920×1080 px.
- Keep content bottom at or above y = 920 px (the footer sits below). `./build.sh` then open `dist/index.html` to check.
- Footer slide numbers (`n / 19`) are written by hand in each slide: renumber them when the order changes.
- Classes in use: `eyebrow`, `lead`, `row`, `card` (`blue`, `red`, `grow`), `tag` (`high`, `med`, `low`, `mock`), `step`, `big`, `small`, `foot`, `compact`.
- No percentages or money claims without a source file. Product names (Snyk, Invicti) appear only on the `position` slide.
- Every number on a slide must trace to a file in this repository (`pilot/results.md`, `pilot2/results.md`, `fixtures/`).
- Every slide keeps the footer `DRAFT · execution NOT_RUN · release NOT_ASSESSED`.

## Preview
`./build.sh` creates `dist/index.html` (all slides on one page, notes shown under each slide).

## Putting it back on claude.ai
The live copy is a private Slides artifact (slug `42ad4fc7-1414-4833-9a41-56e15542202b`). It is updated from these same files with the artifact tool `publish_files` (mode patch, `project/deck.json` plus the changed `project/slides/*.html`). Codex edits the files here; Claude or a person with the artifact tool pushes them. Re-check the live version with `get_artifact` before publishing, because anyone may have edited it.
