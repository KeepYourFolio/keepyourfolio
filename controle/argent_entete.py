# En-tête d'un compte : pas de « Séance » sans cours (SCPI : les loyers du dernier mois) ; un toucher bascule € / %.
import os
DOSSIER=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(DOSSIER,'outils.py'),encoding='utf-8').read())
A=new('tel',AND); onboard(A)
r=A.evaluate("""async()=>{sv(K.cpt,[{id:'a1',nom:'AV test',type:'AV',kyf:'a1'}]);
pcApply({pos:pcPos({'kyf-av':[{id:'a1',type:'av',contratNom:'AV test',versements:9000}],'kyf-av-positions':{a1:[{id:'1',nom:'SCPI Essai',qty:50,pru:200,valeur:10100,type:'immo'}]}},[{id:'a1',nom:'AV test',type:'AV',kyf:'a1'}])});
sv(K.ops,[{id:'O-1',type:'scpi_dividende',scpi_env:'av',compte:'AV test',nom:'SCPI Essai',date:'2026-12-24',montant_c:4500,st:'valide'}]);
go('cptd',{ac:'AV test'});render();
const t=()=>[...document.querySelectorAll('#app .p3q>div')].map(e=>e.textContent.replace(/\\s/g,' '));
const a=t();document.querySelector('#app [data-pu]').click();await new Promise(o=>setTimeout(o,300));const b=t();return {a,b};}""")
verifie('sans cours : loyers du dernier mois à la place de la séance',[r['a'][0],any('Séance' in x or 'Aujourd' in x for x in r['a'])],['Loyers déc.45,00 €',False])
verifie('depuis l’achat : en %, puis en euros au toucher',[r['a'][1],r['b'][1]],['Depuis l’achat+12,22 %','Depuis l’achat+1 100 €'])
d=A.evaluate("""()=>{const P=ld('kyfm-scpil',[]);const a=P[0];
const L=[{d:'2026-12-31',m:96,t:0},{d:'2026-11-30',m:90,t:0}];
sv('kyfm-scpil',[Object.assign({},a,{ly:L}),Object.assign({},a,{ly:L}),Object.assign({},a,{nom:'SCPI Autre',ly:[{d:'2026-12-15',m:31,t:0}]})]);
const o=(i,n,d,m)=>({id:i,type:'scpi_dividende_histo',scpi_env:'av',compte:'AV test',nom:n,date:d,montant_c:m,st:'envoye'});
sv(K.ops,[o('O-2','SCPI Essai','2026-12-01',9600),o('O-3','SCPI Autre','2026-12-15',3100),o('O-4','SCPI Autre','2026-12-15',3100)]);
const t=cptLoyers('AV test',[{m:{nom:'SCPI Essai',env:'AV'}}]);return [t.m,t.t];}""")
verifie('loyers en double (PC, téléphone, deux lignes) comptés une fois',d,['2026-12',12700])
verifie('aucune erreur de page',A.errs,[])
A.wait_for_timeout(1500); A.screenshot(path='/tmp/mock/entete.png')
B.close(); P.stop()
