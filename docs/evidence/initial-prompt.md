# Initial implementation prompt (T4)

- Date: 2026-12-06, 15:07 (UTC+5)
- Tool / platform: Claude (claude.ai), model Claude Opus 5.5
- Context given to the agent: the repository with `AGENTS.md`, `docs/01_requirements.md`, `docs/02_content_privacy.md`, `docs/03_design.md`, the TSIS #01 assignment slides and the Submission Guide (attached earlier in the same conversation).

## Exact prompt

```text
Сгенерируй первую версию сайта в src/ строго по AGENTS.md, docs/01_requirements.md, docs/02_content_privacy.md и docs/03_design.md: одна страница index.html, css/style.css, js/app.js, словари js/i18n/kk.js, ru.js, en.js, favicon.svg. Все 8 секций с data-section, кнопки lang-kk/lang-ru/lang-en и menu, смена html lang, title и meta description, запоминание языка в localStorage. Используй только факты из Scope, ничего не добавляй.

Стиль — тёмная тема по правилу 60/30/10, цвета вынеси в CSS-переменные:
- 60% основной фон: тёмно-синий #14213D (не чёрный);
- 30% второй цвет: карточки и блоки #1F3354, основной текст #E5E5E5, второстепенный текст #A9B4C8;
- 10% акцент: оранжевый #FCA311 — только кнопки, ссылки, активный язык, номера секций.
Проверь контраст текста (WCAG AA). Системные шрифты. Нумерация секций 01–08 маленькими оранжевыми цифрами над заголовками. Лёгкие плавные анимации (появление секций, hover), без перебора, с учётом prefers-reduced-motion. Фото пока не добавляем.

Перед коммитом:
1. Убедись, что ссылки на pp2 нет ни на сайте, ни в документах.
2. Проверь сайт по чек-листу из Submission Guide: alt у всех картинок, нет горизонтальной прокрутки на 375 px, нет http:// ссылок, meta charset и viewport на месте.
Сохрани этот промпт и первый результат в docs/evidence/, закоммить и запушь. И да, я сделаю pp2 приватным
```

## First usable output

- Commit: `9f1e125` — "Generate first version of the website"
- Snapshot of the generated files: [`first-output/`](first-output/) (identical to `src/` at that commit)
- Screenshots: [`screenshots/`](screenshots/) — desktop 1280 px (en), mobile 375 px (kk, ru)
- Automated browser checks on the local build (Playwright + Chrome, script [`check_site.py`](check_site.py)): 37/37 passed — results in [`first-output-checks.json`](first-output-checks.json)

## What the agent changed or reported before the first commit (not part of the prompt)

- `favicon.svg` was requested, but a standalone SVG must contain the XML namespace `http://www.w3.org/2000/svg`, which a simple `http://` check would flag. The icon was drawn as SVG and exported to `favicon.png` / `apple-touch-icon.png` instead.
- Some first-draft hobby texts went beyond the stated facts ("regular strength training", "with friends", "favourite way to relax", "start working in my field"); they were rewritten to neutral wording before the commit.
- The mobile menu breakpoint is 1024 px instead of the 768 px in the design, because seven links and three language buttons do not fit in one row on a tablet; `03_design.md` was updated.
- The Kazakh text was written by the AI and still needs review by a fluent Kazakh speaker (RK-02, AC-04).
