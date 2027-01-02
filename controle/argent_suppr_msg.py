# Suppression d'une saisie : le message dit la même chose que ce qui part vraiment.
import os
DOSSIER=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(DOSSIER,'outils.py'),encoding='utf-8').read())
A=new('tel',AND); onboard(A)
r=A.evaluate("""()=>{sv('grefresh','x');sv('kyfm-aut','1');
const a=[supprSuite({st:''}),supprSuite({st:'envoye'}),supprSuite({st:'valide'})];
const t=[envoiTitre([{act:'del'}],0),envoiTitre([],2),envoiTitre([{act:'mod'}],1),envoiTitre([],0)];sv('grefresh',null);return [a,t]}""")
verifie('jamais partie : rien ; déjà partie ou traitée par le PC : la suppression part',r[0],['Elle n’était pas partie : rien ne sera envoyé.']+['La suppression part vers Keep Your Folio PC.']*2)
verifie('la notification dit ce qui est parti',r[1],['1 suppression envoyée à Google','2 opérations envoyées à Google','Envoyé à Google : 1 opération, 1 modification','Envoyé à Google'])
verifie('aucune erreur de page',A.errs,[])
B.close(); P.stop()
