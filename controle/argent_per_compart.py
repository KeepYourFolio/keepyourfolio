# PER : le même fonds en déductible et en non déductible fait deux lignes, et le PC corrige ou supprime la bonne.
import os
DOSSIER=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(DOSSIER,'outils.py'),encoding='utf-8').read())
A=new('tel',AND); onboard(A)
CONTRAT={'id':'a1','type':'per','contratNom':'Contrat test','assureur':'X','versements':5000}
POS=[{'id':'1','nom':'Fonds Monde','isin':'FR0000000001','qty':40,'pru':25,'valeur':1200,'type':'uc','compartiment':'ev-ded'},
     {'id':'2','nom':'Fonds Monde','isin':'FR0000000001','qty':10,'pru':24,'valeur':300,'type':'uc','compartiment':'ev-non-ded'},
     {'id':'3','nom':'Fonds en euros','valeur':700,'type':'fe','compartiment':'ev-ded'}]
r=A.evaluate("""([c,pos])=>{const C=[{id:'a1',nom:'Contrat test',type:'PER',kyf:'a1'}];
sv(K.cpt,C); pcApply({pos:pcPos({'kyf-av':[c],'kyf-av-positions':{a1:pos}},C)});
const L=()=>patCalc(patLedger()).map(x=>x.m).filter(m=>m.env==='PER');
const vu=()=>L().map(m=>{const i=corrInfo(m);return [m.nom,m.cp||'',i?[i.q,i.p]:null]}).sort();
const avant=vu();
const m=L().find(m=>m.nom==='Fonds Monde'&&m.cp==='ev-non-ded');
go('cptd',{ac:m.compte}); render(); const titres=[...document.querySelectorAll('#app .gl span:first-child')].map(e=>e.textContent);
rnOpen('ligne',m.compte,m.nom,m.env,m); document.getElementById('pcq').value='12'; rnSave();
const op=ld(K.ops,[]).filter(o=>o.type==='position_corr')[0];
return {avant,titres,op,apres:vu()};}""",[CONTRAT,POS])
verifie('deux lignes pour le même fonds, chacune ses parts',[x for x in r['avant'] if x[0]=='Fonds Monde'],
  [['Fonds Monde','ev-ded',[40,25]],['Fonds Monde','ev-non-ded',[10,24]]])
verifie('titres des deux blocs',[t for t in r['titres'] if 'ductible' in t],['Déductible','Non déductible'])
verifie('la correction ne touche que le non déductible',[x for x in r['apres'] if x[0]=='Fonds Monde'],
  [['Fonds Monde','ev-ded',[40,25]],['Fonds Monde','ev-non-ded',[12,24]]])
PC=new('pc')
p=PC.evaluate("""async([c,pos,op])=>{window.kyfAsk=async()=>true;localStorage.setItem('kyf-av',JSON.stringify([c])); avPosSave('a1',pos);
const q=()=>avPosLoad('a1').filter(p=>p.nom==='Fonds Monde').map(p=>[p.compartiment,p.qty]);
await __ma.a(op); const corr=q();
await __ma.a(Object.assign({},op,{id:'O-20270102-000000-supprtest',type:'ligne_suppr',qty:'',prix:''})); return [corr,q()];}""",[CONTRAT,POS,r['op']])
verifie('PC : seule la ligne non déductible est corrigée',p[0],[['ev-ded',40],['ev-non-ded',12]])
verifie('PC : la suppression retire la bonne ligne',p[1],[['ev-ded',40]])
verifie('aucune erreur de page',A.errs+PC.errs,[])
B.close(); P.stop()
