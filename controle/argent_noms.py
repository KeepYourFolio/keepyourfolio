# Noms de lignes : même présentation partout, sigles gardés, données inchangées.
import os
DOSSIER=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(DOSSIER,'outils.py'),encoding='utf-8').read())
A=new('tel',AND); onboard(A)
r=A.evaluate("""()=>['REMAKE LIVE','SCPI Remake live','Iroko Zen','AIR LIQUIDE','LVMH','msci world','BNP PARIBAS','LA FRANCAISE DES JEUX','AMUNDI MSCI EM','iShares S&P 500','BTC','Fonds en euros','SCPI IROKO ZEN'].map(nomPropre)""")
verifie('noms propres',r,['Remake Live','SCPI Remake Live','Iroko Zen','Air Liquide','LVMH','MSCI World','BNP Paribas','La Francaise des Jeux','Amundi MSCI EM','iShares S&P 500','BTC','Fonds en euros','SCPI Iroko Zen'])
h=A.evaluate("""async()=>{sv(K.cpt,[{id:'a1',nom:'AV test',type:'AV',kyf:'a1'}]);sv(K.ops,[{id:'O-1',type:'scpi_dividende_histo',scpi_env:'av',enveloppe:'SCPI',compte:'AV test',nom:'REMAKE LIVE',date:'2026-12-29',montant_c:3178,st:'valide'}]);go('cptd',{ac:'AV test'});render();[...document.querySelectorAll('[data-ct]')].filter(b=>b.textContent.trim()==='Historique')[0].click();await new Promise(o=>setTimeout(o,400));return [document.querySelector('#app').textContent.includes('Remake Live'),ld(K.ops,[])[0].nom]}""")
verifie('historique : présenté « Remake Live », la donnée reste telle quelle',h,[True,'REMAKE LIVE'])
verifie('aucune erreur de page',A.errs,[])
B.close(); P.stop()
