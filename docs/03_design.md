# Design

Traces to: `01_requirements.md` (FR, NFR, US, AC). All diagram sources are editable Mermaid files in `diagrams/`; the `.svg` files next to them are rendered previews of the same sources.

## Sitemap and wireframes

| Artefact | Source | Purpose |
| --- | --- | --- |
| Sitemap | [`diagrams/sitemap.mmd`](diagrams/sitemap.mmd) (preview: `sitemap.svg`) | One page, eight anchored sections, external links |
| Desktop wireframe (≥ 1280 px) | [`diagrams/wireframe-desktop.svg`](diagrams/wireframe-desktop.svg) | Low-fidelity layout of all sections, sticky header with navigation and KK / RU / EN buttons |
| Mobile wireframe (375 px) | [`diagrams/wireframe-mobile.svg`](diagrams/wireframe-mobile.svg) | Single-column page and the open menu (`data-testid="menu"`) with section links and language buttons |

Section order (top to bottom): `intro` → `education` → `subjects` → `activities` → `projects` → `plans` → `contact` → `privacy`, then the footer.

## UML diagrams

| Diagram | Source | Shows |
| --- | --- | --- |
| Sequence diagram | [`diagrams/sequence-language-switch.mmd`](diagrams/sequence-language-switch.mmd) | First visit (saved language → browser language → English fallback) and a click on KK: texts, `html lang`, title and storage are updated (FR-01, FR-02, FR-03, FR-12) |
| Class / component diagram | [`diagrams/class-components.mmd`](diagrams/class-components.mmd) | The static components in `src/` (page, stylesheet, `app.js`, three dictionaries, `localStorage`) and their dependencies |

## Architecture and page structure

A **static, client-side site**: HTML, CSS and plain JavaScript only, served by InfinityFree over HTTPS. There is no server-side code, database, build step or package dependency.

```
src/
  index.html          the only page: header, 8 sections, footer
  css/style.css       all styles (custom properties, mobile-first)
  js/i18n/kk.js       Kazakh dictionary   → window.I18N.kk
  js/i18n/ru.js       Russian dictionary  → window.I18N.ru
  js/i18n/en.js       English dictionary  → window.I18N.en
  js/app.js           language switching, mobile menu, scroll reveal
  favicon.png, apple-touch-icon.png   own simple icon (no third-party assets)
```

- `index.html` contains the structure and the English text as the default content, so the page is still readable if JavaScript fails or is disabled.
- Every translatable element has a `data-i18n="key"` attribute. The three dictionaries have identical keys; `app.js` writes the dictionary values into these elements.
- Semantic structure: `header` (logo, `nav`, language buttons, menu button) → `main` (one `h1` in `intro`, one `h2` per section) → `footer`. Every section is `<section id="…" data-section="…">`.
- Visual style (own design, not copied from a template): **dark theme with the 60/30/10 colour rule**, the system font stack, small orange section numbers (01–08) above the headings, and cards for subjects, hobbies and projects. Colours are CSS custom properties in `:root` of `style.css`:

  | Role (share) | Variable | Colour | Used for |
  | --- | --- | --- | --- |
  | 60% base | `--color-bg` | `#14213D` dark blue | page background |
  | 30% secondary | `--color-surface` | `#1F3354` | cards and blocks |
  | 30% secondary | `--color-text` | `#E5E5E5` | main text |
  | 30% secondary | `--color-muted` | `#A9B4C8` | secondary text |
  | 10% accent | `--color-accent` | `#FCA311` orange | buttons, links, active language, section numbers only |

  Measured contrast (WCAG 2.1, NFR-03): main text 12.7:1 on the background and 10.0:1 on cards; secondary text 7.6:1 / 6.1:1; accent 7.9:1 / 6.3:1; dark text on orange buttons 7.9:1 — all above the AA minimum of 4.5:1.
- Change during implementation: the planned light theme was replaced by this dark theme at the author's request in the implementation prompt (see `docs/evidence/initial-prompt.md`).

## Navigation

