#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Séance 2 / Exercice 1 - Listes
Notions : Data Types and Display - Lists

CORRECTION COMMENTÉE À DESTINATION DE L'ENCADRANT.
Les commentaires expliquent le "pourquoi", pas seulement le "comment",
pour vous aider à répondre aux questions des étudiants.
"""

# =============================================================================
# Question 1 : Générer une liste L_temps de 101 points régulièrement
#              répartis entre 0 et 1 s.
# =============================================================================
# Note pédagogique : à ce stade du TD, Numpy n'a pas encore été vu (il arrive
# à l'exercice 3). L'attendu ici est donc une liste Python "pure", construite
# avec une compréhension de liste, pas encore un tableau Numpy.
#
# Piège classique : avec 101 points entre 0 et 1, il y a 100 INTERVALLES,
# pas 101. Le pas doit donc être 1/100 = 0.01, et non 1/101.
# Un étudiant qui utilise range(101) et divise par 101 obtiendra une liste
# qui ne va pas jusqu'à 1 (dernier point = 100/101 ≈ 0.99).

nombre_de_points = 101
pas = 1 / (nombre_de_points - 1)  # 1 / 100 = 0.01

L_temps = [i * pas for i in range(nombre_de_points)]

# =============================================================================
# Question 2 : Afficher la taille de cette liste.
# =============================================================================
# len() est la fonction générique Python pour la taille d'un conteneur.
# (Avec Numpy, on utilisera plutôt .size ou .shape, voir exercice 3.)
print("Taille de L_temps :", len(L_temps))

# =============================================================================
# Question 3 : Afficher le dernier élément de la liste.
# =============================================================================
# L_temps[-1] est la façon pythonique d'accéder au dernier élément, sans
# avoir besoin de connaître la taille de la liste (contrairement à
# L_temps[len(L_temps) - 1], qui fonctionne aussi mais est plus lourd).
print("Dernier élément de L_temps :", L_temps[-1])

# =============================================================================
# Question 4 : Quelle est la période d'échantillonnage ?
# =============================================================================
# La période d'échantillonnage Te est l'écart de temps entre deux points
# consécutifs. Elle se lit directement dans le code (variable 'pas'), mais on
# peut aussi la retrouver à partir de la liste elle-même, ce qui est une
# bonne pratique si l'on ne connaît pas la formule de génération (utile par
# exemple si L_temps provient d'un fichier de données) :
Te = L_temps[1] - L_temps[0]
print(f"Période d'échantillonnage Te = {Te} s")

# Remarque : avec des flottants, L_temps[k+1] - L_temps[k] peut varier de
# quelques 1e-17 d'un couple de points à l'autre à cause des arrondis binaires.
# C'est normal et sans conséquence pratique ; c'est l'occasion d'introduire
# la notion de précision flottante (float64) si des étudiants s'en étonnent.

# -----------------------------------------------------------------------
# POINTS DE VIGILANCE POUR L'ENCADRANT
# -----------------------------------------------------------------------
# - Erreur n°1 (la plus fréquente) : pas = 1 / nombre_de_points au lieu de
#   1 / (nombre_de_points - 1). Faire remarquer que 101 points -> 100
#   intervalles, avec un schéma sur un petit exemple (ex. 3 points sur [0,1]
#   -> 2 intervalles de 0.5).
# - Certains étudiants utilisent une boucle for avec .append() : c'est
#   correct, mais l'occasion de montrer la compréhension de liste, plus
#   concise et plus rapide.
# - Anticiper la question "pourquoi pas déjà Numpy ?" : le TD introduit les
#   outils progressivement, mais rien n'empêche de mentionner que
#   np.linspace(0, 1, 101) fera exactement cela à l'exercice 3.
#
# QUESTIONS À POSER
# -----------------------------------------------------------------------
# - Si je voulais 101 points espacés exactement de 10 ms, combien de temps
#   durerait mon signal au total ?
# - Que se passerait-il si j'utilisais range(0, 1, pas) directement pour
#   générer les temps ? (range n'accepte que des entiers : TypeError)
