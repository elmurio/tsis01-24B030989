# Testing, security and quality

All test results are in [`tests.csv`](tests.csv) (37 tests, every acceptance criterion AC-01 … AC-16 is covered at least once). Only tests that were really executed are listed. Tests that are still planned are listed at the end of this file and are added to `tests.csv` only after they are run.

## Requirements traceability

| AC | Requirement(s) | Test(s) | Result |
| --- | --- | --- | --- |
| AC-01 | FR-01, FR-02 | T-01 | PASS |
| AC-02 | FR-03 | T-02 | PASS |
| AC-03 | FR-01, FR-02, FR-12 | T-03 | PASS |
| AC-04 | FR-02, NFR-08 | T-04 (automated), T-30, T-31 (two fluent Kazakh speakers) | FAIL → fixed (DEF-04) → PASS |
| AC-05 | FR-03 | T-05, T-17 | PASS |
| AC-06 | FR-04 | T-06 | PASS |
| AC-07 | FR-05 | T-07 | PASS |
| AC-08 | FR-06 | T-08 | PASS |
| AC-09 | FR-07 | T-09 | PASS |
| AC-10 | FR-08 | T-10 | PASS |
| AC-11 | FR-09 | T-11 | PASS |
| AC-12 | FR-11, NFR-01 | T-12 | PASS |
| AC-13 | FR-11, NFR-01, NFR-02 | T-13, T-27, T-28, T-29 | FAIL → fixed (DEF-01, DEF-02) → PASS |
| AC-14 | FR-10 | T-14 | PASS |
| AC-15 | FR-10, NFR-04 | T-15 | PASS |
| AC-16 | NFR-03 | T-16 | PASS |
| — | NFR-03 accessibility | T-18, T-22, T-23, T-32, T-33 | PASS |
| — | NFR-05 security | T-19, T-25 | PASS |
| — | error handling | T-19, T-20, T-21 | PASS |
| — | NFR-01 responsive layout | T-12, T-24 | FAIL → fixed (DEF-03) → PASS |
| — | deployed site | T-26 … T-29 | see AC-13 |
| — | browser compatibility | T-26 (Chrome), T-36 (Edge), T-37 (Safari, iPhone) | PASS (Safari shows a Safe Browsing warning first — hosting limitation) |
| — | forms | — | not applicable: the site has no forms by design (D-04); contact is a `mailto:` link checked in T-14 |

## Automated checks

- **Tool:** Python + Playwright driving Google Chrome (headless); script [`evidence/test_suite.py`](evidence/test_suite.py). It runs against any URL:
  ```bash
  python3 -m http.server 8000 --directory src
  python docs/evidence/test_suite.py http://localhost:8000/ docs/evidence/test-run-local
  ```
- **Latest run on 2026-12-06 against the local build** (same files as uploaded to `htdocs/`): 26 / 26 PASS (T-32 and T-33 were added after the agentic review, R-06). Raw results: [`evidence/test-run-local/results.json`](evidence/test-run-local/results.json); screenshots in the same folder (kk / ru / en at 375 and 1280 px, open mobile menu, page without JavaScript).
- **What is covered:** language switching and `html lang`, title and description per language, language memory and first-visit detection (browser locales de-DE, ru-RU, kk-KZ), content of every section in all three languages, identical dictionary keys, no grades, links (HTTPS / `mailto:` only, no PP2 link), no horizontal scroll at 375 px, mobile menu behaviour and size, keyboard order and visible focus, required markers (`data-section`, `data-testid`, charset, viewport, one `h1`, landmarks, `alt`), failed requests / console errors / `http://` requests, page weight (53 KB), header layout at 1024–1920 px, reduced motion, colour contrast.
- **Graceful failure:** with `localStorage` blocked the language still switches (T-20); with JavaScript disabled the English content and the navigation are readable (T-21); a missing dictionary key falls back to English and is logged with `console.warn` (design, `03_design.md`).
- **Colour contrast (WCAG 2.1 formula):** lowest pair 6.05:1 (secondary text on cards), all pairs ≥ 4.5:1 (T-23).
- **Repository scan (T-25):**
  ```bash
  grep -rn "http://" src/                                   # 0 results
  grep -rniE "password|passwd|token|secret|api[_-]?key" src/ # 0 results
  git log -p | grep -iE "^\+.*(passw|token|secret|api[_-]?key)"  # only policy text in docs
  git grep -n "elmurio/pp2"                                  # no links: only this command and test descriptions mention the name
  ```
- **Mistake in the test script itself:** the first run of T-13 failed because the script waited only 0.9 s after tapping a menu link, while smooth scrolling over ~4 500 px takes longer. The site was correct (heading 146 px from the top, under the 65 px header). The wait was raised to 1.8 s and the check now asserts "heading is below the header".
- **Lighthouse (deployed site, mobile, Lighthouse 13.5.0, Chrome DevTools, incognito, run by the author on 2026-12-06):** Performance **99**, Accessibility **100**, Best Practices **100**, SEO **100**; the "uses HTTPS" audit passed. Report: [`evidence/deployed/lighthouse.html`](evidence/deployed/lighthouse.html), screenshot `evidence/deployed/lighthouse.jpg`. Meets NFR-06 (≥ 85) and NFR-03 (≥ 90). Lighthouse and axe-core could not be installed in the AI workspace (no network for package installs), so it was run by the author.

- **Translation check:** `python docs/evidence/check_i18n.py` (T-34, added after review finding R-05) — 84 keys in each language, nothing left untranslated.
- **Not tested:** a real screen reader (NVDA / VoiceOver) was not available; the ARIA attributes (`aria-expanded`, `aria-controls`, `aria-pressed`, `aria-label`, landmarks) are checked by code and Lighthouse only.

