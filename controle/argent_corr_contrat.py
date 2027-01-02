# « Modifier la ligne » d'un contrat (AV, PER) : les vraies parts et le vrai prix par part, sur le téléphone puis sur le PC.
import os
DOSSIER=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(DOSSIER,'outils.py'),encoding='utf-8').read())
A=new('tel',AND); onboard(A)
CONTRAT={'id':'a1','type':'per','contratNom':'Contrat test','assureur':'X','versements':5000}
POS=[{'id':'1','nom':'Fonds Monde','isin':'FR0000000001','qty':40,'pru':25,'valeur':1200,'type':'uc'},
     {'id':'2','nom':'Pierre SCPI','qty':5,'pru':200,'valeur':1100,'type':'immo'},
     {'id':'3','nom':'Fonds en euros','valeur':700,'type':'fe'},
     {'id':'4','nom':'Double','qty':3,'pru':10,'valeur':33,'type':'uc'},
     {'id':'5','nom':'Double','qty':2,'pru':20,'valeur':44,'type':'uc'}]
r=A.evaluate("""async([c,pos])=>{const C=[{id:'a1',nom:'Contrat test',type:'PER',kyf:'a1'}];
const D={'kyf-av':[c],'kyf-av-positions':{a1:pos}};
sv(K.cpt,C); pcApply({pos:pcPos(D,C)});
const L=()=>patCalc(patLedger()).map(x=>x.m).filter(m=>m.env==='PER');
const vu=()=>L().map(m=>{const i=corrInfo(m);return [m.nom,i?[i.q,i.p]:null]}).sort();
const avant=vu();
const m=L().find(m=>m.nom==='Fonds Monde');
go('cptd',{ac:m.compte}); rnOpen('ligne',m.compte,m.nom,m.env,m); const champs=[document.getElementById('pcq').value,document.getElementById('pcp').value];
document.getElementById('pcq').value='50'; rnSave();
const op=ld(K.ops,[]).filter(o=>o.type==='position_corr')[0];
const apres=vu(); const val=L().find(m=>m.nom==='Fonds Monde').val;
return {avant,champs,op,apres,val};}""",[CONTRAT,POS])
verifie('parts et prix par part de chaque ligne ; rien à saisir sur un montant',r['avant'],
  [['Double',None],['Fonds Monde',[40,25]],['Fonds en euros',None],['Pierre SCPI',[5,200]]])
verifie('écran « Modifier la ligne » : les bons chiffres',r['champs'],['40','25'])
verifie('envoi au PC : 50 parts à 25',[float(r['op']['qty']),float(r['op']['prix'])],[50,25])
verifie('après correction, le téléphone garde les vraies parts',r['apres'][1],['Fonds Monde',[50,25]])
verifie('valeur de la ligne suivie avec les parts',round(r['val'],2),1500)
PC=new('pc')
p=PC.evaluate("""async([c,pos,op])=>{window.kyfAsk=async()=>true;localStorage.setItem('kyf-av',JSON.stringify([c])); avPosSave('a1',pos);
await __ma.a(op); const q=avPosLoad('a1').find(p=>p.id==='1'); return [q.qty,q.pru,q.valeur];}""",[CONTRAT,POS,r['op']])
verifie('PC : la ligne reçoit 50 parts à 25',p,[50,25,1500])
verifie('aucune erreur de page',A.errs+PC.errs,[])
B.close(); P.stop()
