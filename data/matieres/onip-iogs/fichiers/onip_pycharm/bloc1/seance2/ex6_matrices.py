#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Séance 2 / Exercice 6 - Matrices
Notions : Numpy Basics - Using Vectors | Numpy Basics - Using Matrices

CORRECTION COMMENTÉE À DESTINATION DE L'ENCADRANT.

    A = | 4   6  -2   3 |
        | 2  -1   0   1 |
        |-7   0   1  12 |
"""

import numpy as np

# =============================================================================
# Question 1 : Créer une matrice A avec Numpy (np.array) et l'afficher.
# =============================================================================
A = np.array([
    [4, 6, -2, 3],
    [2, -1, 0, 1],
    [-7, 0, 1, 12],
])
print("A =\n", A)

# =============================================================================
# Question 2 : Afficher le type de A et le type d'un de ses éléments.
#              Afficher aussi la taille de la matrice.
# =============================================================================
# type(A) donne le type Python de l'objet (numpy.ndarray), alors que
# A.dtype donne le type des NOMBRES stockés à l'intérieur (int64 ici, car
# tous les éléments saisis sont des entiers). Bien faire la distinction
# entre les deux : c'est une confusion fréquente chez les étudiants.
print("\nType de A (objet)          :", type(A))
print("Type d'un élément de A      :", type(A[0, 0]))
print("Type des données de A (dtype):", A.dtype)
print("Taille de A (.shape)         :", A.shape)   # (3, 4) : 3 lignes, 4 colonnes
print("Nombre total d'éléments (.size):", A.size)  # 12

# =============================================================================
# Question 3 : Afficher la seconde colonne puis la troisième ligne.
# =============================================================================
# Attention aux indices : en Python/Numpy, les indices commencent à 0.
# "Seconde colonne" = colonne d'indice 1 ; "troisième ligne" = ligne d'indice 2.
print("\nSeconde colonne (indice 1) :", A[:, 1])
print("Troisième ligne (indice 2) :", A[2, :])

# =============================================================================
# Question 4 : Afficher la moyenne de tous les éléments, la moyenne par
#              colonne, la moyenne par ligne.
# =============================================================================
# Le paramètre 'axis' de np.mean indique la direction le long de laquelle on
# moyenne, PAS ce que l'on obtient en sortie :
#   - axis=0 : on parcourt les LIGNES (on "descend"), le résultat a une
#     valeur par COLONNE -> moyenne par colonne.
#   - axis=1 : on parcourt les COLONNES (on "avance"), le résultat a une
#     valeur par LIGNE -> moyenne par ligne.
# C'est l'un des points les plus déstabilisants pour les étudiants, à
# reprendre au tableau avec un dessin si besoin.
print("\nMoyenne de tous les éléments :", np.mean(A))
print("Moyenne par colonne (axis=0) :", np.mean(A, axis=0))
print("Moyenne par ligne   (axis=1) :", np.mean(A, axis=1))

# =============================================================================
# Question 5 : Affichage formaté "la moyenne de tous les éléments vaut ..."
# =============================================================================
moyenne_totale = np.mean(A)
print(f"\nLa moyenne de tous les éléments vaut {moyenne_totale:.2f}")

# =============================================================================
# Question 6 : Modifier A pour que ses 2 premières lignes soient multipliées
#              par 2 puis que sa dernière colonne soit divisée par 3.
#              Quel est alors le type des éléments de A ?
# =============================================================================
# PIÈGE IMPORTANT (le point le plus riche pédagogiquement de cet exercice) :
# A a été créée avec des entiers -> A.dtype vaut int64 (ou int32 selon l'OS).
# Si l'on divise une colonne d'un tableau d'entiers et qu'on RÉASSIGNE le
# résultat DANS ce même tableau entier, Numpy tronque silencieusement le
# résultat pour le faire rentrer dans des entiers (troncature, pas d'erreur
# ni d'avertissement !). Démonstration du piège avant la bonne méthode :

A_piege = A.copy()
A_piege[0:2, :] *= 2
A_piege[:, -1] = A_piege[:, -1] / 3
print("\n[PIÈGE] Sans conversion en float au préalable :")
print(A_piege, "-> dtype =", A_piege.dtype)
print("(La troncature est DÉJÀ visible ici : la colonne [6, 2, 12] divisée par 3 "
      "devrait donner [2, 0.667, 4], mais l'affectation dans un tableau d'entiers "
      "tronque 2/3 en 0. Les valeurs 6/3 et 12/3 tombent juste et masquent le "
      "problème : regardez la ligne du milieu.)")

# Bonne méthode : convertir A en tableau de flottants AVANT toute division,
# avec .astype(float), pour ne pas perdre la partie décimale du résultat.
A = A.astype(float)
A[0:2, :] = A[0:2, :] * 2   # 2 premières lignes multipliées par 2
A[:, -1] = A[:, -1] / 3     # dernière colonne divisée par 3

print("\nA après modification (avec conversion float préalable) :\n", A)
print("Type des éléments de A après modification :", A.dtype)  # float64

# NOTE POUR L'ENCADRANT : à partir d'ici, A désigne la matrice MODIFIÉE de
# la question 6 (float, 2 premières lignes doublées, dernière colonne
# divisée par 3), et non plus la matrice d'entiers d'origine. C'est
# volontaire (l'énoncé enchaîne les questions sur la même variable A), mais
# cela peut surprendre si vous recalculez A*B "à la main" en partant de la
# matrice d'origine donnée dans le sujet : les valeurs ne correspondront pas.

# =============================================================================
# Question 7 : Créer une matrice B de 3 lignes par 4 colonnes ne contenant
#              que des 2. Remplacer la première colonne de B par des 0.
# =============================================================================
B = np.full((3, 4), 2)
B[:, 0] = 0
print("\nB =\n", B)

# =============================================================================
# Question 8 : Que représente A*B ? Comment faire un produit matriciel
#              entre A et B ?
# =============================================================================
# En Numpy, l'opérateur '*' entre deux tableaux de même forme (ici 3x4)
# effectue une multiplication ÉLÉMENT PAR ÉLÉMENT (produit de Hadamard),
# PAS un produit matriciel au sens de l'algèbre linéaire.
produit_elementwise = A * B
print("\nA * B (élément par élément) :\n", produit_elementwise)

# Le produit matriciel classique nécessite que le nombre de colonnes du
# premier facteur soit égal au nombre de lignes du second. A et B sont
# toutes les deux 3x4 : un produit matriciel direct A @ B n'est donc pas
# possible (erreur ValueError : dimensions incompatibles). Deux solutions
# usuelles pour obtenir malgré tout un produit matriciel valide :
produit_matriciel_3x3 = A @ B.T   # (3x4) @ (4x3) -> matrice 3x3
produit_matriciel_4x4 = A.T @ B   # (4x3) @ (3x4) -> matrice 4x4
print("\nProduit matriciel A @ B.T (3x3) :\n", produit_matriciel_3x3)
print("\nProduit matriciel A.T @ B (4x4) :\n", produit_matriciel_4x4)
# L'opérateur @ (ou la fonction np.dot / np.matmul) réalise le vrai produit
# matriciel ; l'opérateur '*' reste toujours terme à terme sur des ndarray.

# =============================================================================
# Question 9 : Créer une matrice CC qui ne conserve que les éléments
#              supérieurs à 5 de la matrice A*B et force les autres à 0.
# =============================================================================
# "la matrice A*B" fait référence au produit élément par élément de la
# question 8 (produit_elementwise), pas au produit matriciel (qui a une
# taille différente et n'a donc pas de sens dans cette phrase de l'énoncé).
#
# np.where(condition, valeur_si_vrai, valeur_si_faux) est l'outil Numpy
# standard pour ce genre de "filtrage conditionnel élément par élément",
# à la fois plus lisible et plus rapide qu'une double boucle for.
CC = np.where(produit_elementwise > 5, produit_elementwise, 0)
print("\nCC (éléments de A*B > 5, sinon 0) :\n", CC)

# -----------------------------------------------------------------------
# POINTS DE VIGILANCE POUR L'ENCADRANT
# -----------------------------------------------------------------------
# - Le piège dtype de la question 6 est LE point le plus important de
#   l'exercice : beaucoup d'étudiants ne remarqueront pas que leur division
#   a été tronquée si le résultat "tombe juste" par coïncidence. Bien
#   choisir un exemple en séance où la troncature change visiblement le
#   résultat (ex. proposer de diviser par 5 au lieu de 3 sur un test à part).
# - axis=0 / axis=1 pour les moyennes : erreur d'inversion très fréquente.
#   Un moyen mnémotechnique possible : "axis=0 fait disparaître la première
#   dimension (les lignes), donc on obtient une valeur par colonne".
# - Confusion quasi systématique entre '*' (terme à terme) et '@' (produit
#   matriciel) chez les étudiants venant d'autres langages (Matlab, où '*'
#   est le produit matriciel par défaut). Insister particulièrement ici.
# - A*B nécessite que A et B aient la même forme (ou soient "broadcastables") ;
#   sans cela, Numpy lève une erreur explicite de type "operands could not
#   be broadcast together".
#
# QUESTIONS À POSER
# -----------------------------------------------------------------------
# - Pourquoi la division de la question 6 peut-elle donner un résultat faux
#   sans qu'aucune erreur ne s'affiche ?
# - Quelle différence entre A.shape, A.size et len(A) sur une matrice A de
#   plusieurs lignes ? (len(A) ne renvoie que le nombre de lignes)
# - À quelle condition A @ B est-il possible sans transposer B ?
