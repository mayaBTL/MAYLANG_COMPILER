MAYLANG COMPILER

Projet de Compilation – Licence 3

1. Présentation du projet

MAYLANG COMPILER est un mini-compilateur développé en Python dans le cadre du module Compilation (L3).

Il permet d'analyser des programmes écrits dans un langage simplifié appelé MAYLANG et de détecter différentes catégories d'erreurs.

2. Objectifs

- Concevoir un langage de programmation simplifié.
- Réaliser l'analyse lexicale.
- Réaliser l'analyse syntaxique.
- Réaliser l'analyse sémantique.
- Détecter les erreurs dans les programmes.
- Construire une table des symboles.
- Développer une interface graphique interactive.

3. Technologies utilisées

- Python 3
- Tkinter
- Regular Expressions (Regex)
- Visual Studio Code

4. Structure du projet

MAYLANG/
│
├── lexer.py
├── parser.py
├── semantic.py
├── gui.py
└── README.md

5. Fonctionnalités

Analyse lexicale

- Reconnaissance des mots-clés.
- Reconnaissance des identificateurs.
- Reconnaissance des nombres et chaînes de caractères.
- Reconnaissance des opérateurs et séparateurs.
- Détection des erreurs lexicales.

Analyse syntaxique

- Déclarations des variables.
- Affectations.
- Expressions arithmétiques.
- Conditions IF / ELSE.
- Boucles WHILE.
- Instructions PRINT et INPUT.
- Détection des erreurs syntaxiques.

Analyse sémantique

- Vérification des variables déclarées.
- Détection des doubles déclarations.
- Vérification de la compatibilité des types.
- Détection des opérations invalides.

Interface graphique

- Éditeur de code source.
- Bouton ANALYZE PROGRAM.
- Bouton CLEAR.
- Bouton LOAD EXAMPLE.
- Affichage des tokens.
- Affichage des résultats syntaxiques et sémantiques.
- Table des symboles.
- Panneau des erreurs.

6. Types de données

Type| Description
int| Entier
float| Nombre réel
string| Chaîne de caractères
bool| Valeur booléenne

7. Installation et exécution

Prérequis

Installer Python 3 sur votre ordinateur.

Tkinter est généralement inclus dans les distributions Python pour Windows.

Lancement du projet

Ouvrir le terminal dans le dossier MAYLANG et exécuter :

python gui.py

L'interface graphique du compilateur s'ouvrira.

8. Exemple de programme MAYLANG

int age = 20;
float price = 15.5;
string name = "Sara";
bool active = true;

int result = age + 5;

if (age > 18) {
    print(name);
} else {
    print("Minor");
}

while (age < 25) {
    age = age + 1;
}

9. Tests

Plusieurs tests sont réalisés pour vérifier :

- Les programmes corrects.
- Les erreurs lexicales.
- Les erreurs syntaxiques.
- Les erreurs sémantiques.
- Les déclarations et affectations.
- Les conditions et les boucles.

Les résultats sont vérifiés à travers l'interface graphique.

10. Auteurs

Projet réalisé dans le cadre du module Compilation – Licence 3.

11. Conclusion

MAYLANG COMPILER est un projet pédagogique qui permet de mettre en pratique les concepts fondamentaux de la compilation à travers le développement d'un mini-compilateur et d'une interface graphique interactive.