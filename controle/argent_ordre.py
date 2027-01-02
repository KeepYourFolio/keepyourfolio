# Annuler une saisie ANCIENNE ne doit pas effacer les saisies faites après elle.
import os
DOSSIER=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(DOSSIER,'outils.py'),encoding='utf-8').read())
PC=new('pc')
r=PC.evaluate("""async()=>{
const seed=()=>{localStorage.removeItem('kyf-ma-corr');
localStorage.setItem('kyf-livrets',JSON.stringify([{id:'L1',nom:'Livret A',type:'Livret A',solde:1000,taux:2}]));localStorage.removeItem('kyf-livrets-tx');
immoSave([{id:'i1',nom:'Studio',valeur:100000,loyerMensuel:500}]);
localStorage.setItem('kyf-scpi',JSON.stringify([{id:'s1',nom:'Pierre Test',env:'direct',parts:10,prixAchat:200,prixPart:200}]));};
let n=0; const op=(o)=>Object.assign({id:'O'+(++n)+'x'+Date.now(),date:'2026-12-01',devise:'EUR'},o);
const out={};
const run=async(nom,A,B,lire)=>{seed(); const a=await __ma.a(A), b=await __ma.a(B); const ok=a.ref&&__ma.u(a.ref); out[nom]={err:[a.err||'',b.err||''],v:lire()};};
const liv=()=>livLoad()[0], sc=()=>JSON.parse(localStorage.getItem('kyf-scpi'))[0], im=()=>immoLoad()[0];
const scpi=(q,p)=>op({type:'scpi_achat',scpi_env:'direct',enveloppe:'SCPI',nom:'Pierre Test',qty:String(q),prix:String(p),montant_c:q*p*100,frais_c:0});
await run('scpi',scpi(2,210),scpi(1,220),()=>[sc().parts,Math.round(sc().prixAchat*100)/100]);
const taux=(t,d)=>op({type:'livret_taux',enveloppe:'Livret',compte_id:'L1',taux:t,date:d});
await run('taux',taux(2.5,'2026-11-01'),taux(3,'2026-12-01'),()=>liv().taux);
const solde=(v)=>op({type:'solde_corr',enveloppe:'Livret',compte:'Livret A',compte_id:'L1',montant_c:v*100});
await run('solde',solde(1200),solde(1500),()=>liv().solde);
const val=(v)=>op({type:'immo_valeur',enveloppe:'Immobilier',nom:'Studio',compte:'Studio',montant_c:v*100,valeur_c:v*100});
await run('immo',val(110000),val(120000),()=>im().valeur);
localStorage.removeItem('kyf-alerts-cibles');
const al=await __ma.a(op({type:'alerte_cible',enveloppe:'PEA',cible_id:'C-test1',ticker:'CW8.PA',nom:'Amundi World',sens:'up',prix:'600'})); if(al.ref) __ma.u(al.ref);
out.alerte={v:JSON.parse(localStorage.getItem('kyf-alerts-cibles')||'[]').length};
return out;}""")
verifie('SCPI : premier achat annulé, le second reste',r['scpi']['v'],[11,201.82])
verifie('taux : le plus récent reste',r['taux']['v'],3)
verifie('solde corrigé : le plus récent reste',r['solde']['v'],1500)
verifie('bien : la valeur récente reste',r['immo']['v'],120000)
verifie('objectif de prix supprimé sur le téléphone : retiré du PC',r['alerte']['v'],0)
verifie('aucune erreur de page',PC.errs,[])
B.close(); P.stop()
