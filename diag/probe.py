from playwright.sync_api import sync_playwright
UA=("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36")
URL="https://www.dtek-oem.com.ua/ua/shutdowns"
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome",args=["--disable-blink-features=AutomationControlled"])
    print("chrome",b.version)
    for u in (URL,"https://www.dtek-oem.com.ua/"):
        c=b.new_context(user_agent=UA,locale="uk-UA",timezone_id="Europe/Kyiv",viewport={"width":1366,"height":900})
        pg=c.new_page()
        pg.on("response",lambda r:print("  resp",r.status,r.request.resource_type,r.url[:140]) if r.request.resource_type in("document","xhr","fetch") else None)
        try:
            r=pg.goto(u,wait_until="domcontentloaded",timeout=60000)
            print("STATUS",r.status,"HDR",{k:v[:120] for k,v in r.headers.items() if k!="set-cookie"})
        except Exception as e:
            print("ERR",str(e)[:300])
        pg.wait_for_timeout(15000)
        print("URL",pg.url,"TITLE",pg.title())
        print("META",pg.evaluate("[...document.querySelectorAll('meta')].map(m=>(m.name||m.httpEquiv||m.getAttribute('property'))+'='+(m.name=='csrf-token'?'<present>':m.content.slice(0,80)))"))
        print("FRAMES",[f.url[:160] for f in pg.frames])
        print("SCRIPTS",pg.evaluate("[...document.scripts].map(s=>s.src||('inline:'+s.text.slice(0,80)))")[:40])
        print("LEN",len(pg.content()),"TEXT",pg.inner_text("body")[:1500])
        print("HTML",pg.content()[:1500])
        c.close()
    b.close()
