---
id: 5
date: 2026-12-06
tool: Claude (claude.ai)
model: Claude Opus 5.5
stage: testing
---
## Prompt summary
Manual testing of the Kazakh text: I forwarded the corrected wording that Rakhat Zaure (fluent Kazakh speaker) sent after checking the live site, without saying which strings she meant. The assistant had to match each sentence to the site text, explain what changed and recommend whether to accept it.

## Exact prompt
```text
КБТУ оқу орнында оқып бітірген пәндер

Жаттығу залында дене бітімімді жаттықтырамын

Мектепаралық математика пәнінен олимпиаданың жеңімпазы

Расер де ойыншы көліктерден озып, тиын жинайды
```

## Complete response
Assistant's reply exactly as shown in the chat (Claude, in Russian).

Сопоставил все 4 фразы со строками сайта (номера как в PDF). Две правки советую принять, одну — нет, а по одной нужен твой ответ.

**1. Описание раздела «Пройденные предметы»: принять, но с одной поправкой**
- Было: «ҚБТУ-да оқып біткен курстарым.» — «Курсы, которые я уже прошёл в КБТУ»
- У неё: «КБТУ оқу орнында оқып бітірген пәндер» — «Предметы, оконченные в учебном заведении КБТУ»
- Почему: «бітірген пәндер» (оконченные предметы) звучит естественнее, чем «біткен курстарым».
- Одна поправка: она написала **КБТУ** через русскую «К». По-казахски университет называется Қазақстан-Британ, поэтому аббревиатура **ҚБТУ**, и везде на сайте она так. Предлагаю: **«ҚБТУ оқу орнында оқып бітірген пәндер»**.

**2. Тренажёрный зал: принять**
- Было: «Жаттығу залында жаттығамын.» — дословно «тренируюсь в тренировочном зале», тавтология.
- У неё: «Жаттығу залында дене бітімімді жаттықтырамын» — «Тренирую своё тело в тренажёрном зале».
- Почему: убирает повтор однокоренных слов, звучит естественно, смысл тот же.

**3. Олимпиада: ⚠️ нужен твой ответ, это меняет факт**
- Было: «Мектептік математика олимпиадасының жеңімпазы дипломы» — «Диплом победителя **школьной** олимпиады по математике»
- У неё: «Мектепаралық математика пәнінен олимпиаданың жеңімпазы» — «Победитель **межшкольной** олимпиады по математике»
- «Мектепаралық» значит «межшкольная», то есть между несколькими школами. Ты писал «олимпиада по математике в школе». **Какая она была: внутри твоей школы или между школами?** Если межшкольная, исправлю на всех трёх языках, это даже сильнее звучит. Если внутришкольная, оставим нашу формулировку.

**4. Racer: ❌ не советую принимать**
- Было: «Racer-де ойыншы көліктерден жалтарып, тиын жинайды» — «уворачивается от машин»
- У неё: «Расер де ойыншы көліктерден **озып**, тиын жинайды» — «**обгоняет** машины»
- Почему нет:
  - «озып» значит «обгоняя», а ты описывал игру так: нужно **уворачиваться** от машин. Подруга не видела игру, поэтому смысл получился другой.
  - Название игры написано кириллицей («Расер»), а это имя собственное, оно должно остаться **Racer**.
  - «Расер де» раздельно — ошибка: окончание к латинскому названию пишется через дефис: Racer-де.
- Если в игре всё-таки нужно обгонять, скажи, и я поправлю описание на всех языках.

**Что ответить:**
1. Олимпиада внутришкольная или межшкольная?
2. Согласен с решениями по пунктам 1, 2 и 4?
3. Как записать подругу в отчёте: имя, инициалы или просто «знакомая, носитель казахского языка»?

Остальные 80 строк она, судя по всему, оставила без замечаний. Так и запишу: «проверено, остальное без правок».

## Output used
Recommendations for the four corrections → applied in commit f87d4cd (kk dictionary, olympiad corrected to "inter-school" in kk/ru/en and in the requirements); test T-30 and defect DEF-04 in `docs/tests.csv` and `docs/04_testing.md`; automated re-run 24/24 PASS.

## Problems found
The reviewer's text came without context, so the assistant had to guess which strings she meant — it matched all four correctly by content. Her olympiad wording changed a fact ("school" → "inter-school"), so it could not be accepted without my confirmation. Her Racer wording ("озып" = overtaking) changed the meaning of the game because she had not seen it.

## Changes made
My decision: accept corrections 1 and 2 as she wrote them, with ҚБТУ spelled with the Kazakh "Қ"; accept correction 3 — the olympiad really was inter-school, so the fact was corrected in all three languages; reject correction 4 and keep the original Racer description. I asked to name the reviewer as Rakhat Zaure (she agreed).

## Verification sources
The site's Kazakh dictionary (`src/js/i18n/kk.js`), the numbered review sheet (`docs/evidence/kk-review-sheet.pdf`), my own knowledge of the facts (olympiad, Racer game), automated tests T-04 and T-09.
