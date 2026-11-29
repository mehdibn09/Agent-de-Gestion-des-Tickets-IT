# Échantillon de tickets de support réels

Leonardo Santiago Benitez Pereira, *Classification of IT Support Tickets*, Zenodo, version 2, 2022. Le corpus publié rassemble 2 229 tickets d’un prestataire de support de la région de Florianópolis, au Brésil. Trois professionnels ont annoté le corpus source. L’auteur a anonymisé les textes avant publication. [Publication et fichiers source](https://doi.org/10.5281/zenodo.7648117)

L’échantillon dérivé est distribué sous [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). L’attribution s’applique aux extraits, y compris aux traductions et reformulations.

## Préparation

- Jointure des fichiers publics `X_test.csv` et `y_test.csv` par `id`. Les empreintes officielles MD5 ont été vérifiées (`02328c4e09a78a41acb22ce17e6e0312` et `2f054c0e3d8cbbbd76adf30d13a7710a`).
- Sélection raisonnée de 100 demandes lisibles, couvrant les quatre catégories locales. Certaines demandes portent sur des usages proches. Les effectifs reflètent la sélection et les catégories proposées pour cette évaluation.
- `id_source` et `categorie_source` conservent la correspondance Zenodo. `extrait_source` retire les préfixes automatiques retenus et remplace quelques noms d’entités, de sites ou de matériel. Les caractères de remplacement présents chez l’éditeur sont conservés.
- `description` contient une traduction ou une reformulation française assistée par IA. Le titre est généré. `categorie` est l’annotation TicketAssist proposée à partir de la demande. La correspondance avec les sept classes d’origine dépend du cas. Par exemple, un accès à une boîte partagée relève d’`acces` tandis que son paramétrage relève de `logiciel`.
- Répartition locale avant relecture par le binôme — accès 31, logiciel 32, matériel 24, réseau 13. Les cas mixtes comme une imprimante réseau peuvent faire l’objet d’un arbitrage lors de la relecture.

## Évaluation

L’échantillon est réservé à l’évaluation externe exploratoire. Le modèle et le seuil ont été établis sur le corpus de démonstration. Les scores portent sur les descriptions adaptées en français et les annotations locales proposées.

```sh
ticket evaluate --test data/reel/tickets_zenodo.csv --output models/metrics_reel.json
```

Le score et le détail des classes sont décrits dans [l’évaluation](../../docs/evaluation.md).
