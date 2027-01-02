# Supprimer puis restaurer un achat déjà suivi d'une vente doit redonner exactement le même état.
import os
DOSSIER=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(DOSSIER,'outils.py'),encoding='utf-8').read())
PC=new('pc')
r=PC.evaluate("""async()=>{window.kyfAsk=async()=>true;
const op=(type,o)=>Object.assign({id:'O'+type+Date.now(),type,enveloppe:'PEA',compte:'PEA',ticker:'CW8.PA',nom:'Amundi World',date:'2026-12-01',devise:'EUR',frais_c:0},o);
ETF.length=0; ETF.push({name:'Amundi World',ticker:'CW8.PA',pru:200,qty:10,montant:2000,enveloppe:'PEA'}); etfSave();
await __ma.a(op('achat',{qty:'2',prix:'200',montant_c:40000,frais_c:150}));
await __ma.a(op('vente',{qty:'1',prix:'250',montant_c:25000}));
const etat=()=>[ETF[0].qty,ETF[0].pru,etfTransLoad().find(t=>t.type==='vente').gainNet];
const avant=etat();
await deleteTransaction(etfTransLoad().find(t=>t.type==='achat').id);
const e=kyfCorbeilleLoad().find(e=>e.storeKey==='etfTransLoad'); kyfCorbeilleRestore(e.id);
const sans=getLivretLogo(undefined);
return [avant,etat(),sans];}""")
verifie('achat supprimé puis restauré : quantité, prix de revient et gain de la vente inchangés',r[1],r[0])
verifie('livret sans banque : pas de blocage',r[2],'')
verifie('aucune erreur de page',PC.errs,[])
B.close(); P.stop()
