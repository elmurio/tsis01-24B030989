# Content, privacy and ethics

Rule for all content: every fact on the site comes from me (the author). The AI assistant (Claude) may draft wording and translations, but it may not add facts, numbers, dates, awards or skills that are not in the list in `01_requirements.md` → *Scope*. I review the Russian and English texts myself. I do not speak Kazakh, so the Kazakh text is reviewed by acquaintances who are fluent in Kazakh, and their corrections are applied before release.

## Content inventory (kk, ru, en)

Status values: **planned** → **drafted** → **reviewed** (final state at release v1.0: all blocks reviewed) (checked against the facts and for language quality: ru/en by me, kk by a fluent Kazakh-speaking reviewer). The status is updated as work progresses.

| Block (`data-section`) | Content | Source / owner | kk | ru | en |
| --- | --- | --- | --- | --- | --- |
| — (global) | Navigation labels, language buttons, menu button, skip link, footer, `<title>`, meta description | Author; wording drafted with Claude | reviewed | reviewed | reviewed |
| `intro` | Name, 3rd-year KBTU student, programme, one-sentence introduction | Author | reviewed | reviewed | reviewed |
| `education` | KBTU; programme 6B06102 "Computer Systems and Software"; School-Lyceum No. 131 named after Bauyrzhan Momyshuly, Almaty | Author | reviewed | reviewed | reviewed |
| `subjects` | OOP, Sociology, Calculus 1, Calculus 2, Principles of Programming 1 and 2, Databases — one-line description each, no grades | Author; descriptions drafted with Claude and checked by me | reviewed | reviewed | reviewed |
| `activities` | Sport (gym training), dance — bachata (local competitions, some wins), guitar, anime, billiards; inter-school mathematics olympiad winner's diploma (mentioned in text only) | Author | reviewed | reviewed | reviewed |
| `projects` | This website; Python games from PP2 (Snake; Racer — dodge cars, collect coins) — no link to the code; personal web-hosting server on Fedora (unfinished, learning project) | Author | reviewed | reviewed | reviewed |
| `plans` | Graduate successfully, start working, move to Germany to live and build a career | Author | reviewed | reviewed | reviewed |
| `contact` | University e-mail as a `mailto:` link; GitHub profile link | Author | reviewed | reviewed | reviewed |
| `privacy` | Short privacy statement (what is and is not collected) | Author; drafted with Claude | reviewed | reviewed | reviewed |

### Photographs, icons, certificates and other external items

| Item | Used? | Source / owner | License / note |
| --- | --- | --- | --- |
| Photographs of me | No | — | Not published (decision: no photo). |
| Photographs of other people | No | — | None used, so no permissions are needed. |
| Certificates / diplomas (scans) | No | — | Olympiad diploma and competition results are mentioned in text only; documents are not published. |
| KBTU logo or school emblem | No | Owned by the institutions | Not used: trademarks of third parties. |
| Icons | Only if drawn by me / generated as simple inline SVG in this project | Author | Listed in `LICENSES.md` if any are added. |
| Fonts | System font stack (no external font files) | Operating system of the visitor | No license or third-party request needed. |
| CSS / JS frameworks or libraries | None planned | — | If any are added, they go into `LICENSES.md` with source, owner and license. |

Every reused item added later must be recorded in `LICENSES.md` before it is committed.

## Public / private / omitted

- **Public** — shown on the site and may appear in the repository.
- **Private** — known to me or required by the course, but not shown on the site; may appear only where the course requires it.
- **Omitted** — not published anywhere (site or repository).

