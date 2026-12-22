#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Séance 3 / "Si vous vous ennuyez..." - Mires 2D générées avec meshgrid
Notions : Meshgrid and matrix calculation

CORRECTION COMMENTÉE À DESTINATION DE L'ENCADRANT.
Exercice bonus, à proposer aux étudiants ayant terminé les exercices 1 à 3
en avance. Chaque fonction est indépendante : vous pouvez n'en distribuer
que certaines selon le temps restant.

Toutes les fonctions partagent le même principe : construire une grille de
coordonnées avec np.meshgrid (généralement centrée en 0 pour simplifier les
formules), puis appliquer une fonction mathématique à cette grille.
"""

import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Les figures sont enregistrées dans le dossier figures/ situé à côté de ce script.
FIG_DIR = Path(__file__).resolve().parent / "figures"
FIG_DIR.mkdir(exist_ok=True)


def _grille_centree(M: int, N: int) -> tuple[np.ndarray, np.ndarray]:
    """
    Fonction utilitaire (non demandée explicitement dans le sujet, mais
    factorise du code commun à plusieurs mires) : renvoie une grille de
    coordonnées X, Y de taille (N, M), centrée sur le milieu de l'image
    (utile pour toutes les figures à symétrie centrale : disque, anneaux,
    mire radiale, gaussienne, spirale, étoile).
    """
    x = np.arange(M) - M / 2
    y = np.arange(N) - N / 2
    return np.meshgrid(x, y)


def disque(M: int, N: int, rayon: float) -> np.ndarray:
    """Image binaire valant 1 à l'intérieur d'un disque de rayon `rayon`
    centré sur l'image, 0 à l'extérieur."""
    X, Y = _grille_centree(M, N)
    R = np.sqrt(X**2 + Y**2)
    return (R <= rayon).astype(float)


def anneaux(M: int, N: int, periode: float) -> np.ndarray:
    """Anneaux concentriques, motif sinusoïdal en fonction du rayon
    (équivalent 2D à symétrie circulaire d'une sinusoïde 1D)."""
    X, Y = _grille_centree(M, N)
    R = np.sqrt(X**2 + Y**2)
    return np.cos(2 * np.pi * R / periode)


def damier(M: int, N: int, taille_case: int) -> np.ndarray:
    """Damier (échiquier) de cases carrées de côté `taille_case` pixels.
    Astuce : (x // taille_case + y // taille_case) est pair sur une case,
    impair sur l'autre -> alternance via un modulo 2."""
    X, Y = np.meshgrid(np.arange(M), np.arange(N))
    return ((X // taille_case + Y // taille_case) % 2).astype(float)


def mire_radiale_rectangulaire(M: int, N: int, nb_secteurs: int) -> np.ndarray:
    """Mire radiale « en créneaux » : secteurs angulaires alternant deux
    valeurs (0/1), comme les mires USAF utilisées en optique pour tester
    la résolution d'un système d'imagerie."""
    X, Y = _grille_centree(M, N)
    theta = np.arctan2(Y, X)  # angle en radians, dans [-pi, pi]
    # On découpe le cercle complet (2*pi) en nb_secteurs tranches, et on
    # alterne 0/1 selon la parité du numéro de tranche.
    secteur = np.floor((theta + np.pi) / (2 * np.pi) * nb_secteurs)
    return (secteur % 2).astype(float)


def mire_radiale_sinusoidale(M: int, N: int, nb_periodes: int) -> np.ndarray:
    """Variante « continue » de la mire radiale : sinusoïde en fonction de
    l'angle plutôt qu'un motif en créneaux."""
    X, Y = _grille_centree(M, N)
    theta = np.arctan2(Y, X)
    return np.cos(nb_periodes * theta)


def gaussienne_2d(M: int, N: int, sigma: float) -> np.ndarray:
    """Gaussienne 2D centrée, d'écart-type sigma (même formule que la
    gaussienne 1D, appliquée au rayon R = sqrt(x^2 + y^2))."""
    X, Y = _grille_centree(M, N)
    R2 = X**2 + Y**2
    return np.exp(-R2 / (2 * sigma**2))


def spirale(M: int, N: int, nb_branches: int, pas_radial: float) -> np.ndarray:
    """Spirale : motif sinusoïdal dont la phase dépend à la fois de l'angle
    (nb_branches) et du rayon (pas_radial), ce qui « tord » les anneaux
    en spirale."""
    X, Y = _grille_centree(M, N)
    R = np.sqrt(X**2 + Y**2)
    theta = np.arctan2(Y, X)
    return np.cos(nb_branches * theta - 2 * np.pi * R / pas_radial)


def etoile(M: int, N: int, nb_branches: int, rayon_moyen: float, amplitude: float) -> np.ndarray:
    """Étoile à nb_branches branches : le rayon du bord de la figure varie
    périodiquement avec l'angle (comme un engrenage), on colorie en 1
    l'intérieur de ce contour, 0 à l'extérieur."""
    X, Y = _grille_centree(M, N)
    R = np.sqrt(X**2 + Y**2)
    theta = np.arctan2(Y, X)
    rayon_contour = rayon_moyen + amplitude * np.cos(nb_branches * theta)
    return (R <= rayon_contour).astype(float)


# =============================================================================
# Affichage groupé de toutes les mires (pratique pour une démonstration
# rapide en séance, ou pour vérifier visuellement chaque fonction d'un coup).
# =============================================================================
if __name__ == "__main__":
    M, N = 200, 200  # images carrées pour simplifier la comparaison visuelle

    figures = {
        "Disque": disque(M, N, rayon=60),
        "Anneaux": anneaux(M, N, periode=15),
        "Damier": damier(M, N, taille_case=20),
        "Mire radiale rectangulaire": mire_radiale_rectangulaire(M, N, nb_secteurs=16),
        "Mire radiale sinusoïdale": mire_radiale_sinusoidale(M, N, nb_periodes=8),
        "Gaussienne 2D": gaussienne_2d(M, N, sigma=30),
        "Spirale": spirale(M, N, nb_branches=4, pas_radial=25),
        "Étoile": etoile(M, N, nb_branches=5, rayon_moyen=60, amplitude=25),
    }

    fig, axes = plt.subplots(2, 4, figsize=(16, 8))
    for ax, (titre, image) in zip(axes.ravel(), figures.items()):
        ax.imshow(image, cmap="gray", origin="lower")
        ax.set_title(titre, fontsize=10)
        ax.axis("off")
    plt.tight_layout()
    plt.savefig(FIG_DIR / "ex4_bonus_toutes_les_mires.png", dpi=100)
    plt.show()

# -----------------------------------------------------------------------
# POINTS DE VIGILANCE POUR L'ENCADRANT
# -----------------------------------------------------------------------
# - Cet exercice bonus est volontairement ouvert : il n'y a pas UNE seule
#   bonne formule pour chaque figure (par exemple la spirale ou l'étoile
#   acceptent plusieurs définitions mathématiques raisonnables). Valoriser
#   toute solution qui produit visuellement la figure demandée, même si la
#   formule diffère de celle proposée ici.
# - np.arctan2(Y, X) (et non np.arctan(Y/X)) est important : arctan2 gère
#   correctement les 4 cadrans et le cas X=0, contrairement à arctan(Y/X)
#   qui provoquerait une division par zéro et ne distinguerait pas les
#   angles à 180° l'un de l'autre.
# - Les fonctions à symétrie centrale (disque, anneaux, mires radiales,
#   gaussienne, spirale, étoile) utilisent toutes une grille centrée en 0
#   (voir _grille_centree) : c'est le point commun le plus important à
#   faire ressortir, plutôt que de considérer chaque figure comme un
#   problème totalement nouveau.
# - Le damier est la seule figure de ce fichier qui n'a PAS besoin d'une
#   grille centrée (elle est définie par des coordonnées de pixels bruts,
#   pas par une distance au centre) : bon exemple pour illustrer que le
#   choix de la grille dépend de la nature géométrique du motif recherché.
#
# QUESTIONS À POSER
# -----------------------------------------------------------------------
# - Pourquoi utiliser arctan2(Y, X) plutôt que arctan(Y/X) ?
# - Comment transformer la mire radiale rectangulaire en mire radiale
#   sinusoïdale, et inversement ? Que change-t-on dans la formule ?
# - Comment feriez-vous pour donner à l'étoile un contour plus "pointu"
#   (moins arrondi) sans changer le nombre de branches ?
