import os
DOSSIER=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(DOSSIER,'outils.py'),encoding='utf-8').read())
import re
a=open(os.path.join(REPO,TEL_DOSSIER,'index.html'),encoding='utf-8').read()
V=sorted(set(re.findall(r'v==="([a-z0-9_]+)"',a)))
g=new('tel',AND); onboard(g); g.set_viewport_size({'width':412,'height':860})
g.evaluate("()=>{var t='2026-12-31';sv(K.ops,[{id:'O1',type:'achat',enveloppe:'PEA',compte:'PEA',ticker:'CW8.PA',nom:'Amundi MSCI World',date:t,qty:'2',prix:'500',frais_c:0,montant_c:100000},{id:'O2',type:'versement',enveloppe:'PEA',compte:'PEA',date:t,montant_c:25000,qty:'',prix:'',frais_c:0,ticker:'',nom:''}])}")
g.wait_for_timeout(800)
V=[v for v in V if v not in ("confirm","cpre","string","v","2av","av","quatre","rapide","sci","verre","visible","direct","etf","ile","lent","n","o","object","per")]
for v in V:
    n=len(g.errs)
    try:
        g.evaluate("v=>go(v,{})",v); g.wait_for_timeout(350); g.evaluate("scrollTo(0,9999)"); g.wait_for_timeout(100)
        r=g.evaluate("()=>[S.v,document.getElementById('app').innerText.trim().length,document.documentElement.scrollWidth,!!document.querySelector('#app .fh2'),(()=>{const h=document.querySelector('#app .fh2');return h&&scrollY>60?Math.round(h.getBoundingClientRect().top):null})()]")
    except Exception as e: r=str(e)[:700]
    bad = isinstance(r,str) or r[1]<15 or r[2]>414 or (r[4] is not None and not 0<=r[4]<=40) or len(g.errs)>n
    if bad: print('ECHEC  écran',v,r,g.errs[n:][:2])
verifie('%d écrans mobiles sans erreur'%len(V),len(g.errs),0)
B.close(); P.stop()
