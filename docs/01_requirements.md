# Requirements baseline

Project: TSIS #01 — vibe-coded personal website of Murat Ahmullaev (KBTU).
Site: https://murat-ahmullaev.ifree.page · Repository: https://github.com/elmurio/tsis01-24B030989
Machine-readable list of all IDs: [`requirements.csv`](requirements.csv). The IDs below are stable and are reused in `tests.csv`, `03_design.md` and `05_ai_review.md`.

## Target audience

| Audience | What they need from the site |
| --- | --- |
| Course teacher / grader (primary) | Check that the required content is present and correct in kk, ru and en, and that the site meets the course's technical rules. |
| Prospective employers and recruiters, including abroad (e.g. Germany) | A short, honest overview of education, skills, projects and plans, in English, plus a way to get in touch. |
| Fellow students, friends and family | A Kazakh- or Russian-language page about who I am and what I do. |
| Visitors using a phone, keyboard only or a screen reader | The same content, readable and usable without a mouse or a wide screen. |

## User goals

1. Read the whole site in Kazakh, Russian or English and switch languages from any main page without getting lost.
2. Quickly find education (KBTU, major, previous school), completed subjects, hobbies and achievements, projects and future plans.
3. Contact the author through a channel that does not expose unnecessary personal data.
4. Use the site comfortably on a phone (375 px wide) and on a desktop.

## Scope

In scope (release v1.0):

- A static, multilingual (kk / ru / en) personal website with these content blocks: `intro`, `education`, `subjects`, `activities`, `projects`, `plans`, `contact`, `privacy`.
- A language switcher on every main page (`data-testid="lang-kk|lang-ru|lang-en"`); switching updates `<html lang>`, the page title and the meta description.
- The selected language is remembered in the visitor's browser (`localStorage`).
- Responsive layout (mobile menu with `data-testid="menu"` when the navigation is collapsed), accessible navigation, light animations.
- Deployment to InfinityFree at `https://murat-ahmullaev.ifree.page` over HTTPS.
- Engineering evidence in this repository: requirements, privacy review, design and UML, tests, AI exchanges, agentic review, deployment and reflection.

Content facts that the site may state (provided by the author, not to be expanded by AI):

- Murat Ahmullaev, 3rd-year student at KBTU, programme 6B06102 "Computer Systems and Software" (Вычислительная техника и программное обеспечение).
- Previous school: School-Lyceum No. 131 named after Bauyrzhan Momyshuly, Almaty.
- Completed subjects: Object-Oriented Programming, Sociology, Calculus 1, Calculus 2, Principles of Programming 1, Principles of Programming 2, Databases.
- Hobbies: sport (gym training), dance — bachata (took part in local competitions, with some wins), guitar, anime, billiards.
- Achievement: winner's diploma of an inter-school mathematics olympiad (corrected from "school" after the Kazakh review — the olympiad was held between schools).
- Projects: this website; Python games made in PP2 (Snake; Racer, where the player dodges cars and collects coins) — described without a link (the code repository is not safe to publish, see `02_content_privacy.md`); a learning personal web-hosting server on Fedora (not finished, no public link).
- Plans: graduate successfully, start working, move to Germany to live and build a career there.
- Contact: m_ahmullaev@kbtu.kz; GitHub profile https://github.com/elmurio.

## Constraints

- Deadline: 6 December 2026, 23:59 (UTC+5). Only the commit tagged `v1.0` and entered in the MS Form is graded.
- Hosting: InfinityFree free plan and free subdomain only; nothing may be bought for the project (hosting, domain, AI subscriptions).
- Vibe-coding platform: Claude (claude.ai), used through an existing subscription of a family member's account that I already used for my studies; no subscription was bought for this project.
- The repository is public: no passwords, tokens, hosting credentials, phone number, address, grades, documents or private photos, including in the commit history.
- Required markers for automated checks: `data-testid` language buttons, `data-section` blocks, `<meta charset="utf-8">`, viewport meta, meaningful `<title>`, alt text on every image, no horizontal scroll at 375 px, no `http://` assets.
- Individual work: the design and text must be my own and must not resemble another student's site.

