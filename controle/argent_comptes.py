# Le téléphone doit reprendre tous les comptes du PC : espèces d'un compte-titres sans ligne, crypto sans symbole.
import os
DOSSIER=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(DOSSIER,'outils.py'),encoding='utf-8').read())
A=new('tel',AND); onboard(A)
r=A.evaluate("""async()=>{const D={'kyf-cash-cto':3000,'pea-crypto-v1':{positions:[{id:'x',nom:'Bitcoin',ticker:'bitcoin',qte:0.01,pru:40000}],operations:[]}};
const o=gListe(D);o.pos=pcPos(D,o.comptes||[]);await chargerListe(o);return ld('pos',[]).map(p=>[p.env,p.nom,p.qty,p.pru]).sort()}""")
verifie('espèces du compte-titres et crypto sans symbole reprises',r,[['CTO','Espèces',1,3000],['Crypto','Bitcoin',0.01,40000]])
verifie('aucune erreur de page',A.errs,[])
B.close(); P.stop()