- Desktop (≥ 1152 px): a sticky header with links to the sections and the KK / RU / EN buttons, always visible, so any section is one click away (NFR-02).
- Tablet, small laptop and mobile (< 1152 px; the seven Russian labels and three language buttons need about 1105 px in one row — see DEF-03): the header shows the name and a menu button (`data-testid="menu"`, `aria-expanded`, `aria-controls`). The open menu lists the sections and the three language buttons; choosing a section closes the menu and scrolls to it (AC-13). `Esc` also closes it.
- A "Skip to content" link is the first focusable element (AC-16). Links are real anchors (`#education`, …), so navigation also works without JavaScript.
- The active language button has `aria-pressed="true"`.

## Language switching

1. On load, `app.js` picks the language: saved choice in `localStorage["lang"]` → first of `navigator.languages` that starts with `kk` or `ru` → `en` (AC-02, AC-05).
2. `setLanguage(code)` takes `window.I18N[code]`, replaces the text of every `[data-i18n]` element (and `[data-i18n-attr]` for `aria-label` / `alt` values), sets `<html lang="kk|ru|en">`, `document.title` and the meta description (FR-02, FR-12), updates `aria-pressed` on the buttons, and saves the choice.
3. The buttons carry `data-testid="lang-kk"`, `"lang-ru"`, `"lang-en"` and visible labels KK / RU / EN; they exist in the header (desktop) and the menu (mobile) on the single main page (FR-01).
4. No page reload and no network request is needed to switch — the dictionaries are already loaded, so switching is instant and also works on the hosted site behind InfinityFree's browser check.
5. A missing key falls back to the English text and is reported with `console.warn`, so an untranslated string is easy to find in testing (AC-04).

## Storage

- The only stored data is the language code in the visitor's `localStorage` (key `lang`). Reads and writes are wrapped in `try/catch`; if storage is unavailable (private mode, blocked), switching still works for the current visit.
- No cookies are set by the site, no forms, no server-side storage, no analytics (NFR-04). The privacy statement says this and mentions the host's technical cookie and logs.
- Source files are stored in this Git repository (GitHub) — this is also the backup of the site; the deployed copy is the content of `src/` in InfinityFree `htdocs/`.

## Design decisions and trade-offs

| ID | Decision | Alternatives considered | Why | Trade-off accepted |
| --- | --- | --- | --- | --- |
| D-01 | **One page** with eight anchored sections | Separate pages (`education.html`, …) | Language switching and the language buttons exist in one place; fewer files to translate and test; every section is one click away; fits the small amount of content | Long page on mobile; one URL for everything, so a search engine sees a single page; the course's "every main page" rule is met by the single main page |
| D-02 | **Client-side translation with three JS dictionaries** loaded by `<script>` tags; English baseline in the HTML | (a) three static copies `/kk/`, `/ru/`, `/en/` of the page; (b) JSON files loaded with `fetch()` | One HTML structure → layout cannot drift between languages; text separated from layout (NFR-07); no `fetch` → works with `file://`/local server and avoids problems with the host's browser check; instant switching | Kazakh/Russian text appears only after JS runs (English for visitors without JS); all three dictionaries are downloaded (a few KB extra); language is not in the URL, so a link cannot open a specific language |
| D-03 | **Plain CSS, no framework**; system fonts | Bootstrap / Tailwind via CDN; Google Fonts | No third-party requests or licenses to track, very small page (NFR-05, NFR-06), full control over a design that does not look like a template (individual-work rule) | More hand-written CSS; responsive behaviour and components must be built and tested manually |
| D-04 | **`mailto:` link + GitHub link** for contact | Contact form with PHP `mail()` or a third-party form service | No visitor data collected, no server code to secure, no spam handling; InfinityFree's free plan restricts PHP mail | The visitor needs a mail app; no confirmation message or validation inside the site |
| D-05 | **Language choice in `localStorage`** | `?lang=` URL parameter; cookie | Remembered across visits without a server; not sent with every request like a cookie | Not shareable by link; lost if the visitor clears site data |

## Reused components

No third-party code, libraries, frameworks, fonts, icons or images are used. Everything in `src/` is written for this project (with Claude as the coding assistant) and reviewed by me. Fonts come from the visitor's operating system (system font stack) and are not distributed with the site. If anything is reused later, it is added to `LICENSES.md` with source, owner and license before the commit.
