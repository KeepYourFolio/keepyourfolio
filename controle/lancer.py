# Lance les contrôles et n'affiche qu'un résumé. Usage : python3 -I controle/lancer.py [argent] [reseau] [ecrans]
import os,subprocess,sys
D=os.path.dirname(os.path.abspath(__file__))
GROUPES={'argent':['argent_pea','argent_av','argent_ordre','argent_qr','argent_comptes','argent_corbeille','argent_prix_achat','argent_corr_contrat','argent_per_compart','argent_synchro','argent_loyers_pc','argent_entete','argent_loyers_double','argent_suppr_msg','argent_noms','argent_noms_pc'],'reseau':['reseau_envoi','reseau_ouverture'],'ecrans':['ecrans_mobile']}
choix=sys.argv[1:] or list(GROUPES)
ok=0; ko=[]
for s in ['syntaxe']+[x for g in choix for x in GROUPES[g]]:
    try:
        r=subprocess.run([sys.executable,'-I',os.path.join(D,s+'.py')],capture_output=True,text=True,timeout=600)
        L=r.stdout.splitlines(); fin=r.returncode; err=(r.stderr.strip().splitlines() or [''])[-1]
    except subprocess.TimeoutExpired: L=[];fin=1;err='trop long'
    ok+=sum(l.startswith('OK') for l in L); ko+=[s+' : '+l[6:].strip()[:200] for l in L if l.startswith('ECHEC')]
    if fin: ko.append(s+' : arrêté en cours de route ('+err[:200]+')')
print('\n'.join('ECHEC '+x for x in ko) if ko else 'TOUT EST BON')
print('%d vérifications réussies, %d en défaut'%(ok,len(ko)))
sys.exit(1 if ko else 0)
