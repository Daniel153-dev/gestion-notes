<<<<<<< HEAD
# Contribuer au projet gestion-notes

## Branches
- `main` : production.
- `develop` : intégration.
- Créer une branche `feature/<numéro>-<sujet>` ou `fix/...` depuis `develop`.

## Commits
Format Conventional Commits : `type(scope): message`.

## Hooks
Activer : `git config core.hooksPath .githooks`.

## Pull request
Viser `develop`, inclure `Closes #<numéro>`, être relu par un autre membre.

## Revue
Pas de commit « wip » ni « correction typo » ; nettoyer avec `git rebase -i develop`.
=======
# Guide de contribution

## Branches

| Branche | Usage |
|---|---|
| `main` | Version de production, taguée (SemVer) |
| `develop` | Branche d'intégration, jamais poussée directement |
| `feature/<num>-<sujet>` | Nouvelle fonctionnalité, créée depuis `develop` |
| `fix/<num>-<sujet>` | Correction de bug, créée depuis `develop` |
| `release/<version>` | Préparation d'une release |
| `hotfix/<version>` | Correctif en production, créé depuis `main` |

## Règles

- **Personne ne pousse directement sur `main` ni `develop`** : tout passe par une pull request.
- Une PR vise `develop` (ou `main` pour un hotfix ou une release).
- Toute PR doit être relue par au moins un autre membre.
- Pas de `git push --force` sur une branche partagée.
- Pas de secret dans le dépôt.

## Format des messages de commit

Conventional Commits :

```
<type>(<scope>): <description>

[corps facultatif]

[footer facultatif]
```

Types : `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`, `ci`.

Exemples :
```
feat(stats): ajout de la moyenne pondérée
fix(classement): correction de l'ordre des ex aequo
docs: mise à jour du README
```

## Pull requests

- Titre clair et descriptif.
- Description avec `Closes #<numéro>` pour lier l'issue.
- Signaler l'utilisation d'IA dans la description si applicable.
- Nettoyer la branche avant la revue : `git rebase -i develop` (pas de commit wip).

## Hooks Git partagés

Les hooks sont dans `.githooks/`. Pour les activer :

```bash
git config core.hooksPath .githooks
```

- `commit-msg` : vérifie le format Conventional Commits.
- `pre-commit` : refuse les fichiers `.env`, clés privées et fichiers > 5 Mo.

La CI refait ces vérifications (contournement possible avec `--no-verify`).

## Mise en place initiale

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```
>>>>>>> origin/main
