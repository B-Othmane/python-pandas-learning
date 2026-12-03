# Parcours d’apprentissage de Python, NumPy et pandas

[English](README.md) | **Français**

Ce dépôt rassemble les travaux pratiques d’**Othmane Bouhddar** en traitement de données avec Python. Commencez par le pipeline de données de vente pour le nettoyage et la validation des relations, puis essayez l’analyseur de résultats scolaires pour les statistiques descriptives avec NumPy. Les leçons et les exercices retracent la progression vers ces deux projets.

## Lancer la démonstration du pipeline

Le pipeline a été testé avec Python 3.13. Exécutez ces commandes depuis la racine du dépôt.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python retail_pipeline/run_demo.py
```

La démonstration utilise cinq tables fictives de clients, produits, commandes, articles commandés et paiements. Chaque exécution crée son propre dossier sous `demo_output/`. Le pipeline normalise les colonnes, supprime les doublons exacts, isole les identifiants en conflit, vérifie les clés primaires et étrangères et assemble les tables validées au niveau de la **ligne de commande**. Les paiements restent dans une table séparée, car une commande peut avoir plusieurs paiements.

| Sortie | Contenu |
| --- | --- |
| `analytics.csv` | Une ligne par article accepté, avec chiffre d’affaires, marge brute en valeur et écarts entre prix de vente et prix catalogue |
| `quality_summary.json` | Nombre de lignes dans la table finale et décompte par type de rejet |
| `rejected_data/` | Lignes sans identifiant obligatoire et groupes d’identifiants en conflit |
| `rejected/relationships/` | Lignes avec des clés étrangères invalides, accompagnées des motifs de rejet |
| `trusted_data/` | Tables relationnelles validées, dont les paiements |

L’article `I005` est rejeté, car le produit `P099` est absent de la table des produits validés. La commande `O001` comporte deux paiements acceptés, et chacune de ses deux lignes apparaît une seule fois dans l’export analytique.

Une exécution par défaut produit **3 lignes analytiques**, **4 lignes rejetées pour identifiant manquant**, **2 lignes en conflit** et **6 rejets liés à des relations invalides** dans les tables d’entrée.

Ajoutez `--interactive` pour examiner les conflits dans le terminal. Pour le client fictif `C003`, deux villes différentes sont indiquées. Choisissez `Rabat` ou `Fes` pour voir comment la résolution du conflit permet d’intégrer la commande et sa ligne aux tables validées. Par défaut, les deux versions sont isolées pour examen.

Cette version réunit les scripts de traitement d’origine derrière une seule commande et corrige le calcul des indicateurs dérivés. Les données de démonstration sont fictives.

Pour relancer le pipeline sur le [jeu RetailPulse synthétique complet](retail_pipeline/data/), exécutez `python retail_pipeline/run_demo.py --data-dir retail_pipeline/data`. La [note de provenance](retail_pipeline/data/SOURCE_NOTE.md) précise les champs et les problèmes de qualité introduits dans les données.

## Lancer l’analyseur de résultats scolaires

Après avoir installé les dépendances ci-dessus, initialisez les données fictives et ouvrez l’application dans le terminal.

```bash
python student_analyzer/setup_demo.py
python student_analyzer/app.py
```

L’analyseur calcule les moyennes pondérées, les classements, les percentiles, les scores z et les corrélations. Il repère également les valeurs atypiques par écart interquartile et signale les données manquantes. L’exemple contient six étudiants fictifs et deux notes manquantes. Dans le menu, choisissez **Dataset Overview**, puis **Export Analysis Report** pour générer un CSV dans `student_analyzer/exports/`. L’initialisation de la démo exige un dossier de données vierge pour préserver les données existantes.

## Exercices et leçons

- [practice/python/](practice/python/) contient les bases de Python, les classes et de petits exercices en ligne de commande.
- [practice/numpy/](practice/numpy/) couvre les tableaux, la diffusion (broadcasting), le filtrage, les valeurs manquantes et les statistiques descriptives.
- [lessons/](lessons/) et [exercices/](exercices/) regroupent les leçons pandas et les travaux pratiques sur plusieurs tables.
- [matplotlib/](matplotlib/) contient les scripts de visualisation, exécutables avec les dépendances ci-dessus.

Les exercices qui lisent un fichier fournissent leurs données dans le même dossier. Pour les chemins relatifs, lancez le script depuis son dossier. Par exemple, exécutez `cd exercices/Exercice5`, puis `python main.py`.

- Les mesures de manchots proviennent de [Palmer Penguins](https://allisonhorst.github.io/palmerpenguins/), sous licence CC0. La leçon sur le filtrage de produits utilise un petit exemple fictif.
- L’exercice 4 fournit des données de streaming synthétiques et leur [note de provenance](exercices/Exercice4/DATA_SOURCE.md).
- L’exercice 5 conserve les tables de livres et commandes et remplace les noms des clients par des libellés. La table des clients omet les adresses électroniques et les numéros de téléphone.
- L’exercice 6 utilise un classeur de livraisons fictives avec les colonnes nécessaires au script.
- Pour l’exercice 7, lancez `clean_products.py`, `clean_stores.py` et `clean_transactions.py` avant `combine.py` et `main.py`.
