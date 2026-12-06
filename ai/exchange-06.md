---
id: 6
date: 2026-12-06
tool: ChatGPT (chatgpt.com)
model: ChatGPT, free plan (model name not shown)
stage: review
---
## Prompt summary
Independent strict code review of the website by a second AI that had not seen how it was built: correctness, security, privacy, WCAG 2.1 AA, code quality and kk/ru/en consistency against AGENTS.md and requirements.csv. Input: docs/evidence/review-input.txt.

## Exact prompt
```text
Do a strict code review of this personal website (all files are in the attached review-input.txt). Check it against AGENTS.md and the requirements in requirements.csv: correctness, security, privacy, accessibility (WCAG 2.1 AA), code quality and translation consistency between kk/ru/en. Give a numbered list of findings with IDs R-01, R-02, …; for each: file, problem, why it matters, suggested change, severity (high/medium/low). Do not rewrite the whole code.
```

## Complete response
Saved unedited in `docs/evidence/review-output-chatgpt.md`.

## Output used
Findings R-01 … R-06 → decisions in `docs/05_ai_review.md`; fixes in commits f6a198d and 4c6dce1 (implemented with Claude).

## Problems found
R-03 and R-04 were caused by my incomplete review package (01/02 docs, README and tests.csv not included), not by the site. The reviewer could not run the site, so it could not see the existing test results.

## Changes made
Accepted R-01, R-02, R-05, R-06; modified R-04 (README section instead of new files); rejected R-03. For R-02 I checked the official KBTU course names in Russian and Kazakh myself.

## Verification sources
KBTU website (official course names), docs/evidence/check_i18n.py, docs/evidence/test_suite.py (26/26 PASS), docs/tests.csv T-32 … T-34.
