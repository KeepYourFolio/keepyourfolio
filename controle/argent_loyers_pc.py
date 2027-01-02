# Loyer d'une SCPI en contrat : supprimé ou redaté sur le PC, il ne compte plus en double sur le téléphone.
import os
DOSSIER=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(DOSSIER,'outils.py'),encoding='utf-8').read())
A=new('tel',AND); onboard(A)
r=A.evaluate("""()=>{sv(K.cpt,[{id:'a1',nom:'AV test',type:'AV',kyf:'a1'}]);
const op=(id,date,st)=>({id,type:'scpi_dividende',scpi_env:'av',compte:'AV test',nom:'SCPI Essai',date,montant_c:9000,st});
sv(K.ops,[op('O-1','2026-11-30','valide'),op('O-2','2026-12-29','valide'),op('O-3','2026-12-30','envoye')]);
const pc=ly=>{sv('kyfm-scpil',[{nom:'SCPI Essai',env:'av',cid:'a1',ly}]);lyPcRecale();return ld(K.ops,[]).map(o=>o.st)};
const base=[{d:'2026-11-26',m:90},{d:'2026-11-30',m:90},{d:'2026-12-24',m:90}];
const a=pc(base); const n=pcRecus('AV test').filter(x=>x.d.slice(0,7)==='2026-12').length;
const b=pc(base.concat([{d:'2026-12-29',m:90}])); const c=pc([]);
return {a,n,b,c};}""")
verifie('retiré sur le PC : ignoré ; présent ou pas encore traité : gardé',r['a'],['valide','ignore','envoye'])
verifie('même montant déjà saisi en décembre : pas compté une deuxième fois',r['n'],0)
verifie('rétabli sur le PC : il revient',r['b'],['valide','valide','envoye'])
verifie('sans journal reçu : rien ne change',r['c'],['valide','valide','envoye'])
verifie('aucune erreur de page',A.errs,[])
B.close(); P.stop()