## Risks

| ID | Risk | Likelihood / impact | Mitigation |
| --- | --- | --- | --- |
| RK-01 | Deadline is the same day; not all tasks are finished. | High / high | Work by priority: the site and the required docs first, then the PDF, presentation and polish. Commit after each step. |
| RK-02 | Kazakh translation by AI is inaccurate or unnatural. | Medium / high | I do not speak Kazakh, so the Kazakh text (drafted with Claude) is reviewed by acquaintances who are fluent in Kazakh; their corrections are applied and recorded in `04_testing.md`. Untranslated text counts as a failed requirement. |
| RK-03 | AI adds made-up facts or exaggerates achievements. | Medium / high | Only facts in the Scope list are allowed; every generated text is checked against it (see `02_content_privacy.md`). |
| RK-04 | InfinityFree's anti-bot check, file limits or slow propagation interfere with the deployed site or the automated checks. | Medium / medium | Deploy early, test the public HTTPS URL, record hosting limitations in `06_deployment.md` and `submission.json`. |
| RK-05 | A secret (FTP password, token) is committed by mistake. | Low / high | `.gitignore` for local credential files, no credentials in any doc, `git log -p` check before tagging. |
| RK-06 | The site looks like a classmate's AI-generated site. | Medium / high | Own content, own layout choices and colours, documented design decisions. |

## Exclusions

