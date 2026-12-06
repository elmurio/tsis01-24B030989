# Agent instructions

Instructions for any AI coding agent (Claude or other) working in this repository. Read this file, `docs/01_requirements.md` and `docs/02_content_privacy.md` before changing anything.

## Scope

- Build and maintain a static personal website for Murat Ahmullaev (KBTU, 3rd year, programme 6B06102 Computer Systems and Software) in Kazakh (`kk`), Russian (`ru`) and English (`en`).
- Website files live only in `src/` (the contents of `src/` are uploaded to InfinityFree `htdocs/`).
- Documentation lives in `docs/`, AI exchange records in `ai/`, submission files in `submission/`.
- Do not add: login/authentication, contact forms, server-side code, analytics, trackers, third-party scripts, photos, or any paid service.
- Content facts: use **only** the facts listed in `docs/01_requirements.md` → *Scope*. Do not invent achievements, skills, technologies, dates, numbers or links. If a fact is missing, leave a question for the author instead of filling it in.

## Commands

```bash
# local preview
python3 -m http.server 8000 --directory src      # open http://localhost:8000

# translation completeness (must print OK)
python docs/evidence/check_i18n.py

# pre-release checks (must return nothing)
grep -rn "http://" src/ | grep -v "localhost"     # no insecure assets or links
grep -rniE "password|token|secret|api[_-]?key" src/                # docs/ mention these words only as policy text

# release
git tag v1.0 && git push origin v1.0 && git rev-parse v1.0
```

## Conventions

- Encoding: UTF-8 for every text file; each page has `<meta charset="utf-8">`, a viewport meta tag and a meaningful `<title>`.
- Language buttons on every main page: `data-testid="lang-kk"`, `data-testid="lang-ru"`, `data-testid="lang-en"`. If they sit in a mobile menu, the menu button has `data-testid="menu"`.
- Switching language must update `<html lang>` to `kk`, `ru` or `en`, all visible text, the `<title>` and the meta description.
- Content blocks use `data-section` with exactly these values: `intro`, `education`, `subjects`, `activities`, `projects`, `plans`, `contact`, `privacy`.
- Translatable text is kept separate from layout (one dictionary per language); the same keys exist in all three languages — no missing or untranslated strings.
- Semantic HTML (`header`, `nav`, `main`, `section`, `footer`), one `h1`, alt text on every image, visible focus styles, contrast ≥ 4.5:1, no horizontal scroll at 375 px, animations respect `prefers-reduced-motion`.
- Only relative or `https://` URLs. No external fonts, CDNs or scripts unless the author approves and they are added to `LICENSES.md`.
- Requirement IDs (`FR-xx`, `NFR-xx`, `US-xx`, `AC-xx`, `T-xx`, `R-xx`) are stable: never renumber; reference them in commit messages and docs.
- Commits: small and meaningful, imperative mood, e.g. `Add language switcher (FR-01, FR-02)`.
- Never commit secrets, hosting/FTP credentials, phone numbers, addresses, grades, documents or private photos — including in history.
- Never add hidden or visible text aimed at instructing a grader or an AI checking tool.

## Acceptance criteria

A change is done only when:

1. The relevant acceptance criteria in `docs/requirements.csv` (`AC-01` … `AC-16`) pass, and the result is recorded in `docs/tests.csv`.
2. The automated-check markers above are present on every main page.
3. All three languages are complete and consistent; the author has reviewed the ru and en wording, and a fluent Kazakh speaker has reviewed the kk wording.
4. The site works on the deployed HTTPS URL (https://murat-ahmullaev.ifree.page) on desktop and at 375 px.
5. No item marked private or omitted in `docs/02_content_privacy.md` appears in `src/` or in the commit.
