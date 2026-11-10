"""Crée les labels, milestones et issues du TP dans le dépôt GitHub de l'équipe.

Prérequis : GitHub CLI installé et connecté (gh auth login).
Usage :
    python outils/initialiser_github.py --repo mon-organisation/gestion-notes
    python outils/initialiser_github.py --repo mon-organisation/gestion-notes --essai
L'option --essai affiche les commandes sans rien créer.
Une seule personne de l'équipe lance ce script, une seule fois.
"""
import argparse
import json
import shlex
import subprocess
import sys
from pathlib import Path

DONNEES = json.loads((Path(__file__).with_name("issues.json")).read_text(encoding="utf-8"))


def lancer(cmd, essai, tolerer_echec=False):
    print("$ " + " ".join(shlex.quote(c) for c in cmd))
    if essai:
        return True
    r = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if r.returncode != 0:
        print(r.stderr.strip(), file=sys.stderr)
        if not tolerer_echec:
            sys.exit(r.returncode)
    return r.returncode == 0


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--repo", required=True, help="organisation/depot")
    p.add_argument("--essai", action="store_true", help="afficher les commandes sans les exécuter")
    a = p.parse_args()

    for lab in DONNEES["labels"]:
        cmd = ["gh", "label", "create", lab["nom"], "--color", lab["couleur"]]
        cmd += ["--description", lab["description"], "--force", "--repo", a.repo]
        lancer(cmd, a.essai)
    for m in DONNEES["milestones"]:
        # un milestone déjà existant renvoie une erreur 422 : on la tolère
        cmd = ["gh", "api", f"repos/{a.repo}/milestones", "--method", "POST", "--silent"]
        cmd += ["-f", f"title={m['titre']}", "-f", f"description={m['description']}"]
        lancer(cmd, a.essai, tolerer_echec=True)
    for i in DONNEES["issues"]:
        cmd = ["gh", "issue", "create", "--repo", a.repo, "--title", i["titre"]]
        cmd += ["--body", i["corps"]]
        for lab in i["labels"]:
            cmd += ["--label", lab]
        if i["milestone"]:
            cmd += ["--milestone", i["milestone"]]
        lancer(cmd, a.essai)
    n_lab, n_mil, n_iss = (len(DONNEES[k]) for k in ("labels", "milestones", "issues"))
    print(f"Terminé : {n_lab} labels, {n_mil} milestones, {n_iss} issues.")


if __name__ == "__main__":
    main()