- No login or authentication, and therefore no private/restricted area. Private content is simply not published.
- No photos of me or of anyone else, no phone number, no home address, no date of birth, no grades, no scans of diplomas or other documents.
- No contact form or server-side code. Contact is a `mailto:` link (InfinityFree's free plan restricts PHP `mail()`, and a form would also collect visitor data).
- No analytics, cookies set by me, trackers or third-party scripts.
- No custom domain and no paid services.
- Languages beyond kk / ru / en are not part of v1.0.

## Backlog and iterations

Prioritised backlog (MoSCoW → `priority` in the CSV: Must = high, Should = medium, Could = low):

| Rank | Item | Requirement IDs | Priority | Iteration |
| --- | --- | --- | --- | --- |
| 1 | Page skeleton with all eight `data-section` blocks and the required meta tags | FR-04…FR-10, FR-12, NFR-08 | high | 1 |
| 2 | Full kk / ru / en content and the language switcher that changes `<html lang>` | FR-01, FR-02, NFR-08 | high | 1 |
| 3 | Navigation menu and responsive layout down to 375 px, mobile menu | FR-11, NFR-01 | high | 1 |
| 4 | Contact link and privacy statement | FR-10, NFR-04 | high | 1 |
| 5 | First deployment to InfinityFree over HTTPS | NFR-05 | high | 1 |
| 6 | Remember the chosen language; first-visit default from the browser language | FR-03 | medium | 2 |
| 7 | Per-language `<title>` and meta description | FR-12 | medium | 2 |
| 8 | Accessibility pass: skip link, focus styles, contrast, keyboard use | NFR-03 | high | 2 |
| 9 | Performance and compatibility pass; no unused code | NFR-06, NFR-07, NFR-09 | medium | 2 |
| 10 | Light animations that respect `prefers-reduced-motion` | FR-13 | low | 2 |

**Iteration 1 — working multilingual site (MVP).** Goal: every required content block exists in three languages, language switching works, the layout is usable on a phone and on a desktop, and a first version is deployed over HTTPS.

**Iteration 2 — quality and launch.** Goal: language memory, per-language metadata, accessibility, performance, animations, then the testing, agentic review and fixes needed for the `v1.0` release.

### Changes after supervision checkpoints

No supervision checkpoints took place: the teacher gave the assignment and the deadline, and the project was done independently. Changes to the backlog therefore came from my own checks, not from teacher feedback (details in `08_checkpoints.md`):

| When | Source | What changed in the backlog / requirements |
| --- | --- | --- |
| Planning | My own check of the PP2 repository (F-01) | Link to the PP2 code removed; AC-10 changed to "no link to the games' code" |
| Iteration 1 | My manual test on a phone (DEF-01) | Compact two-column mobile menu; AC-13 now requires the menu to cover less than half of the screen |
| Iteration 1 | Re-test on the deployed site (DEF-02) | Cache-busting rule added to `AGENTS.md` |
| Iteration 2 | Screenshot review during testing (DEF-03) | Desktop header must stay in one row in all languages; compact menu below 1152 px |

## Functional requirements

| ID | Requirement | Priority | Iter. |
| --- | --- | --- | --- |
| FR-01 | The visitor can switch between Kazakh, Russian and English from every main page using buttons marked `data-testid="lang-kk"`, `"lang-ru"`, `"lang-en"`. | high | 1 |
| FR-02 | Switching language replaces all visible text (content, navigation labels, buttons) and sets `<html lang>` to `kk`, `ru` or `en`. | high | 1 |
| FR-03 | The chosen language is remembered across reloads; on a first visit the site picks kk or ru if the browser prefers it, otherwise English. | medium | 2 |
| FR-04 | The home page shows a short introduction (name, KBTU, year, programme) in the `intro` section. | high | 1 |
| FR-05 | The `education` section shows KBTU, the programme 6B06102 "Computer Systems and Software" and the previous school, School-Lyceum No. 131 named after Bauyrzhan Momyshuly (Almaty). | high | 1 |
| FR-06 | The `subjects` section lists the completed subjects, each with an accurate one-line description. | high | 1 |
| FR-07 | The `activities` section shows hobbies, extracurricular activities and achievements. | high | 1 |
| FR-08 | The `projects` section describes the projects and links only to resources that are safe to publish; unfinished work is labelled as unfinished. | high | 1 |
| FR-09 | The `plans` section describes study and career plans. | high | 1 |
| FR-10 | The `contact` section offers an e-mail link and a GitHub profile link, and the `privacy` section contains a short privacy statement. | high | 1 |
| FR-11 | A navigation menu links to every section; on narrow screens it collapses behind a button marked `data-testid="menu"`. | high | 1 |
| FR-12 | Each language has its own meaningful `<title>` and meta description. | medium | 2 |
| FR-13 | Sections appear with light animations that are disabled when the visitor prefers reduced motion. | low | 2 |

## Non-functional requirements

| ID | Quality | Requirement (measurable) | Priority | Iter. |
| --- | --- | --- | --- | --- |
| NFR-01 | Responsiveness | No horizontal scrolling at 375 px width; layout tested at 375 px, 768 px and ≥ 1280 px. | high | 1 |
| NFR-02 | Usability | Any section is reachable in at most 2 clicks/taps from any page state; the same terms are used across all three languages. | high | 1 |
| NFR-03 | Accessibility | Semantic landmarks (`header`, `nav`, `main`, `footer`), one `h1`, alt text on every image, visible keyboard focus, text contrast ≥ 4.5:1 (WCAG 2.1 AA); Lighthouse Accessibility ≥ 90. | high | 2 |
| NFR-04 | Privacy | The site and repository contain none of the items classified as private or omitted in `02_content_privacy.md`; the only stored data is the language choice in `localStorage`. | high | 1 |
| NFR-05 | Security | Served only over HTTPS; no `http://` assets; no third-party scripts; no secrets in the repository or its history. | high | 1 |
| NFR-06 | Performance | Total page weight under 500 KB; Lighthouse Performance (mobile) ≥ 85 on the deployed site. | medium | 2 |
| NFR-07 | Maintainability | Translatable text is kept separate from layout (one dictionary per language); no unused code or placeholder text; README and AGENTS describe how to change content. | medium | 2 |
| NFR-08 | Internationalisation | All files are UTF-8 with `<meta charset="utf-8">`; Kazakh letters (ә, ғ, қ, ң, ө, ұ, ү, һ, і) display correctly on the deployed site. | high | 1 |
| NFR-09 | Compatibility | Works in current Chrome, Firefox and Edge on desktop and in Chrome (Android) / Safari (iOS) on mobile. | medium | 2 |

## User stories and acceptance criteria

**US-01** (FR-01, FR-02) — As a Russian-speaking visitor, I want to read the site in Russian, so that I understand everything without translating.
- **AC-01** Given the home page is open in another language, When I click RU, Then all visible text is in Russian and `<html lang>` is `ru`.
- **AC-02** Given I chose Russian, When I reload the page, Then the site is still in Russian. *(FR-03)*

**US-02** (FR-01, FR-02, FR-12) — As a Kazakh-speaking visitor, I want to read the site in Kazakh, so that I can use my native language.
- **AC-03** Given I am in any section, When I click KK, Then all visible text, the navigation and the page title are in Kazakh and `<html lang>` is `kk`.
- **AC-04** Given the Kazakh version is shown, When I look at the text, Then Kazakh-specific letters display correctly and no Russian or English text is left untranslated.

**US-03** (FR-03, FR-04) — As an English-speaking recruiter, I want to see the site in English and understand who Murat is right away, so that I can decide whether to read on.
- **AC-05** Given my browser prefers neither Kazakh nor Russian and I have no saved choice, When I open the site, Then it opens in English and `<html lang>` is `en`.
- **AC-06** Given the home page is open, When I read the top of the page, Then I see the name, KBTU, the year of study and the programme without scrolling on a 1280 px screen.

**US-04** (FR-05, FR-06) — As the course teacher, I want to find education and completed subjects quickly, so that I can check the required content.
- **AC-07** Given the site in any language, When I open the Education section, Then KBTU, programme 6B06102 and School-Lyceum No. 131 (Almaty) are shown.
- **AC-08** Given the Subjects section, When I read it, Then all seven completed subjects are listed, each with a short description, and no grades are shown.

**US-05** (FR-07, FR-08, FR-09) — As a recruiter, I want to see activities, projects and plans, so that I can judge interests and skills.
- **AC-09** Given the Activities section, When I read it, Then hobbies (gym, bachata, guitar, anime, billiards), the bachata competitions and the inter-school mathematics olympiad diploma are shown, without exaggeration.
- **AC-10** Given the Projects section, When I read it, Then this website, the Snake and Racer games and the Fedora hosting server are described, the server is marked as unfinished, the games have no link to their code, and every link that is present opens over HTTPS.
- **AC-11** Given the Plans section, When I read it, Then the study and career plans (graduate, start working, move to Germany) are shown.

**US-06** (FR-11, NFR-01) — As a mobile visitor, I want a layout that fits my phone, so that I can read and navigate without zooming.
- **AC-12** Given a 375 px wide screen, When the page loads, Then there is no horizontal scrolling and text is readable without zooming.
- **AC-13** Given a 375 px wide screen, When I tap the menu button, Then the navigation and the three language buttons appear, and choosing a section closes the menu and shows that section.

**US-07** (FR-10, NFR-04) — As a visitor, I want to contact Murat and know what happens with my data, so that I can reach him safely.
- **AC-14** Given the Contact section, When I click the e-mail link, Then my mail app opens a new message to m_ahmullaev@kbtu.kz, and the GitHub link opens https://github.com/elmurio over HTTPS.
- **AC-15** Given the Privacy section in any language, When I read it, Then it says that no forms, analytics or tracking cookies are used, only the language choice is stored in my browser, and the host may use a technical security cookie and server logs.

**US-08** (NFR-03) — As a keyboard-only visitor, I want to use the whole site without a mouse, so that I am not excluded.
- **AC-16** Given the home page, When I press Tab repeatedly, Then a "skip to content" link appears first and every link and button receives a visible focus outline in a logical order.