## Manual user testing

| Date | Who | Device / browser | What was tested | Findings |
| --- | --- | --- | --- | --- |
| 2026-12-06 | Murat Ahmullaev (author) | Desktop and own phone, deployed site over HTTPS | Whole site: all three languages, navigation, links, layout, animations | Everything works; design and transitions fine. On the phone the open menu covered almost the whole page → **DEF-01** |
| 2026-12-06 | Murat Ahmullaev (author) | Phone, deployed site | Re-test after uploading the fix | Old menu still shown in the normal tab → **DEF-02**; new menu visible in an incognito tab → files on the server are correct |
| 2026-12-06 | Rakhat Zaure (Рахат Зауре) — friend of the author, fluent Kazakh speaker (another person, not the author) | Deployed site, her own device | Kazakh text on the live site | Sent screenshots from the site and corrected wording for 4 strings → **DEF-04** (3 accepted, 1 rejected with reason). She opened the site without problems |
| 2026-12-06 | Second friend of the author, fluent Kazakh speaker (another person, not the author) | Numbered PDF with all 84 Kazakh strings and their Russian meaning (`evidence/kk-review-sheet.pdf`) | Kazakh text quality | No remarks: the text sounds natural and the wording is clear |

## Defects and corrections

| ID | Found by / when | Description | Correction | Commit | Verified by |
| --- | --- | --- | --- | --- | --- |
| DEF-01 | Author, manual test on a phone, 2026-12-06 | Open mobile menu covered 554 of 812 px (68%) of the screen; seven full-width buttons with mostly empty space; the page was not visible | Compact two-column menu (four columns from 600 px), adaptive font size, odd last link spans the row so "Конфиденциальность" is not broken; menu height 333 of 812 px (41%); checked at 375 and 320 px in kk / ru / en | `24b9f69` | T-13, T-29; screenshots `evidence/screenshots/def-01-mobile-menu-before.png` / `-after.png` |
| DEF-02 | Author, re-test on the deployed site, 2026-12-06 | After re-uploading `css/style.css` the phone still showed the old menu | Cause confirmed: the browser used a cached copy (the incognito tab showed the new version). CSS and JS are now linked as `file?v=N`; the rule "raise `v` after every CSS/JS change and re-upload `index.html`" is in `AGENTS.md` | `ee83c41` | T-29 |
| DEF-04 | Rakhat Zaure, review of the Kazakh text on the deployed site, 2026-12-06 | Three Kazakh strings were unnatural or not exact: #31 subjects intro ("ҚБТУ-да оқып біткен курстарым"), #49 gym ("Жаттығу залында жаттығамын" — repetition), #60 olympiad ("мектептік" = school; it was actually an inter-school olympiad) | Replaced with her wording: "ҚБТУ оқу орнында оқып бітірген пәндер" (her "КБТУ" written with Kazakh Қ as everywhere on the site), "Жаттығу залында дене бітімімді жаттықтырамын", "Мектепаралық математика пәнінен олимпиаданың жеңімпазы". The olympiad fact was confirmed by the author and corrected in ru/en and in the requirements as well. Rejected: #68 Racer — her "озып" (overtaking) changes the meaning (the player dodges cars) and she wrote the game name in Cyrillic; the reviewer had not seen the game | see commit history | T-04, T-09, T-30 |
| DEF-03 | Visual review of the automated test screenshots, 2026-12-06 | In Russian the desktop navigation wrapped to two rows and the name in the header broke into two lines at 1024–1440 px; at 1024–1104 px the page also scrolled sideways | Navigation links slightly more compact and never wrap, wider header, compact menu below 1152 px; test T-24 now measures the header at six widths × three languages | `88e93ff` | T-24 |

## HTTPS, input validation, secrets, authentication, failure handling, backup

- **HTTPS:** the site is served at `https://murat-ahmullaev.ifree.page`; every link on the site is relative, `https://` or `mailto:`; no `http://` requests (T-19, T-25). Opening plain `http://murat-ahmullaev.ifree.page` redirects to `https://` (T-35).
- **Input validation:** the site has no forms and accepts no user input. The only "input" is the language code: `app.js` accepts only `kk`, `ru`, `en` (a stored value outside this list is ignored and the default is used), and dictionary text is inserted with `textContent`, never as HTML, so a changed dictionary or stored value cannot inject markup.
- **Secrets:** no passwords, tokens, FTP or hosting credentials in the repository or its history (T-25). Hosting is uploaded manually through the InfinityFree File Manager; credentials are never written into files. Finding F-01 (`02_content_privacy.md`) led to removing the link to the PP2 repository.
- **Authentication:** none — there is no private area, so there are no test logins (`has_auth: false`).
- **Failure handling:** storage blocked, JavaScript disabled, missing translation keys and reduced motion are handled (T-20, T-21, T-22).
- **Third parties:** no external scripts, fonts, CDNs or analytics; the only external requests are the visitor's own clicks on GitHub links.
- **Backup:** the full source is in the public GitHub repository (every change is a commit); the release is tagged `v1.0`. The deployed files can be restored by uploading `src/` from any commit.

## Not done before the release (remaining limitations)

- Running `test_suite.py` against the deployed HTTPS URL (from the author's computer; the AI workspace cannot reach the host).
- Browser compatibility in Firefox and on Android (Chrome, Edge and iOS Safari were tested: T-26, T-36, T-37).
