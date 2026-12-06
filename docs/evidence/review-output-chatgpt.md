# Code Review — TSIS #01 Personal Website

**Review result: Changes required before acceptance.**

I reviewed the supplied `review-input.txt`, including:
- `AGENTS.md`
- `docs/requirements.csv`
- `src/index.html`
- `src/css/style.css`
- `src/js/app.js`
- `src/js/i18n/en.js`
- `src/js/i18n/ru.js`
- `src/js/i18n/kk.js`

I assessed the implementation against the repository instructions, functional requirements, acceptance criteria and WCAG 2.1 AA expectations.

I identified **6 findings**. Some are implementation defects; others concern requirements compliance and verification.

---

## Findings

### R-01 — Privacy statement makes an overly broad claim

**File:** `src/index.html` — lines 290–292  
**Severity:** Medium

**Problem:**

The privacy statement says:

> This website has no forms, analytics or tracking cookies and does not collect any personal data.

However, the following paragraph acknowledges that the hosting provider may maintain standard server logs.

Server logs can contain IP addresses and other technical information that may qualify as personal data.

Consequently, saying that no personal data is collected is potentially misleading.

**Why it matters:**

- Visitors receive an inaccurate impression of how their data is handled.
- The privacy statement contradicts its own explanation of hosting-provider logs.
- This affects requirement NFR-04 and acceptance criterion AC-15.

**Suggested change:**

Clarify the distinction between data collected by the website itself and technical information potentially processed by the hosting provider.

For example, state that the website itself does not collect personal information through forms or tracking, while the hosting provider may process technical information through server logs.

---

### R-02 — English course names remain untranslated in Russian and Kazakh

**Files:**
- `src/js/i18n/ru.js` — lines 1056–1059
- `src/js/i18n/kk.js` — lines 1146–1149

**Severity:** Medium

**Problem:**

Several course names remain in English in both translations:

- Principles of Programming 1
- Principles of Programming 2
- Calculus 1
- Calculus 2

The Russian and Kazakh dictionaries therefore contain visible English course names.

**Why it matters:**

Acceptance criterion AC-04 explicitly requires the Kazakh version to contain no untranslated Russian or English text.

Additionally, AGENTS.md requires all three languages to be complete and consistent.

**Suggested change:**

Translate the course names into Russian and Kazakh, or explicitly retain official English course titles consistently if those are their formal names.

The important distinction is between intentionally retained official terminology and accidentally untranslated content.

---

### R-03 — Missing documentation prevents verification of privacy restrictions

**File:** `docs/02_content_privacy.md` — not included in review input  
**Severity:** High (verification blocker)

**Problem:**

AGENTS.md explicitly requires the website to comply with `docs/02_content_privacy.md`.

It also prohibits publishing information marked private or omitted in that document.

However, this document was not included in the supplied files.

The same problem applies to `docs/01_requirements.md`, which contains the authoritative list of permitted personal facts.

**Why it matters:**

Without these documents, it is impossible to establish whether:

- Every published personal fact is authorized.
- Any omitted information has accidentally appeared on the website.
- The activities and achievements are represented accurately.
- The project descriptions contain unsupported claims.

This is particularly important for a personal website containing educational and biographical information.

**Suggested change:**

Include both documents in the review package and perform a separate content-verification pass.

Do not assume that information is safe to publish simply because it appears in the current HTML or translation dictionaries.

---

### R-04 — No README or test-results documentation supplied

**Files:**
- `README.md` — not included
- `docs/tests.csv` — not included

**Severity:** Medium

**Problem:**

NFR-07 requires the README and AGENTS.md to explain how website content should be changed.

Additionally, AGENTS.md explicitly requires acceptance-test results to be recorded in `docs/tests.csv`.

Neither file was supplied.

**Why it matters:**

Without these files:

- Future maintainers may not know how to update translations or website content.
- There is no documented record of acceptance-test results.
- It is impossible to establish whether AC-01 through AC-16 have actually passed.

**Suggested change:**

Add:
1. A README explaining project structure, local execution and content modification.
2. `docs/tests.csv` containing the acceptance criteria, test results, dates and relevant observations.

Do not mark acceptance criteria as passed without actually testing them.

---

### R-05 — Translation fallback can conceal incomplete dictionaries

**File:** `src/js/app.js` — lines 790–801  
**Severity:** Low

**Problem:**

The `lookup()` function silently substitutes English text whenever a translation key is missing.

For example:

```javascript
var fallback = window.I18N && window.I18N[DEFAULT_LANG];

if (fallback && Object.prototype.hasOwnProperty.call(fallback, key)) {
    console.warn("[i18n] missing key '" + key + "', using English");
    return fallback[key];
}
```

