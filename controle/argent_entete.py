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
verifie('aucune erreur de page',A.errs,[])
A.wait_for_timeout(1500); A.screenshot(path='/tmp/mock/entete.png')
B.close(); P.stop()
