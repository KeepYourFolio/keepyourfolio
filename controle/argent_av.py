import os
DOSSIER=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(DOSSIER,'outils.py'),encoding='utf-8').read())
PC=new('pc')
r=PC.evaluate("""async()=>{
const seed=()=>{avSave([{id:'C1',contratNom:'Test',assureur:'X',type:'av',fondsEuros:5000,versements:8000,valeur:0}]);
const a=avPosLoadAll();a.C1=[{id:'P1',type:'etf',nom:'World',ticker:'CW8.PA',isin:'',pru:100,qty:10,valeur:1000},{id:'P2',type:'scpi',nom:'Pierre',ticker:'',pru:0,qty:0,valeur:2000}];localStorage.setItem(AV_POS_KEY,JSON.stringify(a));
localStorage.setItem('kyf-livrets',JSON.stringify([{id:'L1',nom:'Livret A',type:'Livret A',solde:1000}]));localStorage.setItem(AV_ARB_KEY,'[]');};
const e=()=>{const c=avLoad()[0];return {fe:c.fondsEuros,rach:c.rachats||0,val:c.valeur||0,p:avPosLoad('C1').map(p=>[p.nom,p.qty,p.pru,p.valeur]),liv:livLoad()[0].solde}};
const base={compte_id:'C1',compte:'Test',enveloppe:'AV',date:'2026-12-01',devise:'EUR'};
let n=0; const op=o=>Object.assign({id:'O'+(++n)+'x'+Date.now()},base,o);
const achat=(q,pr)=>op({type:'av_ligne_achat',ligne:'World',qty:q,prix:pr,frais_c:0,montant_c:q*pr*100});
const rach=(src,m)=>op({type:'av_rachat',source:src,montant_c:m*100});
const liv=(t,m)=>({id:'O'+(++n)+'x',type:t,compte_id:'L1',enveloppe:'Livret',date:'2026-12-01',montant_c:m*100,devise:'EUR'});
const out={};
const run=async(nom,ops)=>{ seed(); const r=[]; for(const o of ops){const a=await __ma.a(o); r.push(a);} 
 const tous=e(); const ok=__ma.u(r[0].ref); out[nom]={err:r.map(x=>x.err||''),tous,annule1:ok,apres:e()};
 seed(); for(const o of ops.slice(1)) await __ma.a(o); out[nom].attendu=e(); };
await run('2 achats',[achat(2,110),achat(3,120)]);
await run('rachat puis rachat',[rach('Pierre',100),rach('Fonds en euros',500)]);
await run('rachat puis achat',[rach('Pierre',100),achat(2,110)]);
await run('achat puis rachat',[achat(2,110),rach('Pierre',100)]);
await run('frais puis achat',[op({type:'frais_av',source:'Pierre',montant_c:1000}),achat(2,110)]);
await run('arbitrage puis rachat',[op({type:'arbitrage',source:'Pierre',destination:'Fonds en euros',montant_c:30000,frais_c:0}),rach('Fonds en euros',500)]);
await run('valeur ancienne puis recente',[op({type:'av_ligne_valeur',ligne:'Pierre',valeur_c:210000}),op({type:'av_ligne_valeur',ligne:'Pierre',valeur_c:220000})]);
await run('arbitrage seul',[op({type:'arbitrage',source:'Pierre',destination:'Fonds en euros',montant_c:30000,frais_c:0})]);
await run('rachat seul',[rach('Pierre',100)]);
await run('achat seul',[achat(2,110)]);
await run('livret',[liv('livret_depot',300),liv('livret_retrait',50)]);
await run('ligne nouvelle puis achat',[op({type:'av_ligne_creation',ligne:'Nouv',ligne_type:'etf',ticker:'NV.PA',qty:1,prix:50,pru:50,montant_c:5000,frais_c:0}),op({type:'av_ligne_achat',ligne:'Nouv',qty:2,prix:60,frais_c:0,montant_c:12000})]);
return out;}""")
def f(n): return r[n]['apres']
def p(n): return f(n)['p']
verifie('2 achats, le premier annulé',p('2 achats')[0][1:3],[13,104.6154])
verifie('2 rachats, le premier annulé',[f('rachat puis rachat')['fe'],f('rachat puis rachat')['rach'],p('rachat puis rachat')[1][3]],[4500,500,2000])
verifie('rachat puis achat, rachat annulé',[p('rachat puis achat')[0][1],p('rachat puis achat')[1][3]],[12,2000])
verifie('achat puis rachat, achat annulé',[p('achat puis rachat')[0][1],p('achat puis rachat')[1][3]],[10,1900])
verifie('frais puis achat, frais annulés',[p('frais puis achat')[0][1],p('frais puis achat')[1][3]],[12,2000])
verifie('arbitrage puis rachat, arbitrage annulé',[f('arbitrage puis rachat')['fe'],p('arbitrage puis rachat')[1][3]],[4500,2000])
verifie('valeur ancienne annulée, la récente reste',p('valeur ancienne puis recente')[1][3],2200)
verifie('ligne nouvelle annulée, le second achat reste',p('ligne nouvelle puis achat')[2][1],2)
verifie('livret : dépôt annulé, retrait gardé',f('livret')['liv'],950)
verifie('aucune erreur de page',PC.errs,[])
B.close(); P.stop()
