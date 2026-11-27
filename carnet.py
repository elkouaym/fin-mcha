"""Préparer les relances d'un carnet personnel de prêts."""
import argparse
import csv
from collections import defaultdict
from datetime import date
from pathlib import Path


def rapport(fichier, jour):
    relances = defaultdict(list)
    futurs = []
    with fichier.open(encoding='utf-8-sig', newline='') as source:
        lecteur = csv.reader(source, strict=True)
        if next(lecteur, []) != ['objet', 'personne', 'echeance', 'rendu']:
            raise ValueError('Colonnes attendues : objet,personne,echeance,rendu')
        for ligne in lecteur:
            if not ligne:
                continue
            try:
                objet, personne, fin, rendu = (champ.strip() for champ in ligne)
                if not objet or not personne:
                    raise ValueError('objet ou personne vide')
                echeance = date.fromisoformat(fin)
                if rendu:
                    date.fromisoformat(rendu)
                    continue
            except ValueError as erreur:
                raise ValueError(f'Ligne {lecteur.line_num} : {erreur}') from erreur
            retard = (jour - echeance).days
            if retard < 0:
                futurs.append((echeance, personne, objet))
            else:
                etat = 'aujourd’hui' if retard == 0 else f'{retard} j de retard'
                relances[personne].append((echeance, f'{objet} ({etat})'))
    for personne in sorted(relances):
        objets = ', '.join(texte for _, texte in sorted(relances[personne]))
        print(f'{personne} | {objets}')
    if not relances:
        print('Aucune relance à préparer.')
    for echeance, personne, objet in sorted(futurs):
        print(f'À venir | {echeance} | {personne} | {objet}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('carnet', type=Path)
    parser.add_argument('--jour', type=date.fromisoformat, default=date.today())
    args = parser.parse_args()
    try:
        rapport(args.carnet, args.jour)
    except (OSError, ValueError, csv.Error) as erreur:
        parser.exit(2, f'Carnet illisible : {erreur}\n')


if __name__ == '__main__':
    main()
