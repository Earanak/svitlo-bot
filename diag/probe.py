import subprocess
from playwright.sync_api import sync_playwright
for h in ("www.dtek-oem.com.ua","www.dtek-kem.com.ua","www.dtek-dnem.com.ua"):
    o=subprocess.run(["curl","-s","-m","15","-w","\nHTTP %{http_code}",f"https://{h}/ua/shutdowns"],capture_output=True,text=True).stdout
    print("CURL",h,o[-1:-1] or "",o.splitlines()[-1],"edet15" if "edet=15" in o else "","csrf" if "csrf-token" in o else "",len(o))
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome")
    pg=b.new_page()
    r=pg.goto("https://www.dtek-oem.com.ua/ua/shutdowns",wait_until="domcontentloaded",timeout=30000)
    pg.wait_for_timeout(4000)
    h=pg.content()
    print("PLAIN CHROME",r.status,"edet15" if "edet=15" in h else "","csrf" if "csrf-token" in h else "",len(h))
    b.close()
