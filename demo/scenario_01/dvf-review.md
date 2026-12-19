# Scenario 01 · DVF assessment and what it changed in the deck

> DRAFT · expert judgment, not measured · execution NOT_RUN · release NOT_ASSESSED

## Source
A separate Codex session on 19 Dec 2026 (thread "Kiểm tra trạng thái repo") wrote a DVF (Desirability, Viability, Feasibility) assessment of Bank of Anthos for this demo, from the repository's documents. It ran nothing and changed no file. This page records what we took from it. The full text stays in that session.

## Scores as given (weights 40 / 30 / 30 for a hackathon setting)
| Dimension | Score | Main gap |
|---|---:|---|
| Desirability | 8.5 / 10 | No developer or reviewer feedback; no proof it beats default Cursor |
| Viability | 7.0 / 10 | No measured time or cost (ROI evidence maturity scored 2 / 10) |
| Feasibility | 8.0 / 10 | Nothing run: no Cursor, no runtime, no approved baseline |
| Overall | 7.9 / 10 | Conditional go |

These are the assessor's judgment. They are not measurements and not validated with users, and the deck says so.

## What we adopted
- A "Why not just ask the AI to review it?" slide (largest desirability risk): design intent only, pilot arms A / B / C named, comparison marked not run.
- A DVF slide (main track) and a risk table (appendix) that shows where each DVF risk stands in this deck.
- The limits slide now leads with: ATLAS generating this map from a new requirement is not shown; the maps were prepared in a guided text session.
- ROI slide: four things to measure (review time, share of recommendations a developer accepts, share of items with a valid file-and-line source, cost per review) and a break-even idea, with no numbers.
- Decisions slide: a usability check with developers and security reviewers, and "change the requirement and show the map change" (30 days vs 12 months, CSV vs PDF).

## What we did not adopt, and why
- **The illustrative dollar example** (50 developers, 30 minutes saved per review, an hourly rate, an annual figure). Every input was assumed. Our rule is no figure without a measurement. Kept only as a method: break-even minutes per review.
- **A live AI-assisted demo (level 3).** The owner chose slides plus a short video, not live. Target is level 2: slides and the interactive map.
- **"HTML viewer not verified."** Outdated: it was opened in a browser, all 8 threats highlight, no console errors.

## Where the DVF risks stand in the deck
| Risk | Priority | Status | Where |
|---|---|---|---|
| Output judged hand-prepared | Critical | Open | Limits slide; needs an automated run from a requirement |
| No added value over default Cursor | Critical | Partly | Slide 3; pilot needed |
| No productivity or ROI numbers | Critical | Open | ROI slide is a measurement plan |
| Business rules not confirmed | High | Open | D04 owner approval |
| Too technical for business audience | High | Addressed | Plain main track, engineer appendix |
| Live demo fails | High | Addressed | Slides, video, offline viewer |
| Sample app not an enterprise system | High | Open | Limits slide; pilot on a bank repo |
| Too much time on framework | Medium | Addressed | One scenario only |

## Suggested usability questions (from the assessment)
1. Does this output help you understand the feature faster?
2. Which recommendation would you really apply in the PR?
3. Which would you drop as unnecessary?
4. Would you use it in your daily workflow?
5. Could you make a review decision faster with it?

`changed_files=[] · DRAFT ONLY · execution NOT_RUN · release NOT_ASSESSED`
