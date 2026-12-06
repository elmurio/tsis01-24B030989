---
id: 1
date: 2026-12-06
tool: Claude (claude.ai)
model: Claude Opus 5.5
stage: planning
---
## Prompt summary
Planning step: work plan until submission; T1 requirements (01_requirements.md, requirements.csv); T2 content and privacy (02_content_privacy.md); basic README.md and AGENTS.md; first commit. Attached: assignment slides (Lesson 14 PDF), Submission Guide PDF, repository template ZIP.

## Exact prompt
Attachments: Lesson_14_-_Software_Engineering_-_TSIS_01.pdf, TSIS Submission Guide (PDF), tsis01-template_1.zip

```text
Привет, делаю TSIS #01 по Software Engineering (KBTU): личный сайт на 3 языках (kk/ru/en) через vibe-coding. Прикрепил задание, Submission Guide и шаблон репозитория. Дедлайн сегодня 23:59, поэтому делаем строго по гайду.

Данные:
- Репозиторий: https://github.com/elmurio/tsis01-24B030989 (пустой, public)
- Хостинг: https://murat-ahmullaev.ifree.page (InfinityFree)
- Платформа: Claude
- Обо мне: Ахмуллаев Мурат, 3 курс KBTU, программа 6B06102 «Вычислительная техника и программное обеспечение» (Computer Systems and Software)
- Школа: Школа-лицей №131 им. Бауыржана Момышулы, Алматы
- Пройденные предметы: ООП, социология, Calculus 1, Calculus 2, Principles of Programming 1 и 2, базы данных
- Хобби: спорт, танцы (участвовал в локальных соревнованиях, были победы), гитара, аниме, бильярд
- Достижения: диплом победителя олимпиады по математике в школе
- Проекты: этот сайт; игры на Python в PP2 (Snake, Racer — уворачиваться от машин и собирать монеты); учебный personal web hosting сервер на Fedora (не завершён)
- Планы: успешно окончить университет, устроиться на работу, переехать жить и работать в германию для построение хорошей карьеры
- Контакт: m_ahmullaev@kbtu.kz. Без фото, без телефона и адреса. Логина на сайте не будет.

Задача на этот шаг (planning):
1. Кратко распиши план работы по шагам до сдачи.
2. Сделай T1: docs/01_requirements.md и docs/requirements.csv (≥8 FR, ≥6 NFR, ≥6 US с AC в формате Given/When/Then, 2 итерации).
3. Сделай T2: docs/02_content_privacy.md.
4. Заполни README.md и AGENTS.md базово и сделай первый коммит в репозиторий.
Документы пиши на английском. Ничего не выдумывай о мне — если чего-то не хватает, спроси.
```

## Complete response
Assistant's reply exactly as shown in the chat (Claude, in Russian). File edits, browser checks and commits made with tools are not shown as text; they are visible in the listed commits.

Planning готов: T1 и T2 написаны, README и AGENTS заполнены, первый коммит сделан. Сам запушить в GitHub я не смог: твой GitHub-аккаунт не подключён к Claude. Поэтому весь репозиторий вместе с коммитом лежит в архиве **tsis01-24B030989.zip**.

**Как запушить**

```bash
unzip tsis01-24B030989.zip && cd tsis01-24B030989
git remote add origin https://github.com/elmurio/tsis01-24B030989.git
git push -u origin main
```

Автором коммита стоит `Murat Ahmullaev <m_ahmullaev@kbtu.kz>`. Если email в GitHub у тебя другой, коммит всё равно загрузится. В коммите есть строка `Co-Authored-By: Claude`: это честно и хорошо смотрится для AI-workflow.

**План до 23:59**
1. ✅ **Planning (сейчас):** T1, T2, README, AGENTS.
2. **~14:30 Design (T3):** sitemap, wireframes для десктопа и мобильного, Mermaid-диаграммы (use-case или sequence и component), `03_design.md` с двумя решениями и их trade-offs.
3. **~15:30 Implementation (T4 + T5):** генерация сайта в `src/` по гайду (`data-testid`, `data-section`, `html lang`). Начальный промпт и первый вывод сохраняем в `docs/evidence/`. Потом ты проверяешь тексты на kk, ru и en.
4. **~17:30 Деплой:** загрузка `src/` на InfinityFree и проверка по HTTPS.
5. **~18:30 Testing (T6):** не меньше 12 тестов в `tests.csv`, Lighthouse, ручной тест с одним другим человеком.
6. **~19:30 Agentic review (T7):** `05_ai_review.md` (3 принятых, 1 исправленный, 1 отклонённый совет), обмены `ai/exchange-02…06`.
7. **~20:30 Launch (T8):** `06_deployment.md`, рефлексия на 400–600 слов, `08_checkpoints.md`.
8. **~21:30 Сдача:** `01_Report.pdf`, `03_AI_Evidence.pdf`, `05_presentation.pptx`, тег `v1.0`, форма в MS Forms. Запас по времени около часа.

**Что сделано**
- **T1:** 13 FR, 9 NFR, 8 user stories, 16 критериев приёмки (Given/When/Then), 2 итерации, приоритизированный backlog, риски и исключения. Все факты взяты только из твоего сообщения.
- **T2:** все личные данные разделены на public, private и omitted. Student ID есть только в репозитории, на сайте его нет. Контакт — только ссылка на почту, без формы. Отдельно расписаны риски по пяти пунктам из задания.
- **Работающие решения, которые я принял сам (поменяю, если хочешь):** нет формы обратной связи, потому что InfinityFree ограничивает PHP `mail()`. Нет логотипов KBTU и школы. Выбранный язык запоминается в `localStorage`.
- Таблица «что изменилось после проверок у преподавателя» в `01_requirements.md` пока пустая. По правилам integrity туда можно писать только реальные проверки. Если их не было, так и напиши.
- В `ai/exchange-01.md` уже есть твой точный промпт. Нужно вставить мой полный ответ из чата и дописать разделы «Problems found» и «Changes made».

**Вопросы, без ответа на которые я не заполняю:**
1. **Группа** для `submission.json`: `Tue, 13 - 16`, `Tue, 16 - 19` или `Thu, 14 - 17`?
2. Есть ли **публичный репозиторий** с играми Snake и Racer? Если есть, дай ссылку. Если нет, проекты будут без ссылок.
3. Показывать ли на сайте **ссылку на GitHub (elmurio)**? Сейчас она помечена как «не показывать».
4. По желанию: **какой спорт и какой стиль танцев**? Если не хочешь уточнять, оставлю общие формулировки.
5. **Казахский:** сможешь сам вычитать тексты или есть кто-то, кто проверит? В задании сказано, что за неточный перевод снимают баллы.

Ответь на вопросы, и переходим к T3 (дизайн и UML).

## Output used
docs/01_requirements.md, docs/requirements.csv, docs/02_content_privacy.md, README.md, AGENTS.md, submission.json (partially filled), .gitignore.

## Problems found
The assistant could not push to GitHub because my account was not linked yet, so the first commit was delivered as a ZIP (later I linked GitHub and it pushed itself). The output depended on facts it did not have (group, PP2 link, sport and dance style, who can review Kazakh) — it asked instead of inventing them.

## Changes made
I answered the questions: group Tue, 13 - 16; sport = gym, dance = bachata; showing the GitHub link was left to the assistant. While checking the PP2 link I found a password in that repository, so the link was removed (F-01). I told it that I do not speak Kazakh, so the Kazakh text is reviewed by fluent speakers.

## Verification sources
Assignment slides (Lesson 14, TSIS #01), TSIS #01 Submission Guide, repository template.
