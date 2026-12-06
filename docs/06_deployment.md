# Deployment and launch

## Hosting platforms (all must use HTTPS)

| Platform | Used for | URL | HTTPS |
| --- | --- | --- | --- |
| InfinityFree (free plan, free subdomain) | Public website (static files from `src/` in `htdocs/`) | https://murat-ahmullaev.ifree.page | Yes — free SSL certificate of the subdomain; Lighthouse "Uses HTTPS" audit passed |
| GitHub (public repository) | Source code, documentation, evidence, release tag | https://github.com/elmurio/tsis01-24B030989 | Yes |
| Claude (claude.ai) | Vibe-coding platform (planning, implementation, testing, fixes) | https://claude.ai | Yes |
| ChatGPT (chatgpt.com, free plan) | Independent agentic review (T7) | https://chatgpt.com | Yes |

Nothing was bought for this project: free hosting and free subdomain; Claude was used through an existing subscription (a family member's account that I already used for my studies), ChatGPT through its free plan.

## Public URL

https://murat-ahmullaev.ifree.page — one page, all eight sections, languages kk / ru / en.

## Release tag

`v1.0` on the final commit of the repository. The full 40-character SHA (`git rev-parse v1.0`) is entered in the MS Form; only that commit is graded. The site files in `src/` at `v1.0` are identical to the files uploaded to `htdocs/`.

## Launch date

- First deployment: **6 December 2026, ~15:30 (UTC+5)** — first version, uploaded through the InfinityFree File Manager.
- Updates after fixes: DEF-01 (mobile menu), DEF-02 (cache busting), DEF-03 (desktop header), DEF-04 (Kazakh review), review findings R-01 / R-02.
- Final deployment: **6 December 2026, ~19:20 (UTC+5)** — all files in `htdocs/` replaced with `src/` of commit `c1833db`; the site code was not changed after that.

## Screenshots

Taken by me on the deployed site (folder [`evidence/deployed/`](evidence/deployed/)):

| File | Shows |
| --- | --- |
| `desktop-en.jpg` | Desktop, English version, address bar with `https://murat-ahmullaev.ifree.page` |
| `mobile-menu.jpg` | Phone, open compact two-column menu with KK / RU / EN (after DEF-01) |
| `kk.jpg` | Kazakh version |
| `lighthouse.jpg`, `lighthouse.html` | Lighthouse report of the deployed site (mobile) |

Screenshots of the local build in all three languages at 375 and 1280 px: [`evidence/test-run-local/`](evidence/test-run-local/).

## Checks on hosted site

| Check | How | Result |
| --- | --- | --- |
| Site opens over HTTPS | Desktop Chrome, address bar | PASS (`desktop-en.jpg`) |
| All three languages, navigation, contact links | Manual by me on desktop and phone (T-26) | PASS |
| Mobile menu on a phone | Manual by me (T-27 → DEF-01, T-28 → DEF-02, T-29) | FAIL → fixed → PASS |
| Kazakh text on the live site | Rakhat Zaure, fluent Kazakh speaker (T-30) | 4 remarks → DEF-04 (3 accepted, 1 rejected) |
| HTTP → HTTPS | Opened `http://murat-ahmullaev.ifree.page` in a browser (T-35) | PASS — the browser was redirected to `https://` |
| Other browsers | Microsoft Edge (laptop) and Safari (iPhone), T-36, T-37 | Edge: everything works. Safari: works, but shows a Safe Browsing warning first (see limitations) |
| Final upload | Incognito tab after the last upload: KK course names ("Есептеу 1") and the new privacy sentence are shown | PASS |
| Lighthouse (mobile, Chrome DevTools, incognito, Lighthouse 13.5.0) | Run by me on the deployed URL | Performance 99, Accessibility 100, Best Practices 100, SEO 100 |
| Automated test suite on the deployed URL | `test_suite.py` | Not run on the live site — the AI workspace has no network access to the host; the same files were tested locally (26 / 26 PASS) |

## Hosting limitations

- **Browser check of InfinityFree:** the free plan puts a JavaScript/cookie check in front of the site (the Lighthouse report shows the final URL as `…/?i=2`). Real browsers pass it automatically; simple scripts, `curl` and some link checkers receive a check page instead of the site. This is why the automated suite could not be run against the live URL from the AI workspace.
- **Browser safety warning:** on 6 December 2026 Safari on my iPhone showed a "deceptive site" warning (Google Safe Browsing) before opening the site; Chrome and Edge on my laptop opened it without a warning. The warning comes from an automated scanner that often flags free InfinityFree subdomains; the site has no forms, collects no data and loads no third-party scripts. After skipping the warning the site works normally. Only Google can remove such a listing (review request through Google Search Console); this was not done before the release.
- **Caching:** after re-uploading a file, browsers kept the old copy (DEF-02). CSS and JS are now linked with `?v=N`; `index.html` itself can still be cached by a browser for a short time — opening the site in a private tab shows the current version.
- **Manual deployment:** files are uploaded by hand through the File Manager (no Git-based deployment on the free plan), so every update needs a full re-upload of `src/`.
- **Free subdomain:** no custom domain; the address depends on InfinityFree's `ifree.page` domain.
- **No server-side mail:** the free plan restricts PHP `mail()`, which is one reason the site uses a `mailto:` link instead of a contact form.
