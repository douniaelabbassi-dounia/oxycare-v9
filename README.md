# OxyCare – version 9

Version 8 corrigée selon le rapport de conformité du 27 novembre 2026,
en suivant « OxyCare — The Brief » et le « Website Creation Plan ».

En ligne : https://douniaelabbassi-dounia.github.io/oxycare-v9/

## Pages

| URL | Page |
| --- | --- |
| `/` | Accueil |
| `/seniors-rabat/` | Accompagnement des seniors |
| `/mre-parents/` | Parents seuls au Maroc (MRE) |
| `/marhaba-bkoum/` | Pack Marhaba Bkoum |
| `/demarches-administratives/` | Démarches administratives |
| `/gestion-automobile/` | Gestion automobile |
| `/tarifs/` | Tarifs |
| `/temoignages/` | Témoignages |
| `/a-propos/` | À propos, équipe, protocoles |
| `/blog/` | Guides pratiques |
| `/contact/` | Contact et formulaire |
| `/mentions-legales/`, `/confidentialite/` | Projets de textes juridiques (non indexés) |

## Modifier le site

Les pages sont générées par `_outils/build.py` (Python 3, sans dépendance) :

```sh
python3 _outils/build.py
```

- Textes, coordonnées, descripteur : en haut de `_outils/build.py`.
- Numéro WhatsApp et destination du formulaire : `CONFIG` en haut de `js/app.js`.
- Styles : `css/style.css`.

## Informations à fournir par OxyCare

Elles sont visibles sur le site, en jaune :
- `à confirmer` : une information courte ;
- encadré « À fournir par OxyCare » : un contenu plus long.

Rien n'a été inventé.

## Formulaire

Les demandes sont envoyées par e-mail via FormSubmit (formsubmit.co), sans passer par WhatsApp.
Au premier envoi réel, FormSubmit envoie un e-mail d'activation à l'adresse de destination : il faut cliquer sur le lien.

## Mesure

Le site pousse ces événements dans `window.dataLayer` :
- `whatsapp_click`
- `call_click`
- `email_click`
- `form_submit`
- `form_error`

Aucun outil de mesure n'est chargé et aucun cookie n'est déposé.
