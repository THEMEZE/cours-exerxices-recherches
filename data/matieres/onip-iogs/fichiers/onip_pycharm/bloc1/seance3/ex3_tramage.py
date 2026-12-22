#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Séance 3 / Exercice 3 - Génération de matrices 2D - Tramage
Notions : Functions | Numpy Basics - Using Vectors | Meshgrid and matrix
          calculation | FFT2D

CORRECTION COMMENTÉE À DESTINATION DE L'ENCADRANT.
"""

import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Les figures sont enregistrées dans le dossier figures/ situé à côté de ce script.
FIG_DIR = Path(__file__).resolve().parent / "figures"
FIG_DIR.mkdir(exist_ok=True)


# =============================================================================
# Question 1 : Fonction qui génère une trame 2D sinusoïdale de taille M par
#              N, de pas spatial 'step', selon un angle 'alpha'.
# =============================================================================
def generate_grating(M: int, N: int, step: float, alpha_deg: float) -> np.ndarray:
    """
    Génère une trame (grating) sinusoïdale 2D orientée.

    Parameters
    ----------
    M : int
        Largeur de la trame (nombre de colonnes), en pixels.
    N : int
        Hauteur de la trame (nombre de lignes), en pixels.
    step : float
        Pas spatial de la sinusoïde, en pixels (distance entre deux
        franges consécutives de même valeur).
    alpha_deg : float
        Angle d'orientation des franges, en degrés, par rapport à
        l'horizontale.

    Returns
    -------
    numpy.ndarray
        Tableau 2D (N lignes, M colonnes) contenant la trame sinusoïdale,
        avec des valeurs entre -1 et 1.
    """
    # Conversion degrés -> radians : np.sin/np.cos travaillent en radians.
    alpha = np.deg2rad(alpha_deg)

    # Grille de coordonnées : X et Y ont pour forme (N, M), cohérent avec la
    # convention "M par N" = largeur x hauteur utilisée dans l'énoncé (voir
    # aussi l'exercice 2).
    x = np.arange(M)
    y = np.arange(N)
    X, Y = np.meshgrid(x, y)

    # Principe : on projette chaque point (x, y) sur la direction définie
    # par l'angle alpha (produit scalaire avec le vecteur directeur
    # (cos(alpha), sin(alpha))), ce qui donne une coordonnée "le long des
    # franges". On applique ensuite un cosinus à cette coordonnée, avec une
    # période spatiale égale à 'step'.
    projection = X * np.cos(alpha) + Y * np.sin(alpha)
    trame = np.cos(2 * np.pi * projection / step)
    return trame


# =============================================================================
# Question 2 : Tester cette fonction : trame de 200 par 100, pas de 10.1,
#              angle de 35°.
# =============================================================================
M, N = 200, 100
step = 10.1
alpha_deg = 35

trame = generate_grating(M, N, step, alpha_deg)
print("Forme de la trame :", trame.shape)  # (100, 200) : N lignes, M colonnes
print("Valeurs min / max :", trame.min(), trame.max())

plt.figure()
plt.imshow(trame, cmap="gray", origin="lower", aspect="auto")
plt.colorbar(label="Amplitude")
plt.xlabel("x (colonnes)")
plt.ylabel("y (lignes)")
plt.title(f"Trame sinusoïdale - pas={step}, angle={alpha_deg}°")
plt.savefig(FIG_DIR / "ex3_q2_trame.png", dpi=100)
plt.show()


# =============================================================================
# Question 3 : Utiliser np.fft.fftshift sur la matrice générée.
# =============================================================================
# Ici, la question demande d'appliquer fftshift DIRECTEMENT sur l'image
# spatiale (pas encore sur une TF !), simplement pour observer ce que fait
# concrètement cette fonction : elle découpe la matrice en 4 quadrants et
# les permute (haut-gauche <-> bas-droite, haut-droite <-> bas-gauche). Sur
# une trame périodique comme celle-ci, l'effet visuel est subtil (le motif
# se prolonge de façon cohérente à la jointure), mais le décalage global du
# motif dans l'image devient visible en comparant avant/après.
trame_shiftee = np.fft.fftshift(trame)

fig, axes = plt.subplots(1, 2, figsize=(10, 4))
axes[0].imshow(trame, cmap="gray", origin="lower", aspect="auto")
axes[0].set_title("Trame originale")
axes[1].imshow(trame_shiftee, cmap="gray", origin="lower", aspect="auto")
axes[1].set_title("Trame après fftshift\n(quadrants permutés)")
plt.tight_layout()
plt.savefig(FIG_DIR / "ex3_q3_fftshift_image.png", dpi=100)
plt.show()

# À FAIRE DIRE AUX ÉTUDIANTS : fftshift() est une opération purement
# géométrique de réarrangement (permutation de blocs), qui ne dépend pas de
# la signification physique du tableau qu'on lui donne : elle fonctionne de
# la même façon qu'on lui passe une image, un spectre de Fourier, ou
# n'importe quel tableau Numpy. Son usage le plus fréquent reste néanmoins
# de recentrer un spectre de Fourier 2D (question 4).


# =============================================================================
# Question 4 : Transformée de Fourier 2D de la trame, et affichage.
# =============================================================================
# np.fft.fft2 calcule la TF discrète 2D (équivalent d'appliquer une TF 1D
# sur chaque ligne, puis une TF 1D sur chaque colonne du résultat). Comme en
# 1D (exercice 1), le résultat "brut" a la fréquence nulle dans les coins,
# pas au centre : on applique fftshift pour recentrer l'affichage.
TF2D = np.fft.fft2(trame)
TF2D_centree = np.fft.fftshift(TF2D)
module_TF2D = np.abs(TF2D_centree)

plt.figure()
# Échelle logarithmique (+1 pour éviter log(0)) : la composante centrale
# (fréquence nulle) est en général bien plus grande que les pics latéraux,
# ce qui écraserait leur visibilité en échelle linéaire.
plt.imshow(np.log1p(module_TF2D), cmap="viridis", origin="lower", aspect="auto")
plt.colorbar(label="log(1 + |TF2D|)")
plt.xlabel("Fréquence spatiale horizontale (indice)")
plt.ylabel("Fréquence spatiale verticale (indice)")
plt.title("Module de la TF 2D de la trame (échelle log)")
plt.savefig(FIG_DIR / "ex3_q4_TF2D.png", dpi=100)
plt.show()

# CE QU'ON DOIT VOIR : deux pics symétriques par rapport au centre (comme en
# 1D), alignés selon la direction PERPENDICULAIRE aux franges (car la trame
# ne varie que dans cette direction). Leur distance au centre est
# inversement proportionnelle au pas spatial 'step' (plus le pas est petit,
# plus les franges sont serrées, plus les pics de la TF2D sont éloignés du
# centre). L'angle des pics par rapport à l'horizontale correspond à
# l'angle alpha choisi.

# -----------------------------------------------------------------------
# POINTS DE VIGILANCE POUR L'ENCADRANT
# -----------------------------------------------------------------------
# - Bien faire vérifier la convention (M, N) = (largeur, hauteur) : une
#   confusion ici inverse simplement les axes de l'image affichée, sans
#   provoquer d'erreur Python, donc le bug peut passer inaperçu si l'on ne
#   compare pas avec l'exemple donné dans le sujet.
# - Le calcul de 'projection' (produit scalaire avec le vecteur directeur)
#   est le cœur mathématique de l'exercice : si des étudiants bloquent,
#   partir du cas alpha=0 (projection = X, franges verticales) et alpha=90
#   (projection = Y, franges horizontales) pour construire l'intuition
#   avant de généraliser à un angle quelconque.
# - np.fft.fft2 attend un tableau 2D : une erreur de shape (tableau 1D
#   fourni par erreur) donne un résultat 1D silencieux, pas une erreur
#   explicite : bien vérifier trame.shape avant d'appeler fft2.
# - log1p(module) est une aide à la visualisation, pas une obligation : le
#   signaler comme un choix de présentation, pas une étape imposée par
#   l'énoncé.
#
# QUESTIONS À POSER
# -----------------------------------------------------------------------
# - Si l'on double le pas spatial 'step', que devient la distance des pics
#   de la TF2D par rapport au centre ? (elle est divisée par 2 : relation
#   inverse fréquence spatiale / période spatiale, écho direct du critère
#   de Nyquist vu en 1D)
# - Pourquoi les pics de la TF2D ne sont-ils pas de simples points mais
#   plutôt des taches un peu étalées ? (taille finie de l'image = fenêtrage,
#   phénomène de fuite spectrale déjà entrevu en 1D à l'exercice 1)
# - Que se passerait-il avec alpha = 0° puis alpha = 90° ? Vérifier que les
#   franges sont bien verticales, puis horizontales, dans ces deux cas.
