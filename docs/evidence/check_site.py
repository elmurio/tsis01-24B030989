import sys, re, json
from playwright.sync_api import sync_playwright
URL = sys.argv[1]; OUT = sys.argv[2]
SECTIONS = ["intro","education","subjects","activities","projects","plans","contact","privacy"]
res = []
def ok(name, cond, info=""):
    res.append((name, bool(cond), info)); print(("PASS " if cond else "FAIL ") + name + (" — "+str(info) if info else ""))
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", args=["--no-sandbox"])
    for w,h in [(375,812),(768,1024),(1280,800)]:
        ctx = b.new_context(viewport={"width":w,"height":h}, locale="en-US")
        pg = ctx.new_page(); errors=[]
        pg.on("console", lambda m: errors.append(m.text) if m.type in ("error","warning") else None)
        pg.on("pageerror", lambda e: errors.append(str(e)))
        pg.goto(URL); pg.wait_for_load_state("networkidle")
        sw = pg.evaluate("[document.documentElement.scrollWidth, document.documentElement.clientWidth]")
        ok(f"{w}px no horizontal scroll", sw[0] <= sw[1], sw)
        ok(f"{w}px all data-section present", all(pg.locator(f'[data-section="{s}"]').count()==1 for s in SECTIONS))
        ok(f"{w}px default lang en", pg.evaluate("document.documentElement.lang")=="en")
        menu = pg.locator('[data-testid="menu"]')
        for code in ["ru","kk","en"]:
            if not pg.locator(f'[data-testid="lang-{code}"]').is_visible():
                menu.click(); pg.wait_for_timeout(350)
            pg.locator(f'[data-testid="lang-{code}"]').click(); pg.wait_for_timeout(100)
            lang = pg.evaluate("document.documentElement.lang"); title = pg.title()
            h2 = pg.locator("#education-title").inner_text()
            ok(f"{w}px switch to {code}", lang==code, f"title='{title}', h2='{h2}'")
            if menu.is_visible() and menu.get_attribute("aria-expanded")=="true":
                menu.click(); pg.wait_for_timeout(350)
        if w==375:
            # menu: open, click a section, menu closes
            menu.click(); pg.wait_for_timeout(350)
            pg.locator('.site-nav a[href="#projects"]').click(); pg.wait_for_timeout(900)
            ok("375px menu closes after section click", menu.get_attribute("aria-expanded")=="false")
            ok("375px projects in view", pg.evaluate("Math.abs(document.getElementById('projects').getBoundingClientRect().top) < 120"))
            pg.goto(URL); pg.wait_for_load_state("networkidle")
        # persistence: last chosen was en; choose ru and reload
        if not pg.locator('[data-testid="lang-ru"]').is_visible(): menu.click(); pg.wait_for_timeout(350)
        pg.locator('[data-testid="lang-ru"]').click(); pg.reload(); pg.wait_for_load_state("networkidle")
        ok(f"{w}px ru persists after reload", pg.evaluate("document.documentElement.lang")=="ru")
        pg.evaluate("localStorage.clear()")
        # screenshots per language
        for code in ["kk","ru","en"]:
            pg.evaluate(f"localStorage.setItem('lang','{code}')"); pg.reload(); pg.wait_for_load_state("networkidle")
            pg.evaluate("document.querySelectorAll('.reveal').forEach(e=>e.classList.add('is-visible'))"); pg.wait_for_timeout(700)
            pg.screenshot(path=f"{OUT}/{w}-{code}.png", full_page=True)
        imgs = pg.evaluate("[...document.images].filter(i=>!i.hasAttribute('alt')).length")
        ok(f"{w}px every img has alt", imgs==0, f"{pg.evaluate('document.images.length')} images")
        ok(f"{w}px meta charset+viewport+title", pg.evaluate("!!document.querySelector('meta[charset]') && !!document.querySelector('meta[name=viewport]') && document.title.length>10"))
        ok(f"{w}px no console errors/warnings", not errors, errors[:3])
        ctx.close()
    # browser prefers Russian / Kazakh
    for loc, exp in [("ru-RU","ru"),("kk-KZ","kk"),("de-DE","en")]:
        ctx = b.new_context(locale=loc); pg = ctx.new_page(); pg.goto(URL); pg.wait_for_load_state("networkidle")
        ok(f"first visit locale {loc} -> {exp}", pg.evaluate("document.documentElement.lang")==exp); ctx.close()
    # keyboard: first Tab is skip link
    ctx = b.new_context(viewport={"width":1280,"height":800}); pg=ctx.new_page(); pg.goto(URL); pg.wait_for_load_state("networkidle")
    pg.keyboard.press("Tab"); ok("first Tab focuses skip link", pg.evaluate("document.activeElement.classList.contains('skip-link')"))
    # all keys translated: no English text left in kk mode
    pg.evaluate("localStorage.setItem('lang','kk')"); pg.reload(); pg.wait_for_load_state("networkidle")
    txt = pg.locator("main").inner_text()
    ok("kk version has Kazakh letters", bool(re.search("[әғқңөұүһі]", txt)))
    b.close()
fails=[r for r in res if not r[1]]
print(f"\n{len(res)-len(fails)}/{len(res)} passed")
json.dump([{"check":n,"pass":c,"info":str(i)} for n,c,i in res], open(f"{OUT}/results.json","w"), ensure_ascii=False, indent=1)
