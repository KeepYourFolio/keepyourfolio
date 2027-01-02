# Bandeau de synchronisation : un changement par ligne, avec son compte, l'avant et l'après (nouveau montant en gras).
import os
DOSSIER=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(DOSSIER,'outils.py'),encoding='utf-8').read())
A=new('tel',AND); onboard(A)
r=A.evaluate("""()=>{
const C=[{id:'p',nom:'PEA test',type:'PEA',kyf:'pea'},{id:'a1',nom:'PER test',type:'PER',kyf:'a1'}];sv(K.cpt,C);
const L=(cpt,nom,q,val,fix,cp)=>({src:'pc',compte:cpt,env:cpt,nom:nom,ticker:fix?'':nom,isin:'',qty:q,pru:10,val:val,fix:fix,cp:cp||''});
sv('pos',[L('PEA test','ABC.PA',10,0,0),L('PER test','Fonds Monde',1,1000,1,'ev-ded'),L('PER test','Fonds Monde',1,200,1,'ev-non-ded')]);
sv('kyfm-dcap',[{nom:'Plan A',montant:100}]); const a=pcSnap();
sv('pos',[L('PEA test','ABC.PA',12,0,0),L('PER test','Fonds Monde',1,1000,1,'ev-ded'),L('PER test','Fonds Monde',1,300,1,'ev-non-ded')]);
sv('kyfm-dcap',[{nom:'Plan A',montant:150}]); const D=pcDiff(a,pcSnap());
kNtf({k:'sync',g:'syn',t:'Synchronisé',s:D.join(' · '),L:D,h:D.join('\\n'),dur:60000});
return new Promise(ok=>setTimeout(()=>ok({D:D.map(x=>x.replace(/\\s/g,' ')),gras:[...document.querySelectorAll('#ntf .chg strong')].map(e=>e.textContent.replace(/\\s/g,' ')),hist:(ld('ntfh',[])[0]||{}).s||''}),600));}""")
verifie('un changement par ligne : PEA, PER (le bon compartiment), plan DCA',r['D'],
  ['Achat ABC.PA · PEA test : 10 → 12 parts','Monde · PER test, Non déductible : 200,00 € → 300,00 €','Plan DCA Plan A : 100,00 € → 150,00 €'])
verifie('bandeau : le nouveau montant en gras',r['gras'],['12 parts','300,00 €','150,00 €'])
verifie('historique : les mêmes lignes',len(r['hist'].split('\n')),3)
verifie('aucune erreur de page',A.errs,[])
A.screenshot(path='/tmp/mock/synchro_vue.png')
B.close(); P.stop()
