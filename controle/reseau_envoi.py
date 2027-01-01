import os
DOSSIER=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(DOSSIER,'outils.py'),encoding='utf-8').read())
A=new('tel',AND); onboard(A); A.evaluate("()=>{sv('grefresh','R');GTOK='T';GEXP=Date.now()+36e5}")
def send(): A.evaluate("async()=>{AEF=0;AEB=false;await autoEnvoi()}"); A.wait_for_timeout(1000)
def coupe(r):
    if r.request.method=='POST' and ':append' in r.request.url and 'KYF_Mobile_Ops' in r.request.url:
        TABS.setdefault('KYF_Mobile_Ops',[]).extend(json.loads(r.request.post_data)['values']); return r.abort()   # écrit, mais la réponse se perd
    return google(r)
A.context.route('https://sheets.googleapis.com/**',coupe)
def add(i,m):
    A.evaluate("([i,m])=>{var l=ld(K.ops,[]);l.push({id:'O-'+stamp()+'-'+hms()+'-'+i,date:today(),ticker:'',isin:'',nom:'',qty:'',prix:'',frais_c:0,ticker_inconnu:false,compte_id:'',note:'',devise:'EUR',type:'versement',enveloppe:'PEA',compte:'PEA',montant_c:m});sv(K.ops,l)}",[i,m])
add('aaaaaaaa',10000); add('bbbbbbbb',20000); send()
A.evaluate("()=>{var l=ld(K.ops,[]);l[0].montant_c=15000;l.pop();sv(K.ops,l)}")  # corrigée et supprimée avant le nouvel essai
A.context.unroute('https://sheets.googleapis.com/**',coupe); send(); send()
verifie('réponse Google perdue : corrigée et supprimée arrivent',[[r[2],json.loads(r[4])['montant_c'] if r[4] else 0] for r in TABS['KYF_Mobile_Ops'][1:]],[['add',10000],['add',20000],['mod',15000],['del',0]])
verifie('aucune erreur de page',A.errs,[])
B.close(); P.stop()
