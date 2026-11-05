"""Ligne de commande : python -m gestion_notes donnees/exemple.csv"""
import argparse

from .classement import classer
from .lecture import lire_csv
from .notes import mention


def main(argv=None):
    parser = argparse.ArgumentParser(prog="gestion_notes", description="Classement d'une promotion")
    parser.add_argument("fichier", help="fichier CSV de notes (nom;note1;note2;...)")
    args = parser.parse_args(argv)

    lignes = classer(lire_csv(args.fichier))
    for rang, nom, moy in lignes:
        print(f"{rang:>3}  {nom:<12} {moy:6.2f}  {mention(moy)}")


if __name__ == "__main__":
    main()
