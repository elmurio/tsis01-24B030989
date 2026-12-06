# AI workflow and agentic review

## AI workflow

| Stage | Tool | What the AI did | What I did | Record |
| --- | --- | --- | --- | --- |
| Planning | Claude (claude.ai, Claude Opus 5.5) | Work plan, requirements, privacy review, README/AGENTS drafts | Gave all facts, answered missing questions, found the leaked password in my PP2 repository (F-01) | `ai/exchange-01.md` |
| Implementation | Claude | First version of the site in `src/`, evidence | Wrote the implementation prompt (dark 60/30/10 theme, colours), deployed to InfinityFree | `ai/exchange-02.md`, `docs/evidence/initial-prompt.md` |
| Refactoring | Claude | Compact two-column mobile menu (DEF-01) | Found the problem in my manual phone test, chose the two-column layout | `ai/exchange-03.md` |
| Debugging | Claude | Found the cached-file cause and added `?v=N` (DEF-02) | Re-uploaded, confirmed the cause with an incognito tab | `ai/exchange-04.md` |
| Testing | Claude | Test suite and automated checks (found DEF-03); matched the Kazakh reviewer's corrections to the site text and recommended which to accept | Manual tests, Lighthouse, organised two Kazakh reviewers, decided on each correction (DEF-04) | `ai/exchange-05.md`, `docs/04_testing.md` |
| Review | **ChatGPT (free plan)** — a different AI that had not seen how the site was built | Independent code review, findings R-01 … R-06 | Asked for the review, decided on every finding, provided the official KBTU course names | `ai/exchange-06.md` |

I used a second AI for the review on purpose: Claude wrote most of the code, so a reviewer without that context is less likely to defend its own decisions.

## Context given to the agent

- **Tool:** ChatGPT, free plan, new chat on 2026-12-06.
- **Input:** one file, [`evidence/review-input.txt`](evidence/review-input.txt): `AGENTS.md`, `docs/requirements.csv`, `src/index.html`, `src/css/style.css`, `src/js/app.js` and the three dictionaries (state of commit `acc9599`).
- **Not given:** `docs/01_requirements.md`, `docs/02_content_privacy.md`, `README.md`, `docs/tests.csv` (to keep the input small). This omission is the reason for findings R-03 and R-04 — a limitation of my review setup.
- **Prompt (exact):**

  ```text
  Do a strict code review of this personal website (all files are in the attached review-input.txt). Check it against AGENTS.md and the requirements in requirements.csv: correctness, security, privacy, accessibility (WCAG 2.1 AA), code quality and translation consistency between kk/ru/en. Give a numbered list of findings with IDs R-01, R-02, …; for each: file, problem, why it matters, suggested change, severity (high/medium/low). Do not rewrite the whole code.
  ```
- **Full response:** [`evidence/review-output-chatgpt.md`](evidence/review-output-chatgpt.md). Verdict: "changes required", 6 findings, no security vulnerability found.

## Review findings

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
| --- | --- | --- | --- | --- |
| R-01 | The privacy statement says the site "does not collect any personal data", but also says the host keeps server logs, which can contain IP addresses (medium) | accepted | Correct: the two sentences contradicted each other. The statement now says that the website *itself* collects no personal data (no forms, analytics or tracking cookies); the host paragraph stays | `f6a198d`; `privacy.p1` in `src/js/i18n/*.js`, `src/index.html`; T-15 |
| R-02 | Course names (Principles of Programming 1/2, Calculus 1/2) are left in English in the Russian and Kazakh versions (medium) | accepted | First I wanted to keep them as official English titles, but I checked the KBTU websites: KBTU has official Russian and Kazakh names. All course names now use them — RU: Принципы программирования 1/2, Исчисление 1/2; KK: Бағдарламалау принциптері 1/2, Есептеу 1/2; also KK Деректер базасы and Объектке негізделген бағдарламалау (corrected to the KBTU wording); the course name in the games description too | `f6a198d` (ru), `4c6dce1` (kk); `check_i18n.py` OK; T-04, T-08 |
| R-03 | `02_content_privacy.md` and `01_requirements.md` were not included, so privacy cannot be verified (high, "verification blocker") | rejected | Not a defect of the site: the documents exist; I simply did not include them in the review input. The published content was already checked against the allowed-facts list (*Scope*) in all three languages by T-07 … T-11 and the privacy classification in `02_content_privacy.md`. I noted the limitation of my review input above | `docs/01_requirements.md` (Scope), `docs/02_content_privacy.md`; T-07 … T-11, T-25 |
| R-04 | README and `tests.csv` are missing; NFR-07 requires instructions on how to change content (medium) | corrected | Both files already existed, so the suggested "add README and tests.csv" was not needed. But the check showed a real gap: the README did not explain how to change the site's text, as NFR-07 promises. Instead of creating the files, I added a "How to change content" section (dictionaries, `data-i18n`, `check_i18n.py`, cache-busting) | `f6a198d`; `README.md` → *How to change content* |
| R-05 | The English fallback for missing keys can hide incomplete translations (low) | accepted | The fallback stays for visitors, but a missing translation must be caught before release. Added `check_i18n.py`: fails on missing, empty, unused or untranslated keys. On its first run it immediately found the four Kazakh course names that were still in English (R-02) | `f6a198d`; `docs/evidence/check_i18n.py`; run before every release (`AGENTS.md`, `README.md`) |
| R-06 | Accessibility and responsiveness are not demonstrated by tests: keyboard, rendered contrast incl. hover/active, 375/768/1280 px, Lighthouse, screen reader (medium) | accepted | Most of it was already tested but not visible to the reviewer (T-12, T-16, T-24, Lighthouse Accessibility 100). Two real gaps were closed with new tests: rendered contrast of all 96 text elements per language and of hover / focus / active states (lowest 6.05:1), and Shift+Tab / Enter / Escape in the mobile menu. A screen-reader test was **not** done — no screen reader was available — and is listed as a limitation | `f6a198d`; `docs/evidence/test_suite.py`; T-32, T-33; `docs/04_testing.md` |

Summary: 4 accepted (R-01, R-02, R-05, R-06), 1 corrected — accepted in a changed form (R-04), 1 rejected (R-03).

## What I learned from the review

- An independent reviewer found a real contradiction in the privacy text (R-01) that both I and the first AI had missed.
- The reviewer can only judge what it is given: two of six findings (R-03, R-04) came from my incomplete review package, not from the site.
- I changed my own first decision on R-02 after checking a primary source (the KBTU website) instead of keeping the assumption that the English titles were the only official ones.
