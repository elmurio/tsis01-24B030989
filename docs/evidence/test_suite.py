"""Automated browser tests for the TSIS #01 website (T6).

Usage:
    pip install playwright            # needs Google Chrome installed
    python docs/evidence/test_suite.py http://localhost:8000/ docs/evidence/test-run
    python docs/evidence/test_suite.py https://murat-ahmullaev.ifree.page/ docs/evidence/test-run-live

Writes <out>/results.json and screenshots. Test IDs match docs/tests.csv.
"""
import json
import os
import re
import sys

from playwright.sync_api import sync_playwright

URL = sys.argv[1]
OUT = sys.argv[2]
os.makedirs(OUT, exist_ok=True)
SECTIONS = ["intro", "education", "subjects", "activities", "projects", "plans", "contact", "privacy"]
results = []


def record(test_id, name, passed, actual):
    results.append({"test_id": test_id, "name": name, "result": "PASS" if passed else "FAIL", "actual": actual})
    print(f"{test_id} {'PASS' if passed else 'FAIL'} {name} — {actual}")


def open_page(browser, width=1280, height=800, lang=None, **ctx_args):
    ctx = browser.new_context(viewport={"width": width, "height": height}, **ctx_args)
    page = ctx.new_page()
    page.goto(URL)
    page.wait_for_load_state("networkidle")
    if lang:
        page.evaluate(f"localStorage.setItem('lang', '{lang}')")
        page.reload()
        page.wait_for_load_state("networkidle")
    return ctx, page


def click_lang(page, code):
    button = page.locator(f'[data-testid="lang-{code}"]')
    if not button.is_visible():
        page.locator('[data-testid="menu"]').click()
        page.wait_for_timeout(350)
    button.click()
    page.wait_for_timeout(100)


def section_text(page, name):
    return page.locator(f'[data-section="{name}"]').inner_text()


