# Liste de contrôle

Ce qui a été réparé reste vérifié. Fausses données uniquement, faux Google, aucun envoi réel.
Ce dossier ne fait partie d'aucune application.

## La lancer

    pip install playwright && playwright install chromium    (une fois ; node nécessaire)
    python3 -I controle/lancer.py                            tout
    python3 -I controle/lancer.py argent                     ou : reseau, ecrans

Par défaut : PC = page Test, mobile = Atelier. Pour contrôler autre chose :
`PC=index.html TEL=mobile python3 -I controle/lancer.py`

## Quand

- Avant une publication seulement, jamais pour répondre à une simple question.
- Retouche d'affichage : `ecrans`. Saisies, montants, corrections : `argent`. Envoi, hors ligne : `reseau`.
- Chaque bug réparé ajoute ici sa vérification.
