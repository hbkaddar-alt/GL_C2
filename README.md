# Projet GL_C2 — P3 Chvátal + P4 Branch and Bound

## 1. Présentation du projet

Ce projet consiste à implémenter et comparer deux approches de résolution d'un problème de couverture des exigences :

- **P3 :** Algorithme glouton de Chvátal.
- **P4 :** Algorithme exact Branch and Bound.

Une interface web développée avec Streamlit permet de saisir les données, d'exécuter les deux algorithmes et de comparer leurs résultats.

## 2. Informations du groupe

- **Groupe :** GL 3

### Membres du groupe

1. Boudjada Afaf
2. Ismail Chemsedhiaa
3. Douha Douaa
4. Chouiref Mohamed Tahar
5. Kaddar Hibat Allah
6. Adem Zahia
7. Mokadem Maria

## 3. Application en ligne

L'application est déployée sur Streamlit Community Cloud :

**Lien :** https://gl-c2-project.streamlit.app/

Elle permet de :
- Choisir un exemple ou saisir des données personnalisées.
- Exécuter l'algorithme de Chvátal (P3).
- Exécuter l'algorithme Branch and Bound (P4).
- Comparer les coûts et les solutions obtenues.
- Consulter les statistiques de l'exécution.

## 4. Technologies utilisées

- **Python :** langage de programmation principal.
- **Streamlit :** création de l'interface web.
- **Pandas :** manipulation et affichage des données expérimentales.
- **Matplotlib :** visualisation graphique des résultats expérimentaux.
- **Git et GitHub :** gestion des versions et collaboration.

## 5. Structure du projet

```text
projet_GL_C2/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── p3_chvatal/
│   ├── chvatal.py
│   ├── generateur.py
│   └── fichiers de tests
│
├── p4_branch_bound/
│   ├── branch_bound.py
│   └── fichiers de tests
│
└── p5_experiments/
    └── experiences.py
```

## 6. Installation (Windows PowerShell)

Depuis le dossier `projet_GL_C2`, installer les dépendances :

```powershell
py -m pip install -r requirements.txt
```

Lancer ensuite l'application :

```powershell
py -m streamlit run app.py
```

Si la commande `py` n'est pas reconnue, installer Python depuis le site officiel et vérifier que l'option **Add Python to PATH** est activée.

## 7. Tests P3

Pour exécuter les tests de l'algorithme de Chvátal :

```powershell
py -m unittest p3_chvatal.test_chvatal -v
```

## 8. Tests P4

Pour exécuter les tests de l'algorithme Branch and Bound :

```powershell
py -m unittest p4_branch_bound.test_branch_bound -v
```

## 9. Expériences P5

Pour lancer les expériences :

```powershell
py p5_experiments/experiences.py
```

Ces expériences permettent d'étudier le comportement et les performances des algorithmes sur différentes instances.

## 10. Gestion des versions

Le projet est hébergé sur GitHub afin de faciliter le suivi des modifications et la collaboration entre les membres du groupe.

Le dépôt est accessible à l'adresse suivante :

https://github.com/hbkaddar-alt/GL_C2