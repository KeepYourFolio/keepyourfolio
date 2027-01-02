# Un loyer déjà enregistré (même SCPI, même mois, même montant) : le PC le refuse, le téléphone le signale.
import os
DOSSIER=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(DOSSIER,'outils.py'),encoding='utf-8').read())
D=new('pc')
r=D.evaluate("""async()=>{window.kyfAsk=async()=>true;
localStorage.setItem('kyf-av',JSON.stringify([{id:'a1',type:'av',contratNom:'AV test',loyers:[{id:'h1',date:'2026-12-29',montant:31.78,posId:'1',posNom:'REMAKE LIVE',hist:true}]}]));
avPosSave('a1',[{id:'1',nom:'REMAKE LIVE',type:'immo',qty:10,pru:200,valeur:2000},{id:'2',nom:'Fonds euro',type:'fe',valeur:1000}]);
const op={id:'O-20261230-000000-essai',type:'scpi_dividende',scpi_env:'av',compte:'AV test',compte_id:'a1',nom:'SCPI Remake live',date:'2026-12-30',montant_c:3178,enveloppe:'SCPI'};
const n=()=>JSON.parse(localStorage.getItem('kyf-av'))[0].loyers.length, fe=()=>avPosLoad('a1').filter(p=>p.type==='fe')[0].valeur;
await __ma.a(op); const a=[n(),fe()];
await __ma.a(Object.assign({},op,{id:'O-20261230-000001-essai',type:'scpi_dividende_histo'})); const h=n();
await __ma.a(Object.assign({},op,{id:'O-20270102-000000-essai',date:'2027-01-02'}));
return [a,h,n(),fe()]}""")
verifie('PC : le loyer déjà au journal n’est pas ajouté une deuxième fois, celui du mois suivant oui',r,[[1,1000],1,2,1031.78])
A=new('tel',AND); onboard(A)
t=A.evaluate("""()=>{sv(K.cpt,[{id:'a1',nom:'AV test',type:'AV',kyf:'a1'}]);
sv('kyfm-scpil',[{nom:'REMAKE LIVE',env:'av',cid:'a1',ly:[{d:'2026-12-29',m:31.78}]}]);
const x=lyDeja('AV test','SCPI Remake live','2026-12-30',3178),y=lyDeja('AV test','SCPI Remake live','2027-01-02',3178);return [x&&x.d,y]}""")
verifie('téléphone : même règle',t,['2026-12-29',None])
verifie('aucune erreur de page',D.errs+A.errs,[])
B.close(); P.stop()
