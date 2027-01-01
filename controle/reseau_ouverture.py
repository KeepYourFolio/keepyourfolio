import http.server, threading, time, functools, sys, os
from playwright.sync_api import sync_playwright
LENT=[0]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
    def do_GET(s):
        if LENT[0]: time.sleep(LENT[0])
        return super().do_GET()
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8765),functools.partial(H,directory=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),os.environ.get('TEL','atelier-m7'))))
threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as P:
    b=P.chromium.launch(); c=b.new_context(); c.route(lambda u:'localhost:8765' not in u, lambda r:r.abort()); g=c.new_page()
    g.goto('http://localhost:8765/index.html'); g.wait_for_timeout(5000); g.reload(); g.wait_for_timeout(3000)
    for d in (0,12):
        LENT[0]=d; t=time.time(); g.reload(wait_until='domcontentloaded',timeout=60000); dt=time.time()-t
        ok=dt<6 and len(g.inner_text('body'))>20
        print('OK    ' if ok else 'ECHEC ','ouverture avec un serveur '+('normal' if not d else 'très lent')+('' if ok else ' : %.1f s'%dt))
    LENT[0]=0
srv.shutdown()