with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", args=["--no-sandbox"])

    # T-01 / AC-01: RU switch
    ctx, page = open_page(browser, locale="en-US")
    click_lang(page, "ru")
    lang = page.evaluate("document.documentElement.lang")
    h = page.locator("#education-title").inner_text()
    record("T-01", "RU switch", lang == "ru" and h == "Образование", f"html lang={lang}; education heading='{h}'; title='{page.title()}'")

    # T-02 / AC-02: persistence
    page.reload()
    page.wait_for_load_state("networkidle")
    lang = page.evaluate("document.documentElement.lang")
    record("T-02", "RU kept after reload", lang == "ru", f"html lang after reload={lang}")
    ctx.close()

    # T-03 / AC-03: KK switch from a section, title in Kazakh
    ctx, page = open_page(browser, locale="en-US")
    page.goto(URL + "#projects")
    click_lang(page, "kk")
    lang = page.evaluate("document.documentElement.lang")
    nav = page.locator('.site-nav a[href="#projects"]').inner_text()
    record("T-03", "KK switch from Projects", lang == "kk" and nav == "Жобалар" and "ҚБТУ" in page.title(),
           f"html lang={lang}; nav='{nav}'; title='{page.title()}'")

    # T-04 / AC-04: Kazakh letters and no untranslated keys
    main_text = page.locator("body").inner_text()
    letters = sorted(set(re.findall("[әғқңөұүһі]", main_text)))
    keys = page.evaluate("[Object.keys(I18N.en).length, Object.keys(I18N.ru).length, Object.keys(I18N.kk).length, Object.keys(I18N.en).filter(k => !(k in I18N.kk) || !(k in I18N.ru)).length]")
    ascii_words = page.evaluate("""[...document.querySelectorAll('[data-i18n]')].map(e => e.textContent)
        .filter(t => /^[A-Za-z0-9 ,.'-]+$/.test(t) && !/^(GitHub)$/.test(t))""")
    record("T-04", "KK completeness", len(letters) >= 6 and keys[0] == keys[1] == keys[2] and keys[3] == 0 and not ascii_words,
           f"Kazakh letters found={''.join(letters)}; keys en/ru/kk={keys[:3]}; missing={keys[3]}; English-only strings={ascii_words}")
    ctx.close()

    # T-05 / AC-05: first visit, browser prefers German -> English
    ctx, page = open_page(browser, locale="de-DE")
    lang = page.evaluate("document.documentElement.lang")
    record("T-05", "First visit de-DE -> EN", lang == "en", f"html lang={lang}")
    ctx.close()

    # T-06 / AC-06: intro visible above the fold at 1280x800
    ctx, page = open_page(browser, 1280, 800, lang="en")
    box = page.locator(".lead").bounding_box()
    record("T-06", "Intro above the fold", box["y"] + box["height"] <= 800,
           f"lead paragraph bottom at {round(box['y'] + box['height'])} px of 800")
    page.screenshot(path=f"{OUT}/t06-1280-above-fold.png")
    ctx.close()

    # T-07..T-11 / AC-07..AC-11: content in all three languages
    expectations = {
        "en": {"education": ["KBTU", "6B06102", "No. 131", "Bauyrzhan Momyshuly", "Almaty"],
               "activities": ["Gym", "Bachata", "Guitar", "Anime", "Billiards", "inter-school", "olympiad", "local"],
               "projects": ["This website", "Snake", "Racer", "Fedora", "Not finished"],
               "plans": ["Graduate", "Start working", "Germany"],
               "privacy": ["no forms", "localStorage", "InfinityFree"]},
        "ru": {"education": ["КБТУ", "6B06102", "№131", "Бауыржана Момышулы", "Алматы"],
               "activities": ["Тренажёрный", "Бачата", "Гитара", "Аниме", "Бильярд", "межшкольной", "олимпиады", "локальных"],
               "projects": ["Этот сайт", "Snake", "Racer", "Fedora", "не завершён"],
               "plans": ["окончить", "работу", "Германию"],
               "privacy": ["нет форм", "localStorage", "InfinityFree"]},
        "kk": {"education": ["ҚБТУ", "6B06102", "№131", "Бауыржан Момышұлы", "Алматы"],
               "activities": ["Жаттығу", "Бачата", "Гитара", "Аниме", "Бильярд", "олимпиада", "Мектепаралық", "Жергілікті"],
               "projects": ["Осы сайт", "Snake", "Racer", "Fedora", "аяқталған жоқ"],
               "plans": ["бітіру", "Жұмысқа", "Германияға"],
               "privacy": ["формалар", "localStorage", "InfinityFree"]},
    }
    content = {}
    for code in ["en", "ru", "kk"]:
        ctx, page = open_page(browser, lang=code)
        content[code] = {s: section_text(page, s) for s in SECTIONS}
        content[code]["subject_cards"] = page.locator('[data-section="subjects"] li').count()
        content[code]["grades"] = bool(re.search(r"\b(GPA|grade|оценк|баға)\b", content[code]["subjects"], re.I))
        content[code]["links"] = page.evaluate("[...document.querySelectorAll('a[href]')].map(a => a.getAttribute('href'))")
        ctx.close()

    def check(section, code):
        missing = [w for w in expectations[code][section] if w.lower() not in content[code][section].lower()]
        return missing

    for tid, section in [("T-07", "education"), ("T-09", "activities"), ("T-11", "plans"), ("T-15", "privacy")]:
        missing = {c: check(section, c) for c in ["en", "ru", "kk"]}
        record(tid, f"{section} content kk/ru/en", not any(missing.values()), f"missing words per language: {missing}")

    cards = {c: content[c]["subject_cards"] for c in content}
    grades = {c: content[c]["grades"] for c in content}
    record("T-08", "7 subjects, no grades", all(v == 7 for v in cards.values()) and not any(grades.values()),
           f"subject cards={cards}; grade words found={grades}")

    links = content["en"]["links"]
    external = [l for l in links if not l.startswith("#")]
    missing = {c: check("projects", c) for c in ["en", "ru", "kk"]}
    record("T-10", "Projects content and safe links",
           not any(missing.values()) and all(l.startswith("https://") or l.startswith("mailto:") for l in external)
           and not any("pp2" in l for l in links),
           f"missing words={missing}; external links={external}")

    # T-12 / AC-12: 375 px, no horizontal scroll, base font size
    ctx, page = open_page(browser, 375, 812, lang="ru")
    sw = page.evaluate("[document.documentElement.scrollWidth, document.documentElement.clientWidth]")
    fs = page.evaluate("getComputedStyle(document.body).fontSize")
    record("T-12", "375 px no horizontal scroll", sw[0] <= sw[1] and fs == "16px", f"scrollWidth/clientWidth={sw}; body font-size={fs}")

    # T-13 / AC-13: mobile menu
    menu = page.locator('[data-testid="menu"]')
    menu.click()
    page.wait_for_timeout(400)
    langs_visible = all(page.locator(f'[data-testid="lang-{c}"]').is_visible() for c in ["kk", "ru", "en"])
    menu_bottom = round(page.evaluate("document.getElementById('site-nav').getBoundingClientRect().bottom"))
    page.screenshot(path=f"{OUT}/t13-375-menu-open.png")
    page.locator('.site-nav a[href="#plans"]').click()
    page.wait_for_timeout(1800)  # smooth scrolling over ~4500 px takes more than 1 s
    closed = menu.get_attribute("aria-expanded") == "false"
    header = page.evaluate("document.querySelector('.site-header').getBoundingClientRect().bottom")
    top = round(page.evaluate("document.getElementById('plans-title').getBoundingClientRect().top"))
    record("T-13", "Mobile menu", langs_visible and closed and header <= top <= 300 and menu_bottom < 812 * 0.5,
           f"language buttons visible in menu={langs_visible}; menu bottom={menu_bottom}/812 px; closed after click={closed}; "
           f"'Plans' heading at {top}px, below the header ({round(header)}px)")
    ctx.close()

    # T-14 / AC-14: contact links
    mail = [l for l in links if l.startswith("mailto:")]
    gh = [l for l in links if l.rstrip("/") == "https://github.com/elmurio"]
    record("T-14", "Contact links", mail == ["mailto:m_ahmullaev@kbtu.kz"] and len(gh) == 1, f"mailto={mail}; github={gh}")

    # T-16 / AC-16: keyboard
    ctx, page = open_page(browser, lang="en")
    order = []
    for _ in range(14):
        page.keyboard.press("Tab")
        order.append(page.evaluate("(document.activeElement.getAttribute('data-testid') || document.activeElement.textContent || '').trim().slice(0, 20)"))
    outline = page.evaluate("getComputedStyle(document.activeElement).outlineStyle + ' ' + getComputedStyle(document.activeElement).outlineWidth")
    record("T-16", "Keyboard order and focus", order[0] == "Skip to content" and "lang-kk" in order and outline.startswith("solid"),
           f"first 14 Tab stops={order}; focus outline={outline}")
    ctx.close()

    # T-17: browser language detection ru / kk
    got = {}
    for loc in ["ru-RU", "kk-KZ"]:
        ctx, page = open_page(browser, locale=loc)
        got[loc] = page.evaluate("document.documentElement.lang")
        ctx.close()
    record("T-17", "First visit ru-RU / kk-KZ", got == {"ru-RU": "ru", "kk-KZ": "kk"}, f"{got}")

    # T-18: required markers and meta on every main page (one page)
    ctx, page = open_page(browser, lang="kk")
    markers = page.evaluate("""({
        charset: document.characterSet,
        viewport: !!document.querySelector('meta[name=viewport]'),
        title: document.title,
        desc: document.querySelector('meta[name=description]').content.slice(0, 40),
        sections: [...document.querySelectorAll('[data-section]')].map(s => s.dataset.section),
        testids: [...document.querySelectorAll('[data-testid]')].map(b => b.dataset.testid),
        h1: document.querySelectorAll('h1').length,
        landmarks: ['header', 'nav', 'main', 'footer'].every(t => document.querySelector(t)),
        imgsWithoutAlt: [...document.images].filter(i => !i.hasAttribute('alt')).length
    })""")
    record("T-18", "Required markers and metadata",
           markers["charset"] == "UTF-8" and markers["viewport"] and markers["sections"] == SECTIONS
           and sorted(markers["testids"]) == ["lang-en", "lang-kk", "lang-ru", "menu"] and markers["h1"] == 1
           and markers["landmarks"] and markers["imgsWithoutAlt"] == 0, json.dumps(markers, ensure_ascii=False))
    ctx.close()

    # T-19: no failed requests, no console errors, no http:// requests, page weight
    ctx = browser.new_context(viewport={"width": 1280, "height": 800})
    page = ctx.new_page()
    failed, errors, insecure, sizes = [], [], [], []
    page.on("requestfailed", lambda r: failed.append(r.url))
    page.on("response", lambda r: failed.append(f"{r.status} {r.url}") if r.status >= 400 else None)
    page.on("request", lambda r: insecure.append(r.url) if r.url.startswith("http://") and "localhost" not in r.url else None)
    page.on("console", lambda m: errors.append(m.text) if m.type in ("error", "warning") else None)
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(URL)
    page.wait_for_load_state("networkidle")
    for icon in ["favicon.png", "apple-touch-icon.png"]:
        r = page.request.get(URL.rstrip("/") + "/" + icon)
        if r.status >= 400:
            failed.append(f"{r.status} {icon}")
    weight = page.evaluate("performance.getEntriesByType('resource').reduce((s, e) => s + (e.encodedBodySize || e.transferSize || 0), 0) + (performance.getEntriesByType('navigation')[0].encodedBodySize || 0)")
    record("T-19", "No broken or insecure assets, no errors",
           not failed and not errors and not insecure and weight < 500_000,
           f"failed={failed}; console errors={errors}; insecure requests={insecure}; page weight={round(weight / 1024, 1)} KB")
    ctx.close()

    # T-20: graceful failure — localStorage blocked
    ctx = browser.new_context()
    ctx.add_init_script("Object.defineProperty(window, 'localStorage', { get() { throw new Error('blocked'); } });")
    page = ctx.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(URL)
    page.wait_for_load_state("networkidle")
    click_lang(page, "ru")
    lang = page.evaluate("document.documentElement.lang")
    record("T-20", "Storage blocked: switching still works", lang == "ru" and not errors, f"html lang={lang}; page errors={errors}")
    ctx.close()

    # T-21: graceful failure — JavaScript disabled
    ctx = browser.new_context(java_script_enabled=False, viewport={"width": 375, "height": 812})
    page = ctx.new_page()
    page.goto(URL)
    page.wait_for_load_state("load")
    visible_links = page.locator(".site-nav a").first.is_visible()
    h1 = page.locator("h1").inner_text()
    record("T-21", "JavaScript disabled: content and navigation readable", h1 == "Murat Ahmullaev" and visible_links,
           f"h1='{h1}'; navigation links visible={visible_links}")
    page.screenshot(path=f"{OUT}/t21-no-js-375.png")
    ctx.close()

    # T-22: reduced motion — sections are visible without animation
    ctx = browser.new_context(reduced_motion="reduce")
    page = ctx.new_page()
    page.goto(URL)
    page.wait_for_load_state("networkidle")
    opacity = page.evaluate("getComputedStyle(document.querySelector('[data-section=privacy]')).opacity")
    record("T-22", "Reduced motion: no hidden sections", opacity == "1", f"privacy section opacity before scrolling={opacity}")
    ctx.close()

    # T-23: contrast of the colour pairs used (WCAG 2.1 formula)
    def lum(hexcolor):
        c = [int(hexcolor[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
        return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]

    def ratio(a, b):
        la, lb = lum(a), lum(b)
        return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)

    pairs = {"text/bg": ("#E5E5E5", "#14213D"), "text/card": ("#E5E5E5", "#1F3354"),
             "muted/bg": ("#A9B4C8", "#14213D"), "muted/card": ("#A9B4C8", "#1F3354"),
             "accent/bg": ("#FCA311", "#14213D"), "accent/card": ("#FCA311", "#1F3354"),
             "bg/accent button": ("#14213D", "#FCA311")}
    ratios = {k: round(ratio(*v), 2) for k, v in pairs.items()}
    record("T-23", "Colour contrast >= 4.5:1", min(ratios.values()) >= 4.5, json.dumps(ratios))

    # T-24: screenshots of all languages at 375 / 1280
    for w, h in [(375, 812), (1280, 800)]:
        for code in ["kk", "ru", "en"]:
            ctx, page = open_page(browser, w, h, lang=code)
            page.evaluate("document.querySelectorAll('.reveal').forEach(e => e.classList.add('is-visible'))")
            page.wait_for_timeout(700)
            page.screenshot(path=f"{OUT}/{w}-{code}.png", full_page=True)
            ctx.close()
    # header fits in one row on desktop, compact menu below 1152 px (DEF-03)
    header_issues = []
    for w in [1024, 1151, 1152, 1280, 1440, 1920]:
        for code in ["kk", "ru", "en"]:
            ctx, page = open_page(browser, w, 800, lang=code)
            r = page.evaluate("""({menu: getComputedStyle(document.querySelector('[data-testid=menu]')).display,
                rows: new Set([...document.querySelectorAll('.site-nav a')].map(a => Math.round(a.getBoundingClientRect().top))).size,
                h: Math.round(document.querySelector('.site-header').getBoundingClientRect().height),
                sw: document.documentElement.scrollWidth})""")
            expected_menu = w < 1152
            if (r["menu"] != "none") != expected_menu or (not expected_menu and (r["rows"] != 1 or r["h"] > 66)) or r["sw"] > w:
                header_issues.append(f"{w}px {code}: {r}")
            ctx.close()
    record("T-24", "Screenshots reviewed; header fits at 1024-1920 px in kk/ru/en", not header_issues,
           f"screenshots saved in {OUT}; header problems={header_issues}")

    # T-32: rendered contrast of every visible text element, normal / hover / focus / active states (review R-06)
    CONTRAST_JS = """(sel) => {
      const parse = c => { const m = c.match(/[\\d.]+/g).map(Number); return {r:m[0], g:m[1], b:m[2], a: m.length > 3 ? m[3] : 1}; };
      const lin = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
      const L = c => 0.2126 * lin(c.r) + 0.7152 * lin(c.g) + 0.0722 * lin(c.b);
      const blend = (top, bottom) => ({r: top.r * top.a + bottom.r * (1 - top.a), g: top.g * top.a + bottom.g * (1 - top.a), b: top.b * top.a + bottom.b * (1 - top.a), a: 1});
      const bgOf = el => { const layers = []; for (let e = el; e; e = e.parentElement) { const c = parse(getComputedStyle(e).backgroundColor); if (c.a > 0) { layers.push(c); if (c.a === 1) break; } }
        let base = parse(getComputedStyle(document.body).backgroundColor); for (let i = layers.length - 1; i >= 0; i--) base = blend(layers[i], base); return base; };
      const ratio = el => { const bg = bgOf(el); const fg = blend(parse(getComputedStyle(el).color), bg); const a = L(fg), b = L(bg); return (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05); };
      const els = sel ? [document.querySelector(sel)] : [...document.querySelectorAll('body *')].filter(e => [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()) && e.getClientRects().length && getComputedStyle(e).visibility !== 'hidden');
      return els.map(e => ({t: e.textContent.trim().slice(0, 25), r: Math.round(ratio(e) * 100) / 100}));
    }"""
    worst = []
    for code in ["kk", "ru", "en"]:
        ctx, page = open_page(browser, 1280, 800, lang=code)
        page.evaluate("document.querySelectorAll('.reveal').forEach(e => e.classList.add('is-visible'))")
        page.wait_for_timeout(700)
        normal = page.evaluate(CONTRAST_JS, None)
        worst += [("normal", code, x["t"], x["r"]) for x in normal if x["r"] < 4.5]
        if code == "en":
            states = []
            for sel in ['.site-nav a[href="#projects"]', ".button-ghost", ".button", '[data-testid="lang-ru"]', ".link"]:
                page.hover(sel)
                page.wait_for_timeout(300)
                states.append(("hover " + sel, page.evaluate(CONTRAST_JS, sel)[0]["r"]))
                page.focus(sel)
                states.append(("focus " + sel, page.evaluate(CONTRAST_JS, sel)[0]["r"]))
            states.append(("active language button", page.evaluate(CONTRAST_JS, '[data-testid="lang-en"]')[0]["r"]))
            worst += [(s, code, "", r) for s, r in states if r < 4.5]
            min_state = min(r for _, r in states)
            min_normal = min(x["r"] for x in normal)
            checked = len(normal)
        ctx.close()
    record("T-32", "Rendered contrast incl. hover/focus/active", not worst,
           f"{checked} text elements per language checked; lowest normal ratio (en)={min_normal}; lowest hover/focus/active ratio={min_state}; below 4.5={worst}")

    # T-33: keyboard — Shift+Tab goes back, Escape closes the mobile menu and returns focus (review R-06)
    ctx, page = open_page(browser, 375, 812, lang="en")
    page.keyboard.press("Tab")
    page.keyboard.press("Tab")
    page.keyboard.press("Tab")
    on_menu = page.evaluate("document.activeElement.getAttribute('data-testid')")
    page.keyboard.press("Enter")
    page.wait_for_timeout(350)
    opened = page.locator('[data-testid="menu"]').get_attribute("aria-expanded")
    page.keyboard.press("Tab")
    first_link = page.evaluate("document.activeElement.textContent.trim()")
    page.keyboard.press("Shift+Tab")
    back = page.evaluate("document.activeElement.getAttribute('data-testid')")
    page.keyboard.press("Escape")
    page.wait_for_timeout(350)
    closed = page.locator('[data-testid="menu"]').get_attribute("aria-expanded")
    focus_after = page.evaluate("document.activeElement.getAttribute('data-testid')")
    record("T-33", "Keyboard: Enter opens menu, Shift+Tab back, Escape closes",
           on_menu == "menu" and opened == "true" and first_link == "Education" and back == "menu" and closed == "false" and focus_after == "menu",
           f"3rd Tab on={on_menu}; after Enter aria-expanded={opened}; next Tab={first_link}; Shift+Tab={back}; after Escape aria-expanded={closed}, focus={focus_after}")
    ctx.close()

    browser.close()

json.dump(results, open(f"{OUT}/results.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
fails = [r for r in results if r["result"] == "FAIL"]
print(f"\n{len(results) - len(fails)}/{len(results)} passed")
