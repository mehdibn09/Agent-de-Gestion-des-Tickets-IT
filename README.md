<<<<<<< HEAD
# TicketAssist — Agent de gestion des tickets IT

Qualification automatique, priorité explicable, orientation vers les équipes et suivi des tickets avec validation humaine.

**Binôme : Mehdi Benjelloun ([mehdibn09](https://github.com/mehdibn09)) et Oussama Kamil ([oussamak05](https://github.com/oussamak05)). Version 1.0.0.**

## Présentation

Un service support reçoit des demandes en texte libre. TicketAssist analyse la description, propose une catégorie et une équipe, calcule la priorité selon l’impact et l’urgence, puis prépare une réponse initiale contrôlée. Chaque ticket est enregistré en attente de validation ; un opérateur administrateur confirme sa catégorie avant sa prise en charge.

Le projet suit la démarche technique de l’exemple RAG fourni dans le cours : paquet installable, logique métier indépendante de HTTP, API FastAPI, client Streamlit, données, évaluation, tests, CI et essai d’une roue hors du dépôt. Le code et le corpus sont propres au sujet des tickets. Aucun composant RAG ou LLM n’est nécessaire pour ce périmètre.

## Fonctionnalités réalisées

| Fonction | Comportement |
| --- | --- |
| Classification | Quatre catégories : réseau, matériel, logiciel, accès ; score et abstention si texte hors vocabulaire ou confiance sous 0,45 |
| Priorité | Matrice explicite impact × urgence ; P1 est le niveau le plus élevé |
| Affectation | Équipe proposée par catégorie ; Support N1 en cas d’abstention |
| Réponse initiale | Messages contrôlés demandant les informations utiles, sans exécution de commandes |
| Validation humaine | Tout ticket commence en A_VALIDER ; validation réservée à la clé administrateur |
| Suivi | Liste paginée, filtre de statut, détail, résolution, réouverture et historique SQLite |
| Concurrence | Version attendue à chaque modification ; HTTP 409 si le ticket a déjà changé |
| Contrôle d’accès | Clés client/admin distinctes ; toutes les routes métier sont protégées |
| Explicabilité | Contributions TF-IDF au logit de la classe proposée |

L’agent ne répare pas automatiquement les équipements. Le compte rendu de résolution est renseigné par l’opérateur ; il ne constitue pas une vérification technique indépendante.

## Architecture

```mermaid
flowchart TD
    UI["Interface Streamlit"] --> API["FastAPI : clé et validation"]
    API --> AG["Orchestrateur TicketAssist"]
    AG --> ML["Classification TF-IDF et LogReg"]
    AG --> R["Priorité, équipe et réponse"]
    ML --> H["Revue humaine"]
    R --> H
    H --> DB[("SQLite : tickets et événements")]
    DB --> API
    API --> UI
```

| Couche | Dossier | Responsabilité |
| --- | --- | --- |
| Données | `data/` | CSV simulés séparés en entraînement, validation, test et hors domaine |
| Scripts | `src/` | Entraînement, évaluation, mesure des limites, courbe d’abstention |
| Paquet | `ticket_agent/` | Classification, règles, orchestration, SQLite, configuration et CLI |
| Service | `api/` | Contrats Pydantic, authentification et routes `/v1/tickets` |
| Interface | `ui/` | Client HTTP et page ; aucun chargement du modèle ou de SQLite |
| Qualité | `tests/`, `.github/` | Tests, Ruff, mypy, packaging et intégration continue |

## Installation rapide sous Windows

Prérequis : **Python 3.11 ou 3.12**, avec le lanceur `py`. Extraire le projet et ouvrir CMD dans le dossier contenant `pyproject.toml`.
=======
# TicketAssist · Agent de gestion des tickets IT

TicketAssist aide un service support à qualifier ses demandes. À partir de la description, il propose une catégorie, une équipe et une première réponse. Il calcule la priorité à partir de l’impact et de l’urgence saisis. Un administrateur confirme l’affectation et suit le traitement dans l’interface.

**Projet n° 10 · Support et ITSM · Mehdi Benjelloun et Oussama Kamil · Licence MIT**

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
>>>>>>> 8192092 (added new file)

```cmd
scripts\setup.bat
scripts\lancer_web.bat
```

<<<<<<< HEAD
Le setup crée `.venv`, installe l’application et les outils de développement, génère `.env` si absent, entraîne le modèle de démonstration et calcule ses métriques. Il ne supprime pas un environnement existant ; un Python incompatible est refusé. Les scripts Windows sont fournis ; la validation d’exécution locale de cette livraison utilise Linux/Python 3.12.

L’API et l’interface restent ouvertes dans deux processus séparés. L’interface charge la clé client depuis le `.env` local. Pour valider ou changer un statut, remplacer la clé dans la barre latérale par la clé admin copiée depuis ce fichier. Ne pas communiquer la clé admin aux demandeurs.

- Interface : <http://localhost:8501>
- Documentation API : <http://127.0.0.1:8000/docs>
- Santé publique : <http://127.0.0.1:8000/health>

### Installation manuelle

```cmd
py -3.11 -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt -r requirements-dev.txt
ticket config
ticket train
ticket evaluate
ticket serve
```

Dans un second terminal, activer le même environnement puis lancer `ticket ui`. Si `.env` existe déjà, `ticket config` le conserve : renseigner manuellement ses deux variables de clé à partir de `.env.example`.

Linux/macOS : `bash scripts/setup.sh`, puis `bash scripts/lancer_web.sh`. En mode manuel : `python3.11 -m venv .venv`, `source .venv/bin/activate`, puis les mêmes commandes Python et `ticket`.

## Utilisation

1. Saisir un titre, une description, l’impact et l’urgence.
2. Cliquer sur **Analyser** pour consulter la proposition sans l’enregistrer, ou **Créer pour validation humaine**.
3. Ouvrir le ticket dans **Suivi et validation** avec son identifiant.
4. Avec une clé admin, choisir explicitement la catégorie et valider.
5. Démarrer le traitement, renseigner une résolution et, si nécessaire, rouvrir le ticket.
=======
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
>>>>>>> 8192092 (added new file)

```mermaid
stateDiagram-v2
    [*] --> A_VALIDER
<<<<<<< HEAD
    A_VALIDER --> NOUVEAU : valider + catégorie
    NOUVEAU --> EN_COURS : démarrer
    EN_COURS --> RESOLU : résoudre + compte rendu
    RESOLU --> EN_COURS : rouvrir
```

=======
    A_VALIDER --> NOUVEAU : confirmer la catégorie
    NOUVEAU --> EN_COURS : démarrer
    EN_COURS --> RESOLU : renseigner la résolution
    RESOLU --> EN_COURS : rouvrir
```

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

>>>>>>> 8192092 (added new file)
### Matrice de priorité

| Impact | Urgence faible | Urgence normale | Urgence critique |
| --- | --- | --- | --- |
| Individuel | P4 | P4 | P3 |
| Équipe | P4 | P3 | P2 |
| Organisation | P3 | P2 | P1 |

<<<<<<< HEAD
Les tickets P1 sont signalés pour escalade. Le sentiment du texte n’intervient pas dans cette matrice. Aucune catégorie proposée n’est automatiquement validée, même avec un score élevé.

## API

Dans Swagger `/docs`, utiliser **Authorize** pour saisir une clé, puis appeler les routes.

| Route | Accès | Résultat |
| --- | --- | --- |
| `GET /health`, `GET /v1/health` | Public | Disponibilité du modèle |
| `POST /v1/tickets/analyze` | Client ou admin | Analyse sans écriture |
| `POST /v1/tickets` | Client ou admin | Création A_VALIDER, HTTP 201 |
| `GET /v1/tickets` | Client ou admin | Liste paginée, filtre `statut`, `limit`, `offset` |
| `GET /v1/tickets/{id}` | Client ou admin | Ticket et historique |
| `PATCH /v1/tickets/{id}` | Admin | Transition avec contrôle de version |

Exemple de corps de création :

```json
{
  "titre": "Connexion Wi-Fi indisponible",
  "description": "Le réseau wifi ne permet plus la connexion Internet sur mon poste.",
  "impact": "individuel",
  "urgence": "normale"
}
```

Validation administrative : `{"action":"valider","version":0,"categorie":"reseau"}`. Autres actions : `demarrer`, `resoudre` avec `resolution`, et `reouvrir`. La version doit être celle renvoyée par le dernier GET.

Erreurs : 401 clé absente/invalide ; 403 rôle insuffisant ; 404 ticket absent ; 409 version dépassée ; 422 contrat ou transition invalide ; 503 modèle/clés indisponibles ; 500 erreur interne masquée. Il n’existe pas de route historique publique `/predict` contournant ces contrôles.

## Données et mesures

Les données jointes sont **entièrement simulées**, rédigées pour la démonstration : **160 tickets d’entraînement, 32 de validation, 40 de test et 12 demandes hors domaine**. Les familles de formulation et les descriptions sont séparées entre jeux ; les variantes d’un même motif restent à l’entraînement. Les étiquettes sont proposées, sans validation par un service support réel.

| Mesure sur le test simulé | Valeur |
| --- | --- |
| F1 macro, catégorie la plus probable | 0.975 |
| Exactitude brute | 97.5% |
| Couverture au seuil 0,45 | 97.5% |
| Exactitude parmi les cas acceptés | 97.4% |

Source des chiffres : [`models/metrics.json`](models/metrics.json), recalculé par `ticket evaluate`. Les mesures du modèle de sentiment précédent et celles du projet RAG ne sont pas reprises. Ce petit test construit avec les mêmes conventions linguistiques peut être optimiste ; il ne valide pas un usage en entreprise. Le diagnostic hors domaine et la liste des erreurs sont disponibles dans `models/diagnostic.json`.

**Le critère pédagogique exigeant des tickets réels reste à satisfaire** par un export autorisé et anonymisé, ou une dérogation de l’enseignant. L’application est fonctionnelle avec le corpus de démonstration sans téléchargement, LLM ou service payant.

```cmd
ticket analyze "Mon compte utilisateur est verrouillé."
ticket explain "Le réseau wifi ne donne plus de connexion Internet."
python src/courbe_seuil.py
python src/mesurer.py
```

La courbe de seuil utilise uniquement la validation. Le jeu de test ne doit pas servir au réglage. Voir [données et import d’un corpus réel](data/README.md).

## Tests et qualité

```cmd
python -m pytest -q --cov=ticket_agent --cov=api --cov=ui.client --cov-report=term-missing --cov-fail-under=85
python -m ruff check .
python -m mypy ticket_agent api ui src scripts
```

Les tests couvrent notamment les clés et rôles, les erreurs HTTP, l’abstention, la matrice métier, les transitions, les écritures atomiques, les modifications concurrentes, la persistance et les interactions Streamlit via une API en mémoire. Les résultats exacts de cette livraison sont dans [`docs/validation-locale.txt`](docs/validation-locale.txt).

La CI fournie cible Python 3.11 et 3.12, entraîne et évalue le modèle, teste le projet, construit les distributions et essaie la roue hors du dépôt. Un second job construit Docker. Une réussite locale ne prouve pas que les jobs GitHub ont déjà tourné.

## Docker

Créer d’abord `.env` avec les deux clés, puis :

```sh
docker compose up --build
```

Le modèle de démonstration est entraîné pendant la construction. Les tickets sont conservés dans le volume SQLite `tickets`. Les ports sont publiés uniquement sur `127.0.0.1`. La page Docker ne reçoit pas la clé admin automatiquement : renseigner la clé souhaitée dans la barre latérale. Docker n’étant pas disponible dans l’environnement de préparation, le démarrage des conteneurs reste à confirmer ; le workflow inclut son contrôle.

## Paquet installable

```cmd
python -m build
```

La roue contient `ticket_agent`, `api` et `ui`. Le modèle, la base de tickets et les données ne sont pas embarqués. Pour une roue installée ailleurs, définir `TICKET_MODEL` vers un modèle reconstruit avec les mêmes dépendances, et `TICKET_DB` vers un fichier accessible en écriture. Le paquet source contient les CSV de démonstration et les scripts pour reconstruire le modèle.

## Équipe, documentation et périmètre

| Membre | Répartition de référence |
| --- | --- |
| Mehdi Benjelloun | Cadrage, API, interface et documentation |
| Oussama Kamil | Données, modèle, règles, persistance et évaluation |

Cette répartition est à confirmer par les contributions effectives ; aucun commit ou visa de relecture individuel n’est inventé.

- [Cadrage](docs/cadrage/agent-tickets.md)
- [Maquettes des parcours](docs/maquettes.md)
- [Évaluation et limites](docs/evaluation.md)
- [Fiche modèle](docs/fiche-modele.md)
- [Compte rendu de livraison](docs/compte-rendu.md)
- [Dossier de lancement](DOSSIER-LANCEMENT.md)
- [Installation et dépannage](LIVRAISON.md)
- [Migration depuis Sentiment-app](MIGRATION.md)
- [Provenance](PROVENANCE.md)
- [Versions](CHANGELOG.md)

Le démonstrateur utilise deux rôles partagés, pas des comptes individuels ni une séparation par demandeur. Les clés client peuvent consulter l’ensemble des tickets. Il ne fournit ni connecteur GLPI/ServiceNow, ni SLA contractuel, ni monitoring des postes, ni réparation autonome. Les données personnelles et les secrets ne doivent pas être introduits dans le dépôt ; `.env`, SQLite et les modèles sont exclus de Git. Ne charger que des modèles joblib de confiance. La licence de diffusion du code et des données reste à choisir par leurs titulaires.
=======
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

**Mehdi Benjelloun** et **Oussama Kamil**. La répartition des livrables et les étapes de remise sont documentées dans le [dossier de lancement](DOSSIER-LANCEMENT.md).

Le code et la documentation sont distribués sous [licence MIT](LICENSE). Le corpus Zenodo adapté conserve sa [licence CC BY 4.0](data/reel/README.md).
>>>>>>> 8192092 (added new file)
