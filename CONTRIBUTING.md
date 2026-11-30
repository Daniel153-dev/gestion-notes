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

## Workflows GitHub Actions
- `ci.yml` : tests et lint sur chaque pull request.
- `release.yml` : publication automatique à chaque tag `v*`.
- `pages.yml` : déploiement du site à chaque push sur `main`.
