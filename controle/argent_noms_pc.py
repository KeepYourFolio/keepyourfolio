# PC (page test) : noms de lignes présentés comme sur le téléphone, sans toucher aux données ni aux champs.
import os
os.environ['PC']='test/index.html'
DOSSIER=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(DOSSIER,'outils.py'),encoding='utf-8').read())
D=new('pc')
r=D.evaluate("""async()=>{localStorage.setItem('kyf-av-positions',JSON.stringify({a1:[{id:'1',nom:'REMAKE LIVE',type:'immo'},{id:'2',nom:'AIR LIQUIDE',ticker:'AI.PA'},{id:'3',nom:'PAEEM',ticker:'PAEEM'}]}));
await new Promise(o=>setTimeout(o,1000));
const d=document.createElement('div');d.innerHTML='<b>SCPI · REMAKE LIVE</b><i>AIR LIQUIDE</i><u>PAEEM</u><input value="REMAKE LIVE"><select><option value="REMAKE LIVE">REMAKE LIVE</option></select>';document.body.appendChild(d);
await new Promise(o=>setTimeout(o,300));
return [d.querySelector('b').textContent,d.querySelector('i').textContent,d.querySelector('u').textContent,d.querySelector('input').value,d.querySelector('select').value,d.querySelector('option').textContent,JSON.parse(localStorage.getItem('kyf-av-positions')).a1[0].nom]}""")
verifie('affichage en noms propres ; tickers, valeurs et données inchangés',r,['SCPI · Remake Live','Air Liquide','PAEEM','REMAKE LIVE','REMAKE LIVE','Remake Live','REMAKE LIVE'])
verifie('aucune erreur de page',D.errs,[])
B.close(); P.stop()
