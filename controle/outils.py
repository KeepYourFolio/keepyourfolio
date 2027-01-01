# Outils communs des contrôles : fausses données, faux Google, aucun accès au vrai réseau.
import os, re, json, mimetypes, urllib.parse
from playwright.sync_api import sync_playwright
REPO=os.path.dirname(DOSSIER)
PC_FICHIER=os.environ.get('PC','test/index.html')      # page PC contrôlée
TEL_DOSSIER=os.environ.get('TEL','atelier-m7')         # appli mobile contrôlée
def route(r):
    u=r.request.url
    if u.startswith('https://keepyourfolio.fr/'):
        p=u.split('?')[0].split('#')[0][len('https://keepyourfolio.fr/'):]
        if p=='' or p.endswith('/'): p+='index.html'
        f=os.path.realpath(os.path.join(REPO,p))
        if f.startswith(REPO) and os.path.isfile(f):
            return r.fulfill(path=f,content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream')
        return r.fulfill(status=404,body='')
    return r.abort()
ID='S'*40; TABS={'KYF_Data':[['KEY','DATA','TS','DEVICE']]}; LOG=[]
CORS={'Access-Control-Allow-Origin':'*','Access-Control-Allow-Headers':'*','Access-Control-Allow-Methods':'*'}
def J(r,o): r.fulfill(status=200,headers=CORS,content_type='application/json',body=json.dumps(o))
def col(c): return ord(c)-65
def google(r):
    u=urllib.parse.unquote(r.request.url); m=r.request.method
    if m=='OPTIONS': return r.fulfill(status=204,headers=CORS)
    body={}
    try: body=json.loads(r.request.post_data or '{}')
    except Exception: pass
    if 'googleapis.com/drive/v3/files' in u: return J(r,{'files':[{'id':ID,'name':'x'}],'id':ID})
    if 'userinfo' in u: return J(r,{'email':'t@example.com'})
    if 'script.google.com' in u or 'oauth2' in u: return J(r,{'access_token':'T','refresh_token':'R','expires_in':3600})
    path=u.split('?')[0]
    def put(rng,vals):
        mm=re.match(r"'?([\w ]+)'?!([A-Z])(\d+)",rng)
        if not mm: return
        t=TABS.setdefault(mm[1],[]); c=col(mm[2]); n=int(mm[3])-1
        for i,v in enumerate(vals):
            while len(t)<=n+i: t.append([])
            row=t[n+i]
            while len(row)<c+len(v): row.append('')
            row[c:c+len(v)]=v
    if path.endswith('values:batchUpdate'):
        for d in body.get('data',[]): put(d['range'],d['values'])
        return J(r,{})
    if path.endswith('values:batchGet'):
        rs=urllib.parse.parse_qs(urllib.parse.urlsplit(r.request.url).query).get('ranges',[])
        return J(r,{'valueRanges':[{'values':TABS.get(x.split('!')[0].strip("'"),[])} for x in rs] or [{'values':TABS['KYF_Data']}]})
    if '/values/' in path:
        rng=path.split('/values/')[1]; name=rng.split('!')[0].strip("':").split(':')[0]
        if rng.endswith(':append'):
            TABS.setdefault(name,[]).extend(body.get('values',[])); LOG.append('append '+name); return J(r,{'updates':{}})
        if rng.endswith(':clear'):
            t=TABS.setdefault(name,[]); mm=re.search(r'!A(\d+)',rng); del t[int(mm[1])-1 if mm else 0:]; return J(r,{})
        if m=='PUT': put(rng,body.get('values',[])); return J(r,{})
        if name not in TABS: return r.fulfill(status=400,headers=CORS,content_type='application/json',body='{"error":{"code":400}}')
        mm=re.search(r'!A(\d+)',rng); return J(r,{'values':TABS[name][int(mm[1])-1 if mm else 0:]})
    if path.endswith(':batchUpdate'):
        for q in body.get('requests',[]):
            a=q.get('addSheet')
            if a: TABS.setdefault(a['properties']['title'],[])
        return J(r,{'replies':[{'addSheet':{'properties':{'sheetId':99}}}]})
    return J(r,{'spreadsheetId':ID,'sheets':[{'properties':{'title':t,'sheetId':i,'gridProperties':{'rowCount':1000,'columnCount':26}}} for i,t in enumerate(TABS)]})
P=sync_playwright().start(); B=P.chromium.launch()
PCFILE=os.path.join(REPO,PC_FICHIER)
def page_pc():
    s=open(PCFILE,encoding='utf-8').read(); a='function maAnnuler(ref){'
    return s.replace(a,'window.__ma={a:function(o){return maAppliquer(o)},u:function(r){return maAnnuler(r)}};\n'+a)
def verifie(nom,obtenu,attendu):
    if obtenu==attendu: print('OK    ',nom)
    else: print('ECHEC ',nom,': obtenu',obtenu,'attendu',attendu)
def new(kind,ua=None):
    kw=dict(locale='fr-FR',timezone_id='Europe/Paris',service_workers='block')
    if kind=='pc': kw.update(viewport={'width':1536,'height':703})
    else: kw.update(viewport={'width':412,'height':915},is_mobile=True,has_touch=True,device_scale_factor=2,user_agent=ua)
    c=B.new_context(**kw); c.route('**/*',route)
    # le PC est joué avec le code de la page test, servi à l'adresse principale (la page test ne prend jamais les saisies)
    if kind=='pc': c.route(re.compile(r'https://keepyourfolio\.fr/(\?.*)?$'),lambda r:r.fulfill(body=page_pc(),content_type='text/html'))
    for p in ['https://*.googleapis.com/**','https://script.google.com/**','https://accounts.google.com/**']:
        c.route(p,lambda r: google(r) if 'fonts.g' not in r.request.url else r.fallback())
    g=c.new_page(); g.errs=[]; g.on('pageerror',lambda e:g.errs.append(str(e)[:300])); g.on('dialog',lambda d:d.dismiss())
    g.goto('https://keepyourfolio.fr/'+('' if kind=='pc' else TEL_DOSSIER+'/index.html'),wait_until='load',timeout=90000); g.wait_for_timeout(3000)
    return g
def onboard(g):
    g.locator('#wck').click(); g.locator('#wgo').click(); g.wait_for_timeout(1500)
    if g.locator('#insn').count(): g.locator('#insn').click(); g.wait_for_timeout(900)
    g.get_by_text('Minimum').locator('visible=true').first.click(); g.wait_for_timeout(900)
    for _ in (1,2):
        for ch in '4829':
            g.evaluate("c=>{const b=[...document.querySelectorAll('button')].find(e=>e.getClientRects().length&&e.innerText.trim().split(/\\s/)[0]===c);b&&b.click()}",ch); g.wait_for_timeout(150)
        g.wait_for_timeout(1000)
    g.wait_for_timeout(2500)
AND='Mozilla/5.0 (Linux; Android 14; SM-S928B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0 Mobile Safari/537.36'
IOS='Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1'
