import os
DOSSIER=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(DOSSIER,'outils.py'),encoding='utf-8').read())
A=new('tel',AND); onboard(A); A.evaluate("()=>{sv('grefresh','R');GTOK='T';GEXP=Date.now()+36e5}")
def send(): A.evaluate("async()=>{AEF=0;AEB=false;await autoEnvoi()}"); A.wait_for_timeout(800)
def add(o):
    A.evaluate("""o=>{o=Object.assign({id:'O-'+stamp()+'-'+hms()+'-'+rnd(8),date:today(),ticker:'',isin:'',nom:'',qty:'',prix:'',frais_c:0,ticker_inconnu:false,compte_id:'',note:'',devise:'EUR'},o);var l=ld(K.ops,[]);l.push(o);sv(K.ops,l)}""",o); send()
E='PEA'
add(dict(type='versement',enveloppe=E,compte=E,montant_c=100000))
add(dict(type='achat',enveloppe=E,compte=E,ticker='CW8.PA',nom='Amundi World',qty='2',prix='200',frais_c=200,montant_c=40200))
add(dict(type='vente',enveloppe=E,compte=E,ticker='CW8.PA',nom='Amundi World',qty='1',prix='250',montant_c=25000))
add(dict(type='dividende',enveloppe=E,compte=E,ticker='CW8.PA',nom='Amundi World',montant_c=1200,reinvesti=False))
add(dict(type='retrait',enveloppe=E,compte=E,montant_c=10000))
add(dict(type='crypto_achat',enveloppe='Crypto',compte='Crypto',ticker='BTC',nom='Bitcoin',qty='0.01',prix='50000',montant_c=50000))
add(dict(type='crypto_vente',enveloppe='Crypto',compte='Crypto',ticker='BTC',nom='Bitcoin',qty='0.004',prix='60000',montant_c=24000))
add(dict(type='livret_depot',enveloppe='Livret',compte='Livret A',montant_c=30000))
add(dict(type='livret_retrait',enveloppe='Livret',compte='Livret A',montant_c=5000))
PC=new('pc')
PC.evaluate("async()=>{kyfSetOAuthShared(false);window.oauthGetOrCreateSheet=async()=>'S'.repeat(40);sessionStorage.setItem('kyf-oauth-verifier','v');await oauthExchangeCode('code','v')}"); PC.wait_for_timeout(5000)
PC.evaluate("async()=>{localStorage.setItem('kyf-oauth-sheetid','S'.repeat(40));await window.kyfMaAuto()}"); PC.wait_for_timeout(2500)
Q="()=>KYFMobile._test.queue().paquets.flatMap((p,i)=>p.ops.map((x,j)=>[i,j,x.op.type,x.etat]))"
Z=PC.evaluate(Q); order=['versement','achat','vente','dividende','retrait','crypto_achat','crypto_vente','livret_depot','livret_retrait']
for t in order:
    for z in PC.evaluate(Q):
        if z[2]==t and z[3]=='attente':
            PC.evaluate("([i,j])=>KYFMobile._test.valider(i,j)",[z[0],z[1]]); PC.wait_for_timeout(1500)
MOB="()=>{const L=patSel('Tout').all;return L.map(x=>[x.m.compte,x.m.nom,x.m.env,x.m.qty,Math.round(x.cost*100)/100,x.m.nom=='Espèces'||x.m.env=='Livret'||x.m.env=='Liquidités'?x.val:''])}"
def state(nom,parts,pru,caisse,gain):
    A.evaluate("async()=>{await pccSync()}"); A.wait_for_timeout(1500)
    pos=PC.evaluate("()=>JSON.parse(localStorage.getItem('pea-positions')||'[]').map(p=>[p.qty,p.pru])")
    g=PC.evaluate("()=>JSON.parse(localStorage.getItem('kyf-etf-transactions')||'[]').filter(t=>t.type==='vente').map(t=>t.gainNet)")
    c=float(PC.evaluate("()=>localStorage.getItem('kyf-cash-pea')||0"))
    tel=A.evaluate("()=>patSel('Tout').all.filter(x=>x.m.env==='PEA'&&x.m.nom!=='Espèces').map(x=>[x.m.qty,Math.round(x.cost*100)/100])")
    verifie(nom+' (PC)',[pos,c,g],[[[parts,pru]] if parts else [],caisse,gain])
    verifie(nom+' (téléphone)',tel,[[parts,round(parts*pru,2)]] if parts else [])
state('saisie de départ',1,201,760,[49])
def change(js):
    A.evaluate(js); send(); PC.evaluate("()=>window.kyfMaAuto()"); PC.wait_for_timeout(4000)
change("()=>{var l=ld(K.ops,[]),x=l.filter(o=>o.type==='achat')[0];x.qty='3';x.montant_c=60200;sv(K.ops,l);evtQ('mod',x)}")
state('achat corrigé après une vente',2,200.6667,560,[49.33])
change("()=>{var l=ld(K.ops,[]),i=l.findIndex(o=>o.type==='retrait'),x=l.splice(i,1)[0];sv(K.ops,l);evtQ('del',x)}")
state('retrait supprimé',2,200.6667,660,[49.33])
change("()=>{var l=ld(K.ops,[]),i=l.findIndex(o=>o.type==='vente'),x=l.splice(i,1)[0];sv(K.ops,l);evtQ('del',x)}")
state('vente supprimée',3,200.6667,410,[])
change("()=>{var l=ld(K.ops,[]),i=l.findIndex(o=>o.type==='achat'),x=l.splice(i,1)[0];sv(K.ops,l);evtQ('del',x)}")
state('achat supprimé',0,0,1012,[])
verifie('aucune erreur de page',[A.errs,PC.errs],[[],[]])
B.close(); P.stop()