This prevents missing translations from breaking the website, but it can also conceal incomplete translations.

**Why it matters:**

A visitor may select Kazakh or Russian and still encounter English text without any obvious indication that something is wrong.

This conflicts with the translation completeness requirements in AGENTS.md and FR-02.

The current dictionaries appear to contain matching keys, so this is primarily a maintainability concern rather than a confirmed current translation failure.

**Suggested change:**

Introduce a development-time translation validation mechanism that:

- Compares keys across all three dictionaries.
- Reports missing and additional keys.
- Fails validation when a translation is missing.

Keeping the English fallback for production is acceptable, provided missing translations are caught before release.

---

### R-06 — Accessibility and responsive requirements lack demonstrated test results

**Files:**
- `src/css/style.css`
- `src/index.html`
- `src/js/app.js`

**Severity:** Medium

**Problem:**

The implementation contains several good accessibility features:

- Semantic HTML landmarks.
- A single `<h1>`.
- A skip-to-content link.
- Visible `:focus-visible` outlines.
- Reduced-motion support.
- Accessible labels for the mobile menu.
- Appropriate `aria-expanded` state management.

However, the source code alone cannot demonstrate that all WCAG 2.1 AA and responsive acceptance criteria pass.

In particular, the supplied files contain no evidence of:

- Actual keyboard-only testing.
- Contrast verification using rendered elements.
- Horizontal overflow testing at 375 px.
- Screen-reader testing.
- Lighthouse Accessibility results.

**Why it matters:**

NFR-03 requires WCAG 2.1 AA compliance and a Lighthouse Accessibility score of at least 90.

NFR-01 additionally requires testing at 375, 768 and 1280+ pixels.

Simply declaring compliant colour ratios in a CSS comment is not equivalent to validating the rendered website.

**Suggested change:**

Perform the following tests:

1. Run Lighthouse Accessibility on the deployed website.
2. Navigate through the entire website using only Tab, Shift+Tab, Enter and Escape.
3. Verify that every interactive element has a visible focus indicator.
4. Check foreground/background contrast for actual rendered states, including hover and active states.
5. Test horizontal scrolling at 375, 768 and 1280+ pixels.
6. Verify that the mobile navigation works with keyboard and screen readers.

Record the results in `docs/tests.csv`.

---

## Positive observations

There are several things worth keeping.

| Area | Assessment |
|---|---|
| HTML structure | Good semantic structure |
| Language switching | Correct overall implementation |
| Language persistence | Correct use of localStorage |
| Browser language detection | Correctly handles Kazakh and Russian preferences |
| Translation architecture | Separate dictionaries for all three languages |
| Mobile navigation | Appropriate disclosure-menu implementation |
| Security | No obvious dangerous JavaScript patterns |
| External resources | No third-party scripts or external fonts |
| HTTPS | All supplied external website links use HTTPS |
| Reduced motion | Explicitly supported |
| Keyboard accessibility | Skip link and visible focus styles implemented |
| Content structure | All eight required sections are present |

One particularly good implementation detail is that language selection is wrapped in `try/catch` when accessing localStorage. This allows language switching to continue working even when browser storage is unavailable.

The mobile navigation also handles Escape and closes after selecting a navigation link.

---

## Final assessment

| Category | Result |
|---|---|
| Functional correctness | Good |
| Security | No obvious implementation vulnerabilities identified |
| Privacy | Requires clarification and verification |
| Accessibility | Good foundation, compliance unverified |
| Code quality | Generally good |
| Translation consistency | Minor issues identified |
| Documentation | Incomplete review package |
| Requirements compliance | Not yet fully demonstrated |

### Priority of fixes

I would address the findings in this order:

1. **R-03:** Verify that no private information is published.
2. **R-01:** Correct the privacy statement.
3. **R-02:** Resolve untranslated course names.
4. **R-06:** Perform accessibility and responsive testing.
5. **R-04:** Complete documentation and acceptance-test records.
6. **R-05:** Add automated translation validation.

### Overall verdict

The implementation is reasonably clean and demonstrates good understanding of static website development, internationalisation and basic accessibility.

I did not identify an obvious critical security vulnerability in the supplied source code.

However, I would **not approve the submission as fully compliant yet**. The privacy verification gap, incomplete translation consistency and absence of demonstrated accessibility testing should be addressed before considering the project finished.

**Important limitation:** This is a source-code review, not a live deployment audit. I have not independently tested the deployed website, browser compatibility, Lighthouse scores or actual screen-reader behaviour.