| Personal detail | Class | Where it appears / reason |
| --- | --- | --- |
| Full name (Murat Ahmullaev) | Public | Site, README, `submission.json`. |
| University (KBTU), year of study, programme 6B06102 | Public | Required content. |
| Previous school (School-Lyceum No. 131 named after Bauyrzhan Momyshuly, Almaty) | Public | Required content. The city is shown only as the school's location. |
| Completed subjects (names and descriptions) | Public | Required content. |
| Grades, GPA, transcripts | Omitted | Forbidden by the assignment. |
| Hobbies (gym training, bachata dance, guitar, anime, billiards) | Public | Required content. |
| Bachata competition participation and wins | Public (general wording) | Stated as "took part in local competitions, with some wins" — no names of events, dates, places or other dancers. |
| Inter-school mathematics olympiad winner's diploma | Public (text only) | The diploma itself (a document) is omitted. |
| Projects and plans (incl. moving to Germany) | Public | Author confirmed he is comfortable publishing these. |
| University e-mail m_ahmullaev@kbtu.kz | Public | Only contact channel. |
| Student ID (24B030989) | Private | Not shown on the site; appears only in the repository name and `submission.json` because the course requires it. |
| GitHub profile (https://github.com/elmurio) | Public | Linked from the site as a professional link (decided during planning, approved by the author). Before release, every repository visible on the profile is checked for secrets and private data (see finding F-01). |
| Code of the PP2 games (repository `pp2`) | Omitted (no link from the site) | Contains a database password and made-up phone numbers — see finding F-01. The games are described in text only. |
| Photo of me | Omitted | Author's decision. |
| Phone number, home address, date of birth, ID documents | Omitted | Forbidden by the assignment / unnecessary. |
| Family members, friends, classmates, other dancers | Omitted | Information about other people is not published, so no permissions are needed. |
| Server details of the Fedora project (IP addresses, hostnames, configs) | Omitted | Security: could expose a real machine. |
| Hosting, GitHub, e-mail passwords, FTP credentials, tokens | Omitted | Never written into any file or commit. |

## Permissions

The site contains no photographs of or information about any other person, so no permissions were needed. Rakhat Zaure, who reviewed the Kazakh text, agreed to be named with her full name in the report and the repository (consent given to the author on 2026-12-06). The second reviewer is not named. If such content is added later, written permission from that person is obtained first and recorded here (who, what, date) before publishing.

## Risk assessment: oversharing, copyright, false claims, bias, account security

| Risk | What could go wrong | Likelihood / impact | Mitigation | Check |
| --- | --- | --- | --- | --- |
| Oversharing | The site or repo reveals more than needed (photo, phone, address, grades, student ID on the page, server IPs, exact competition details). | Medium / high | Use the classification table above as the whitelist; nothing outside the "Public" rows is published. Student ID only where the course requires it. | Manual review of every page in three languages; `grep` the repo for phone-like numbers, `http://`, "password", IP addresses before tagging `v1.0`. |
| Copyright | Copied text, images, icons, fonts or code from other sites; using KBTU or school logos. | Low / medium | No external images or logos; system fonts; own text; any reused component listed in `LICENSES.md` with its license. | `LICENSES.md` reviewed before release. |
| False claims | AI inflates achievements ("multiple championships", "expert in…"), invents skills, technologies, dates or links, or presents the unfinished Fedora server as finished. | Medium / high | AI may only rephrase facts from the *Scope* list; achievements use the exact wording given by me; unfinished work is labelled. | Every sentence is checked against the fact list in all three languages (AC-09, AC-10). |
| Bias in generated text | AI produces boastful or generic "marketing" tone, clichés, gendered or cultural stereotypes, or a lower-quality Kazakh version than Russian/English. | Medium / medium | Ask for a neutral, factual tone; compare the three versions side by side so that none says more or less than the others; have the Kazakh version checked and corrected by fluent Kazakh-speaking reviewers. | Side-by-side review of kk / ru / en (AC-04). |
| Account security | Someone takes over the GitHub, InfinityFree or e-mail account and changes the site, or credentials leak through the public repo. | Low / high | Strong unique passwords, 2FA on GitHub and e-mail; FTP/hosting credentials never stored in the repo (`.gitignore` for local files); no test logins because there is no authentication. | `git log -p` checked for secrets before tagging; GitHub secret-scanning alerts watched. |
| Visitor privacy | Visitors are tracked without knowing. | Low / medium | No forms, analytics, trackers or third-party scripts; only the language choice is saved in `localStorage`; the privacy statement says so and also mentions that the hosting provider (InfinityFree) may set a technical security cookie and keep server logs. | AC-15. |

### Findings during the review

| ID | Date | Finding | Risk category | Action taken |
| --- | --- | --- | --- | --- |
| F-01 | 2026-12-06 | While checking the planned link to my public PP2 course repository (opened in a private browser window, logged out), I found a hard-coded PostgreSQL password in the code, similar to passwords I really use, and made-up phone numbers used as test data in a project. | Oversharing, account security | The link to the PP2 repository was removed from the plan and from all documents; Snake and Racer are described on the site without a link (AC-10 changed accordingly). I am changing the leaked password and any account that used a similar one myself. A secret stays in the Git history even after it is deleted from the code, so the repository needs to be cleaned or made private before the GitHub profile link goes live. |

Lesson: every link from the site is checked from a logged-out browser before publishing, including the repositories reachable from a linked profile.

## Contact method

- A `mailto:m_ahmullaev@kbtu.kz` link and a link to the GitHub profile https://github.com/elmurio in the `contact` section.
- Why: the university address is already semi-public, is not tied to my personal accounts, and can be replaced if it attracts spam. No phone number, messenger or home address is published.
- No contact form: a form would collect visitors' data and need server-side mail handling, which InfinityFree's free plan restricts.
- The privacy statement (in kk, ru and en) states: no forms, no analytics or tracking cookies, only the language choice is stored in the browser, and the host (InfinityFree) may set a technical security cookie and keep standard server logs.
