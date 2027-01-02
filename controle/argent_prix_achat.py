# Une ligne sans cours compte au prix d'achat dans les totaux (comme sur le téléphone), sans inventer de gain.
import os
DOSSIER=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(DOSSIER,'outils.py'),encoding='utf-8').read())
PC=new('pc')
r=PC.evaluate("""()=>{
ETF.length=0; ETF.push({name:'Sans cours',ticker:'XXXX.PA',pru:200,qty:10,montant:2000,enveloppe:'PEA'}); etfSave();
localStorage.setItem('kyf-or',JSON.stringify([{id:'o1',metal:'or',qty:1,poids:31.1,prixAchat:400,date:'2026-01-05'}]));
cryptoState.positions=[{ticker:'ZZZ',id:'zzz',nom:'Zed',qte:4,pru:100}]; cryptoState.stables=[]; localStorage.setItem('pea-crypto-v1',JSON.stringify(cryptoState));
window._lp={}; window._orSpotPrices={}; delete cryptoPrices.ZZZ;
renderKPIs({}); renderAllocDonut({});
const e=ETF[0];
return {titre:getEval(e,undefined), inconnu:kyfEtfNoPrice(e,{}), auPrix:kyfEtfAtCost(e,{}), historique:kyfEtfSansCours(e,{}),
 crypto:getEvalCrypto(cryptoState.positions[0]), or:kyfOrTotal(), total:Math.round(window._kyfTotalGlobal),
 mention:(document.getElementById('kyfSansCours')||{}).textContent,
 sansCout:[kyfEtfNoPrice({qty:1,ticker:'Y'},{}), getEval({qty:1,ticker:'Y'},undefined)]};}""")
verifie('titre sans cours : compté au prix d\'achat',[r['titre'],r['inconnu'],r['auPrix']],[2000,False,True])
verifie('crypto et or sans cours : comptés au prix d\'achat',[r['crypto'],r['or']],[400,400])
verifie('patrimoine total : 2000 + 400 + 400',r['total'],2800)
verifie('mention affichée',r['mention'],'1 ligne sans cours comptée au prix d\'achat')
verifie('historique toujours protégé contre un cours manquant',r['historique'],True)
verifie('sans cours ni coût : toujours inconnue',r['sansCout'],[True,0])
verifie('aucune erreur de page',PC.errs,[])
B.close(); P.stop()
