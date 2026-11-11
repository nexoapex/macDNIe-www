"""Structural accessibility check for the built site (stdlib + Playwright).

    pip install playwright && playwright install chromium
    python3 scripts/a11y.py

Serves this directory and loads a representative page per language in a real
browser at 390px. Checks html lang, a single main landmark, the skip link, a
single h1, horizontal overflow, table headers, form labels, WCAG 2.2 target
size (2.5.8) on standalone controls, and body-text contrast. Everything here
was verified clean when added, so a hit is a regression.
"""
import http.server, functools, threading, re, os, pathlib
from playwright.sync_api import sync_playwright
PORT=8907
ROOT = pathlib.Path(__file__).resolve().parent.parent
h=functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(ROOT))
srv=http.server.ThreadingHTTPServer(("127.0.0.1",PORT),h)
threading.Thread(target=srv.serve_forever,daemon=True).start()
PATHS=["/certificado-digital-mac.html","/en/digital-certificate-mac.html","/ca/certificat-digital-mac.html","/eu/ziurtagiri-digitala-mac.html","/gl/certificado-dixital-mac.html","/","/lector-dnie-mac.html","/autofirma-mac.html","/glosario.html","/firmar-pdf-dnie-mac.html","/dnie-firefox-mac.html","/instalar-dnie-mac.html","/dnie-safari-chrome-mac.html","/en/","/en/sign-pdf-dnie-mac.html","/en/install-dnie-mac.html","/eu/dnie-irakurgailua-mac.html","/eu/dnie-safari-chrome-mac.html","/ca/dnie-firefox-mac.html","/gl/asinar-pdf-dnie-mac.html","/gl/instalar-dnie-mac.html","/app-dnie-movil.html","/en/dnie-nfc-phone-app.html","/ca/app-dnie-mobil.html","/eu/dnie-aplikazioa-mugikorra.html","/gl/app-dnie-mobil.html","/movil/","/ca/","/eu/","/gl/"]
def lum(c):
    m=re.match(r'rgba?\((\d+), (\d+), (\d+)',c)
    if not m: return None
    f=lambda v:(int(v)/255/12.92) if int(v)/255<=0.03928 else ((int(v)/255+0.055)/1.055)**2.4
    r,g,b=[f(x) for x in m.groups()]; return 0.2126*r+0.7152*g+0.0722*b
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":390,"height":844})
    for path in PATHS:
        pg.goto(f"http://127.0.0.1:{PORT}{path}",wait_until="networkidle")
        n=[]
        if not pg.evaluate("document.documentElement.lang"): n.append("no <html lang>")
        if pg.locator("main").count()!=1: n.append(f"main x{pg.locator('main').count()}")
        if pg.locator("a.skip").count()==0: n.append("no skip link")
        if pg.locator("h1").count()!=1: n.append(f"h1 x{pg.locator('h1').count()}")
        if pg.evaluate("document.documentElement.scrollWidth > window.innerWidth + 1"): n.append("horizontal scroll at 390px")
        noth=pg.evaluate("()=>[...document.querySelectorAll('table')].filter(t=>!t.querySelector('th')).length")
        if noth: n.append(f"{noth} table(s) no <th>")
        bad=pg.evaluate("""()=>[...document.querySelectorAll('input,select,textarea')].filter(e=>e.type!=='hidden'&&!e.labels?.length&&!e.getAttribute('aria-label')).length""")
        if bad: n.append(f"{bad} unlabelled control(s)")
        small=pg.evaluate("""()=>[...document.querySelectorAll('a,button')].filter(el=>{const r=el.getBoundingClientRect();
          if(!r.height||r.height>=24)return false;const bl=el.closest('p,li,td,figcaption,dd');
          if(bl&&bl.textContent.trim().length>el.textContent.trim().length+2)return false;return true;})
          .map(el=>(el.innerText||el.tagName).trim().slice(0,28))""")
        n+= [f"tap target <24px: {t}" for t in small]
        c=pg.evaluate("""()=>{const el=document.querySelector('main p')||document.body;const s=getComputedStyle(el);
          let bg=s.backgroundColor,e=el;while((bg==='rgba(0, 0, 0, 0)'||bg==='transparent')&&e.parentElement){e=e.parentElement;bg=getComputedStyle(e).backgroundColor;}
          return [s.color,bg];}""")
        l1,l2=lum(c[0]),lum(c[1])
        if l1 is not None and l2 is not None:
            r=(max(l1,l2)+.05)/(min(l1,l2)+.05)
            if r<4.5: n.append(f"body contrast {r:.2f}:1")
        print(("FAIL " if n else "ok   ")+path)
        for x in n: print("       -",x)
    b.close()
srv.shutdown()
