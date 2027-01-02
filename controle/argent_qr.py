# Sans Google (QR codes) : le PC doit arriver aux mêmes montants, et scanner deux fois ne compte rien en double.
import os
DOSSIER=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(DOSSIER,'outils.py'),encoding='utf-8').read())
A=new('tel',AND); onboard(A); PH='phrase-secrete-test'; PAQ=[]
def envoi(js,arg=None):
    A.evaluate(js,arg)
    t=A.evaluate("""async(ph)=>{if(!document.getElementById('env')){const b=document.createElement('button');b.id='env';b.hidden=true;document.body.appendChild(b)} PH=ph; S.fileTxt=''; await envoyer(); const t=S.fileTxt; if(t) marquerEnvoi(); return t}""",PH)
    PAQ.append(t)
def add(o): envoi("""o=>{o=Object.assign({id:'O-'+stamp()+'-'+hms()+'-'+rnd(8),date:today(),ticker:'',isin:'',nom:'',qty:'',prix:'',frais_c:0,ticker_inconnu:false,compte_id:'',note:'',devise:'EUR',enveloppe:'PEA',compte:'PEA'},o);var l=ld(K.ops,[]);l.push(o);sv(K.ops,l)}""",o)
add(dict(type='versement',montant_c=100000))
add(dict(type='achat',ticker='CW8.PA',nom='Amundi World',qty='2',prix='200',frais_c=200,montant_c=40000))
PC=new('pc')
def recoit(t):
    e=PC.evaluate("""async([t,ph])=>{const T=KYFMobile._test;const c=await T.dechiffrer(JSON.parse(t),ph);const k=T.checkPaquet(c);if(k.err)return k.err;const i=T.importer(k.paq,k.avert,k.alertes);if(i.err)return i.err;await T.autoAppliquer();return ''}""",[t,PH])
    PC.wait_for_timeout(800); return e
def etat(): return [PC.evaluate("()=>+localStorage.getItem('kyf-cash-pea')"),PC.evaluate("()=>JSON.parse(localStorage.getItem('pea-positions')||'[]').map(p=>[p.qty,p.pru])")]
for t in PAQ: recoit(t)
verifie('QR : versement et achat reçus',etat(),[598,[[2,201]]])
for t in PAQ: recoit(t)
verifie('QR : scanner deux fois ne compte rien en double',etat(),[598,[[2,201]]])
PAQ.clear()
envoi("()=>{var l=ld(K.ops,[]),x=l.filter(o=>o.type==='achat')[0];x.qty='3';x.montant_c=60000;sv(K.ops,l);evtQ('mod',x)}"); recoit(PAQ.pop())
verifie('QR : achat modifié',etat(),[398,[[3,200.6667]]])
envoi("()=>{var l=ld(K.ops,[]),i=l.findIndex(o=>o.type==='achat'),x=l.splice(i,1)[0];sv(K.ops,l);evtQ('del',x)}"); recoit(PAQ.pop())
verifie('QR : achat supprimé',etat(),[1000,[]])
verifie('aucune erreur de page',A.errs+PC.errs,[])
B.close(); P.stop()
