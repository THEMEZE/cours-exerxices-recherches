#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Séance 3 / Exercice 2 - Génération de matrices 2D et utilisation d'un meshgrid
Notions : Meshgrid and matrix calculation | Execution Time

CORRECTION COMMENTÉE À DESTINATION DE L'ENCADRANT.
"""

import time
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Les figures sont enregistrées dans le dossier figures/ situé à côté de ce script.
FIG_DIR = Path(__file__).resolve().parent / "figures"
FIG_DIR.mkdir(exist_ok=True)

# Convention utilisée dans tout ce fichier, cohérente avec l'énoncé
# ("largeur 200, hauteur 100") :
#   - largeur = nombre de COLONNES = axe horizontal = x
#   - hauteur = nombre de LIGNES   = axe vertical   = y
# Une matrice de largeur L et hauteur H a donc pour .shape (H, L), et non
# (L, H) : c'est une source de confusion très fréquente, à rappeler.
largeur = 200   # nombre de colonnes (x : 0 à 199)
hauteur = 100   # nombre de lignes   (y : 0 à 99)
periode = 10    # période de la sinusoïde verticale


# =============================================================================
# Question 1 : Générer une matrice à deux dimensions de taille 200 par 100,
#              à l'aide de np.ones().
# =============================================================================
# "200 par 100" reprend la convention largeur x hauteur de l'énoncé : la
# matrice Numpy a donc pour .shape (hauteur, largeur) = (100, 200).
matrice_ones = np.ones((hauteur, largeur))
print("Forme de matrice_ones :", matrice_ones.shape)


# =============================================================================
# Question 2 : Avec une double boucle, générer une matrice 2D (largeur 200,
#              hauteur 100 ; x de 0 à 199 pas 1 ; y de 0 à 99 pas 1) dont les
#              valeurs décrivent une sinusoïde de période 10 dans le sens
#              vertical.
# =============================================================================
# "Sinusoïde de période 10 dans le sens vertical" : la valeur ne dépend que
# de y (la coordonnée verticale / le numéro de ligne), pas de x. Le motif se
# répète tous les 10 pixels quand on descend dans l'image, et reste
# constant horizontalement (bandes horizontales).
matrice_boucle = np.zeros((hauteur, largeur))

debut = time.perf_counter()
for y in range(hauteur):
    valeur = np.sin(2 * np.pi * y / periode)
    for x in range(largeur):
        matrice_boucle[y, x] = valeur
fin = time.perf_counter()
duree_boucle = fin - debut
print(f"\nTemps d'exécution (double boucle) : {duree_boucle:.6f} s")


# =============================================================================
# Question 3 : Visualiser le résultat avec plt.imshow().
# =============================================================================
plt.figure()
# origin="lower" place l'origine (0,0) en bas à gauche, comme un repère
# mathématique classique, plutôt que l'origine "image" par défaut de
# matplotlib (en haut à gauche). Les deux conventions sont défendables ;
# le choix doit surtout être clairement annoncé aux étudiants.
plt.imshow(matrice_boucle, cmap="gray", origin="lower", aspect="auto")
plt.colorbar(label="Amplitude")
plt.xlabel("x (colonnes)")
plt.ylabel("y (lignes)")
plt.title("Trame sinusoïdale verticale (double boucle)")
plt.savefig(FIG_DIR / "ex2_q3_trame_boucle.png", dpi=100)
plt.show()


# =============================================================================
# Question 4 : Mesurer le temps d'exécution de cette fonction (déjà fait
#              question 2, valeur imprimée ci-dessus, rappelée ici).
# =============================================================================
print(f"(rappel) Temps d'exécution double boucle : {duree_boucle:.6f} s")


# =============================================================================
# Question 5 : Générer cette même matrice à l'aide d'un objet meshgrid.
# =============================================================================
# np.meshgrid(x, y) prend deux vecteurs 1D (les coordonnées x et y possibles)
# et renvoie deux tableaux 2D X et Y de même forme, tels que pour toute
# paire d'indices (i, j) : X[i, j] et Y[i, j] donnent respectivement la
# coordonnée x et la coordonnée y du point (i, j) de la grille. C'est ce qui
# permet ensuite de calculer une fonction de x ET y "d'un coup", sans boucle.
debut = time.perf_counter()
x_vals = np.arange(largeur)   # 0, 1, ..., 199
y_vals = np.arange(hauteur)   # 0, 1, ..., 99
X, Y = np.meshgrid(x_vals, y_vals)   # X.shape == Y.shape == (hauteur, largeur)
matrice_meshgrid = np.sin(2 * np.pi * Y / periode)   # ne dépend que de Y
fin = time.perf_counter()
duree_meshgrid = fin - debut
print(f"\nTemps d'exécution (meshgrid) : {duree_meshgrid:.6f} s")

print("Les deux matrices sont-elles identiques ? ",
      np.allclose(matrice_boucle, matrice_meshgrid))


# =============================================================================
# Question 6 : Visualiser le résultat avec plt.imshow().
# =============================================================================
plt.figure()
plt.imshow(matrice_meshgrid, cmap="gray", origin="lower", aspect="auto")
plt.colorbar(label="Amplitude")
plt.xlabel("x (colonnes)")
plt.ylabel("y (lignes)")
plt.title("Trame sinusoïdale verticale (meshgrid)")
plt.savefig(FIG_DIR / "ex2_q6_trame_meshgrid.png", dpi=100)
plt.show()


# =============================================================================
# Question 7 : Mesurer le temps d'exécution de cette génération et comparer.
#              Que conclure ?
# =============================================================================
print(f"\nRécapitulatif :")
print(f"  Double boucle Python : {duree_boucle:.6f} s")
print(f"  Meshgrid (Numpy)     : {duree_meshgrid:.6f} s")
if duree_meshgrid > 0:
    print(f"  Facteur d'accélération approximatif : x{duree_boucle/duree_meshgrid:.0f}")

# CONCLUSION ATTENDUE : comme à l'exercice 3 de la séance 2, la version
# vectorisée (meshgrid + opération Numpy sur tout le tableau d'un coup) est
# largement plus rapide que la double boucle Python, car elle évite
# l'overhead de l'interpréteur à CHAQUE case de la matrice (ici 200 x 100 =
# 20 000 itérations dans la double boucle, contre une poignée d'opérations
# vectorisées avec meshgrid). Le gain devient d'autant plus important que la
# matrice est grande.

# -----------------------------------------------------------------------
# POINTS DE VIGILANCE POUR L'ENCADRANT
# -----------------------------------------------------------------------
# - Confusion fréquente entre (largeur, hauteur) et (lignes, colonnes) :
#   une image ou matrice de "200 par 100" (largeur x hauteur) a un .shape
#   Numpy de (100, 200) (lignes x colonnes) : c'est l'INVERSE de l'ordre
#   habituel dans lequel on énonce largeur x hauteur à l'oral. Le rappeler
#   explicitement, idéalement avec un dessin au tableau.
# - Vérifier que la sinusoïde est bien fonction de Y (variation verticale)
#   et non de X : une erreur fréquente est d'inverser X et Y dans l'appel à
#   np.sin(...), ce qui donne des bandes VERTICALES au lieu d'horizontales.
# - plt.imshow() sans cmap="gray" utilise une colormap colorée par défaut
#   (viridis) : ce n'est pas faux, mais moins immédiat à lire pour une trame
#   sinusoïdale simple. Les deux sont acceptables, à uniformiser dans la
#   classe si possible pour faciliter la comparaison des rendus entre
#   étudiants.
# - Un décalage d'un pixel ou d'une case entre matrice_boucle et
#   matrice_meshgrid indique presque toujours une inversion X/Y quelque part.
#
# QUESTIONS À POSER
# -----------------------------------------------------------------------
# - Que contiennent exactement X et Y renvoyés par np.meshgrid ? Que
#   vaudrait X[0, 0], X[0, 1], Y[0, 0], Y[1, 0] ?
# - Pourquoi ne calcule-t-on jamais X dans le calcul final (seul Y est
#   utilisé) ? Dans quel cas aurait-on besoin de X aussi ?
# - Le facteur d'accélération serait-il le même avec une matrice 2000x1000 ?
#   (à tester en direct si le temps le permet ; la double boucle devient vite
#   très lente, contrairement à la version meshgrid)
