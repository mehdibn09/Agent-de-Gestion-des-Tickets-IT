# TicketAssist · Agent de gestion des tickets IT

TicketAssist aide un service support à qualifier ses demandes. À partir de la description, il propose une catégorie, une équipe et une première réponse. Il calcule la priorité à partir de l’impact et de l’urgence saisis. Un administrateur confirme l’affectation et suit le traitement dans l’interface.

**Projet n° 10 · Support et ITSM · Mehdi Benjelloun et Oussama Kamil · Licence MIT**

**Pour l’encadrant** · [Voir la démonstration en images](#captures-décran) · [Suivre le scénario de démonstration](#parcours-de-démonstration)

## Démarrer avec Docker

Depuis le dossier qui contient `compose.yaml` :

1. Copier `.env.example` vers `.env` et renseigner deux clés aléatoires distinctes d’au moins 16 caractères dans `TICKET_API_KEY_CLIENT` et `TICKET_API_KEY_ADMIN`. Conserver le fichier s’il existe déjà.
2. Construire et démarrer les services.

```sh
docker compose up -d --build --wait
```

| Service | Adresse locale |
| --- | --- |
| Interface TicketAssist | [127.0.0.1:18503](http://127.0.0.1:18503/) |
| Documentation interactive de l’API | [127.0.0.1:18003/docs](http://127.0.0.1:18003/docs) |
| État de l’API et du modèle | [127.0.0.1:18003/health](http://127.0.0.1:18003/health) |

Dans la barre latérale de Streamlit, conserver `http://api:8000` dans **Adresse de l’API**. Utiliser la clé client pour analyser, créer et consulter les tickets. Utiliser la clé admin pour valider ou changer leur statut.

Docker entraîne le modèle de démonstration lors de la construction et conserve les tickets dans le volume SQLite `tickets`. Les ports sont accessibles depuis la machine locale.

<details>
<summary>Installation sans Docker</summary>

Installer Python 3.11 ou 3.12. Sous Windows, le script utilise le lanceur `py` si le dossier `.venv` n’existe pas.

```cmd
scripts\setup.bat
scripts\lancer_web.bat
```

Sous Linux ou macOS :

```sh
bash scripts/setup.sh
bash scripts/lancer_web.sh
```

L’interface écoute sur [localhost:8501](http://localhost:8501) et l’API sur [127.0.0.1:8000](http://127.0.0.1:8000/docs). Le script prépare l’environnement Python, les clés et le modèle de démonstration. [Installation, dépannage et sauvegarde](LIVRAISON.md)

</details>

## Parcours de démonstration

1. Dans **Créer un ticket**, saisir « Panne Wi-Fi » et une description telle que « Le réseau wifi ne permet plus la connexion Internet ». Choisir **Organisation** et **Critique**.
2. Cliquer sur **Analyser**. La proposition attendue est **Réseau**, équipe **Réseaux**, priorité **P1** et signalement pour escalade.
3. Cliquer sur **Créer pour validation humaine**. Dans **Suivi et validation**, ouvrir le ticket avec l’identifiant affiché.
4. Avec la clé admin, confirmer la catégorie, démarrer le traitement puis renseigner un compte rendu de résolution. La fiche conserve les actions dans son historique.

```mermaid
stateDiagram-v2
    [*] --> A_VALIDER
    A_VALIDER --> NOUVEAU : confirmer la catégorie
    NOUVEAU --> EN_COURS : démarrer
    EN_COURS --> RESOLU : renseigner la résolution
    RESOLU --> EN_COURS : rouvrir
```

## Captures d’écran

Parcours exécutés dans le navigateur sur la version de démonstration testée, avec des tickets fictifs. Les captures ci-dessous sont toutes visibles directement dans le README.

### Aperçu du site et analyse d’une panne

| Formulaire de création | Panne Wi-Fi, priorité P1 |
| --- | --- |
| ![Connexion, formulaire et légende P1 à P4](docs/screenshots/01-connexion-et-creation.png) | ![Panne Wi-Fi analysée avec catégorie Réseau, équipe Réseaux et signalement P1](docs/screenshots/04-analyse-et-escalade.png) |

### Trois exemples de qualification

| Compte verrouillé | Clavier défectueux |
| --- | --- |
| ![Compte verrouillé classé Accès, priorité P4 et équipe Gestion des accès](docs/screenshots/13-exemple-acces-p4.png) | ![Clavier défectueux classé Matériel, priorité P3 et équipe Support poste](docs/screenshots/14-exemple-materiel-p3.png) |

Une question sur la météo illustre le cas où l’agent s’abstient. L’écran affiche **À qualifier**, propose **Support N1** et signale la demande pour revue.

![Demande hors domaine, abstention et orientation vers Support N1](docs/screenshots/15-exemple-abstention.png)

### Saisie et enregistrement

| Options d’impact | Options d’urgence |
| --- | --- |
| ![Choix Individuel, Équipe et Organisation](docs/screenshots/02-choix-impact.png) | ![Choix Faible, Normale et Critique](docs/screenshots/03-choix-urgence.png) |

![Confirmation de création avec un identifiant et le statut À valider](docs/screenshots/05-ticket-cree.png)

### File des tickets et filtres

| File avec trois tickets à des statuts différents | Options du filtre de statut |
| --- | --- |
| ![Trois tickets À valider, En cours et Résolu, avec le graphique de répartition](docs/screenshots/16-file-avec-trois-statuts.png) | ![Filtre de statut, pagination et actualisation de la liste](docs/screenshots/06-file-filtres-et-statuts.png) |

### Validation, résolution et réouverture

| Confirmation de la catégorie | Démarrage du traitement |
| --- | --- |
| ![Sélection de la catégorie par l’administrateur](docs/screenshots/07-validation-de-la-categorie.png) | ![Ticket au statut Nouveau et bouton de prise en charge](docs/screenshots/08-prise-en-charge.png) |

| Saisie du compte rendu | Ticket résolu et historique |
| --- | --- |
| ![Compte rendu saisi avant validation de la résolution](docs/screenshots/09-compte-rendu-de-resolution.png) | ![Ticket résolu avec historique et bouton de réouverture](docs/screenshots/10-historique-et-reouverture.png) |

Après avoir appliqué l’action **Rouvrir**, le ticket repasse **En cours**. L’historique conserve la résolution précédente et ajoute l’événement de réouverture.

![Ticket revenu au statut En cours avec la ligne Réouverture dans son historique](docs/screenshots/17-ticket-reouvert-et-historique.png)

### Guide et documentation de l’API

| Guide intégré | Documentation interactive Swagger |
| --- | --- |
| ![Guide présentant le cycle de traitement et la lecture d’une analyse](docs/screenshots/11-guide.png) | ![Routes FastAPI permettant d’analyser, créer, lire et modifier les tickets](docs/screenshots/12-documentation-api.png) |

## Couverture du cahier des charges

| Attente | Fonction livrée |
| --- | --- |
| Lire et classer les demandes | Saisie par formulaire ou API. Le modèle classe la description parmi accès, logiciel, matériel et réseau, avec abstention si la confiance est insuffisante ou le texte hors vocabulaire. |
| Identifier la priorité | Matrice impact × urgence. Le demandeur renseigne ces deux champs. |
| Affecter le ticket | Équipe proposée à l’analyse, puis affectation enregistrée lorsque l’administrateur confirme la catégorie. |
| Préparer la première réponse | Gabarit métier affiché dans l’interface, adapté à la catégorie ou à la revue humaine. |
| Créer et suivre | Création à la demande, liste paginée, filtres, détail et historique SQLite. |
| Escalader les cas complexes | Signalement des P1 et des abstentions pour revue humaine. Support N1 est proposé en cas d’abstention. |

**Adaptations à valider avec l’encadrant.** L’extraction automatique de l’impact et de l’urgence, un connecteur ITSM externe, l’envoi de la réponse et le transfert automatique des escalades dépassent le périmètre implémenté. L’interface et l’API constituent l’outil de tickets du projet. Le dossier de lancement précise la répartition du binôme et les preuves de remise attendues. [Dossier de lancement](DOSSIER-LANCEMENT.md)

### Matrice de priorité

| Impact | Urgence faible | Urgence normale | Urgence critique |
| --- | --- | --- | --- |
| Individuel | P4 | P4 | P3 |
| Équipe | P4 | P3 | P2 |
| Organisation | P3 | P2 | P1 |

## Architecture et API

```mermaid
flowchart LR
    UI[Streamlit] --> API[FastAPI]
    API --> Agent[Qualification TicketAssist]
    Agent --> ML[TF-IDF et régression logistique]
    Agent --> Rules[Priorité, équipe et réponse]
    API --> DB[(SQLite)]
```

| Emplacement | Rôle |
| --- | --- |
| [`ui/`](ui) | Interface Streamlit et client HTTP |
| [`api/`](api) | Authentification, contrats Pydantic et routes FastAPI |
| [`ticket_agent/`](ticket_agent) | Classification, règles métier, persistance et CLI |
| [`data/`](data) et [`src/`](src) | Corpus, entraînement et évaluation |
| [`tests/`](tests) | Tests de l’API, du modèle, du stockage, de la CLI et de l’interface |

Dans Swagger, utiliser **Authorize** pour renseigner l’en-tête `X-API-Key`.

| Route | Rôle | Résultat |
| --- | --- | --- |
| `GET /health` | Public | État du modèle |
| `POST /v1/tickets/analyze` | Client ou admin | Proposition sans création |
| `POST /v1/tickets` | Client ou admin | Création au statut `A_VALIDER` |
| `GET /v1/tickets` | Client ou admin | Liste avec filtre `statut` et pagination `limit`, `offset` |
| `GET /v1/tickets/{id}` | Client ou admin | Détail et historique |
| `PATCH /v1/tickets/{id}` | Admin | Transition avec contrôle de version |

Pour confirmer un ticket qui vient d’être créé, envoyer par exemple `{"action":"valider","version":0,"categorie":"reseau"}`. Une version dépassée renvoie HTTP 409. Les clés sont partagées par rôle et les utilisateurs du rôle client peuvent consulter la file commune.

## Données et résultats

Le modèle est entraîné sur **160 descriptions simulées**, avec **32 cas simulés de validation**. L’évaluation utilise **40 cas simulés** et **100 tickets réels anonymisés** issus de Zenodo, adaptés en français et annotés selon les catégories du projet. Les 100 tickets réels sont réservés à l’évaluation et leurs annotations locales restent à relire.

| Indicateur au seuil 0,45 | Test simulé | Tickets réels adaptés |
| --- | ---: | ---: |
| Exactitude avant abstention | 39/40 · 97,5 % | 52/100 · 52 % |
| Propositions émises | 39/40 | 38/100 |
| Exactitude parmi les propositions | 38/39 · 97,4 % | 24/38 · 63,2 % |

L’écart entre les deux jeux et les 62 abstentions sur les tickets réels justifient la validation humaine. Le diagnostic séparé relève aussi quatre demandes hors domaine classées parmi douze demandes simulées. [Provenance et licence du corpus réel](data/reel/README.md) · [Protocole et résultats](docs/evaluation.md) · [Fiche modèle](docs/fiche-modele.md)

```sh
ticket train
ticket evaluate
ticket evaluate --test data/reel/tickets_zenodo.csv --output models/metrics_reel.json
```

## Vérifier le projet

Après l’installation des dépendances de développement et l’activation de l’environnement Python :

```sh
python -m ruff check .
python -m mypy ticket_agent api ui src scripts
python -m pytest -q --cov=ticket_agent --cov=api --cov=ui.client --cov-fail-under=85
python -m build
```

La recette locale couvre l’analyse et le cycle du ticket, les rôles, les conflits de version, la persistance et les interactions Streamlit. Le workflow CI cible Python 3.11 et 3.12 et vérifie aussi la construction des distributions et de l’image Docker. [Recette locale](docs/validation-locale.txt) · [Workflow CI](.github/workflows/ci.yml)

Pour GitHub, conserver à la racine les dossiers `.github/` et `.streamlit/` ainsi que `.gitignore` et `.env.example`. Le fichier `.gitignore` exclut les clés, la base, le modèle binaire, l’environnement Python et les distributions locales.

## Équipe et licences

**[Mehdi Benjelloun](https://github.com/mehdibn09)** et **[Oussama Kamil](https://github.com/oussamak05)**. La répartition des livrables et les étapes de remise sont documentées dans le [dossier de lancement](DOSSIER-LANCEMENT.md).

Le code et la documentation sont distribués sous [licence MIT](LICENSE). Le corpus Zenodo adapté conserve sa [licence CC BY 4.0](data/reel/README.md).
