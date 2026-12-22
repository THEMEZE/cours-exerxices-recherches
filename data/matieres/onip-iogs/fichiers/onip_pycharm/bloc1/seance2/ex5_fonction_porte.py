#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Séance 2 / Exercice 5 - Fonction porte
Notions : Numpy Basics - Using Vectors | Numpy Basics - Conditionals on arrays

CORRECTION COMMENTÉE À DESTINATION DE L'ENCADRANT.
"""

import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Les figures sont enregistrées dans le dossier figures/ situé à côté de ce script.
FIG_DIR = Path(__file__).resolve().parent / "figures"
FIG_DIR.mkdir(exist_ok=True)


# =============================================================================
# Question 1 : Créer une fonction porte qui renvoie un vecteur de booléens
#              à partir d'un vecteur v_in. Vrai si v_in est compris entre
#              min et max, faux sinon.
# =============================================================================
def porte(v_in: np.ndarray, v_min: float, v_max: float) -> np.ndarray:
    """
    Fonction porte : renvoie un vecteur de booléens de même taille que v_in,
    valant True là où v_min <= v_in <= v_max, False ailleurs.

    Parameters
    ----------
    v_in : numpy.ndarray
        Vecteur d'entrée.
    v_min : float
        Borne inférieure de la porte (incluse).
    v_max : float
        Borne supérieure de la porte (incluse).

    Returns
    -------
    numpy.ndarray
        Vecteur de booléens.
    """
    # Point clé Numpy : (v_in >= v_min) crée un tableau de booléens (test
    # ÉLÉMENT PAR ÉLÉMENT sur tout le vecteur, sans boucle explicite).
    # L'opérateur logique ET s'écrit '&' (et non 'and', qui ne fonctionne
    # pas terme à terme sur des tableaux Numpy et lèverait une exception
    # ValueError : "truth value of an array is ambiguous").
    return (v_in >= v_min) & (v_in <= v_max)


# =============================================================================
# Question 2 : Tester cette fonction.
# =============================================================================
v_in = np.linspace(-5, 5, 11)  # -5, -4, ..., 4, 5
resultat = porte(v_in, -2, 3)



print("v_in     :", v_in)
print("porte    :", resultat)
print("Éléments retenus :", v_in[resultat])  # indexation booléenne Numpy

# Petit affichage graphique pour rendre le résultat très visuel en séance :
plt.figure()
plt.plot(v_in, resultat.astype(int), "o-", label="porte(v_in, -2, 3)")
plt.xlabel("v_in")
plt.ylabel("Booléen (0 = Faux, 1 = Vrai)")
plt.title("Fonction porte")
plt.grid()
plt.legend()
plt.savefig(FIG_DIR / "ex5_fonction_porte.png", dpi=100)
plt.show()

# Cas limites utiles à tester devant les étudiants :
print("\nCas limites :")
print("valeur exactement égale à v_min :", porte(np.array([-2]), -2, 3))  # True
print("valeur exactement égale à v_max :", porte(np.array([3]), -2, 3))   # True
print("v_min > v_max (porte vide)      :", porte(v_in, 3, -2))            # tout False

# -----------------------------------------------------------------------
# POINTS DE VIGILANCE POUR L'ENCADRANT
# -----------------------------------------------------------------------
# - Erreur très fréquente : utiliser 'and' au lieu de '&'.
#     (v_in >= v_min) and (v_in <= v_max)
#   lève : "ValueError: The truth value of an array with more than one
#   element is ambiguous". Python ne sait pas convertir un tableau de
#   plusieurs booléens en un seul bool avec 'and'/'or'. C'est l'occasion
#   d'expliquer la différence entre opérateurs logiques Python (and/or/not,
#   pour un seul booléen) et opérateurs Numpy bit à bit (&, |, ~, pour des
#   tableaux de booléens).
# - Piège de priorité des opérateurs : `&` a une priorité plus élevée que
#   `>=` en Python, donc les parenthèses autour de chaque comparaison sont
#   OBLIGATOIRES. Sans elles (`v_in >= v_min & v_in <= v_max`), le résultat
#   est faux ou provoque une erreur.
# - Bien faire vérifier les bornes incluses (>=, <=) et pas seulement (>, <),
#   conformément à l'énoncé ("comprises entre min et max").
#
# QUESTIONS À POSER
# -----------------------------------------------------------------------
# - Que se passe-t-il si on utilise 'and' au lieu de '&' ? Pourquoi cette
#   erreur n'apparaît-elle pas avec un seul nombre (float), mais seulement
#   avec un tableau de plusieurs éléments ?
# - Comment récupérer, à partir du résultat de porte(), uniquement les
#   valeurs de v_in qui sont dans la porte (pas seulement des True/False) ?
#   (indexation booléenne : v_in[porte(v_in, vmin, vmax)])
# - Comment écrire l'inverse de la fonction porte (une fonction qui vaut
#   Vrai EN DEHORS de l'intervalle) ? (opérateur ~, ou inverser min et max
#   dans un 'ou' logique '|')
