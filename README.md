# Fin Mcha

Un carnet local pour retrouver les objets prêtés et regrouper les retours à demander à la même personne.

## Démo

Prérequis : Python 3.8 ou plus récent. Téléchargez puis décompressez le projet et ouvrez un terminal dans son dossier. Lancez la commande suivante avec les données fictives fournies.

```sh
python carnet.py prets.csv --jour 2026-11-27
```

Salma apparaît une seule fois, avec la calculatrice en retard de deux jours et l’adaptateur attendu aujourd’hui. Le manuel de Yanis apparaît dans les retours à venir. Le câble déjà rendu disparaît du suivi. Sans --jour, le programme utilise la date locale de votre ordinateur.

## Tenir son carnet

Copiez prets.csv et ajoutez une ligne par prêt. Conservez les quatre colonnes et les virgules. Pour un retour, inscrivez sa date dans rendu. Utilisez des dates AAAA-MM-JJ et la même orthographe pour chaque personne. Un champ contenant une virgule doit être entouré de guillemets doubles. Les données peuvent être éditées dans un tableur puis enregistrées au format CSV UTF-8. Le rapport décrit les prêts actuellement ouverts. L’option --jour ajuste le calcul du retard. Les relances sont affichées à l’écran pour vous aider à contacter la personne de votre choix.

## Inspirations

[Snipe-IT](https://github.com/grokability/snipe-it) associe les équipements à leurs détenteurs. Sa [version 8.8.4 du 20 novembre 2026](https://github.com/grokability/snipe-it/releases/tag/v8.8.4) documente la dernière prise en charge de PHP 8.2. Licence AGPL-3.0.

[InvenTree](https://github.com/inventree/InvenTree) suit le stock et les mouvements. Sa [version 1.7.4 du 24 novembre 2026](https://github.com/inventree/InvenTree/releases/tag/1.7.4) corrige le contrôle du stock déjà réservé lors d’un transfert. Licence MIT.

Le programme et les exemples de Fin Mcha sont originaux. Ils utilisent uniquement les outils fournis avec Python.
