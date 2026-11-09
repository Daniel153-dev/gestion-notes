"""Statistiques simples sur une liste de notes."""


def ecart(notes):
    """Écart entre la meilleure et la moins bonne note."""
    return max(notes) - min(notes)


def mediane(notes):
    """Valeur du milieu de la liste triée (moyenne des deux du milieu si la taille est paire)."""
    triees = sorted(notes)
    milieu = len(triees) // 2
    if len(triees) % 2:
        return triees[milieu]
    return (triees[milieu - 1] + triees[milieu]) / 2
