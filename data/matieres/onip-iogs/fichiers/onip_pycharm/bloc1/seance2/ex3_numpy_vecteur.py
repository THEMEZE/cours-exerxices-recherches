#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Séance 2 / Exercice 3 - Génération d'un vecteur avec Numpy
Notions : Functions | Numpy Basics - Using Vectors | Execution Time

CORRECTION COMMENTÉE À DESTINATION DE L'ENCADRANT.
"""

import time

# =============================================================================
# Question 1 : Importer la bibliothèque Numpy.
# =============================================================================
import numpy as np  # Convention quasi universelle : alias 'np'.

# =============================================================================
# Question 2 : Générer un vecteur V_test de 10 000 nombres réels répartis
#              entre 0 et 1.
# =============================================================================
# np.linspace(start, stop, num) fait exactement ce que get_list faisait à la
# main dans l'exercice 2, mais en code compilé (C) et vectorisé : c'est tout
# l'intérêt de la comparaison demandée à la question 6.
V_test = np.linspace(0, 1, 10_000)

# =============================================================================
# Question 3 : Afficher la taille de ce vecteur.
# =============================================================================
# Avec un tableau Numpy, on utilise .size (nombre total d'éléments) plutôt
# que len(), même si len() fonctionne aussi sur un vecteur 1D. .size est
# préférable car il continuera de donner un résultat sensé (le nombre total
# d'éléments) sur un tableau à plusieurs dimensions, alors que len() ne
# renverrait que la taille de la première dimension.
print("Taille de V_test (.size) :", V_test.size)
print("Forme de V_test (.shape) :", V_test.shape)

# =============================================================================
# Question 4 : Afficher le dernier élément de ce vecteur.
# =============================================================================
print("Dernier élément de V_test :", V_test[-1])

# =============================================================================
# Question 5 : Mesurer le temps d'exécution de la génération d'un vecteur de
#              10 000 nombres réels répartis entre 0 et 1.
# =============================================================================
debut = time.perf_counter()
V_test_mesure = np.linspace(0, 1, 10_000)
fin = time.perf_counter()

duree_numpy = fin - debut
print(f"Temps d'exécution (Numpy, 10 000 points) : {duree_numpy:.6f} s")

# =============================================================================
# Question 6 : Comparer à la mesure de l'exercice 2. Que concluez-vous ?
# =============================================================================
# On ne peut pas "importer" la mesure de l'autre fichier directement, donc on
# recalcule ici, avec la MÊME définition de get_list, pour comparer dans un
# seul et même script (plus simple à montrer à l'écran en séance).
def get_list(N: int, stop: float, start: float = 0) -> list[float]:
    step = (stop - start) / (N - 1)
    return [start + i * step for i in range(N)]


debut = time.perf_counter()
L_test = get_list(10_000, 1)
fin = time.perf_counter()
duree_liste_python = fin - debut

print(f"Rappel - temps liste Python (boucle)  : {duree_liste_python:.6f} s")
print(f"Temps vecteur Numpy (vectorisé)        : {duree_numpy:.6f} s")
if duree_numpy > 0:
    print(f"Facteur d'accélération approximatif   : x{duree_liste_python / duree_numpy:.0f}")

# -----------------------------------------------------------------------
# CONCLUSION ATTENDUE DES ÉTUDIANTS
# -----------------------------------------------------------------------
# Numpy est nettement plus rapide (souvent 10 à 100 fois, parfois plus,
# selon la machine et la taille N) car :
#   - la boucle Python interprète et réévalue chaque itération une par une
#     (overhead de l'interpréteur CPython à chaque tour de boucle) ;
#   - np.linspace est implémenté en C et exécute le calcul de façon
#     "vectorisée" : une seule opération sur tout le tableau, sans boucle
#     explicite au niveau Python.
# C'est le concept clé de cet exercice : préférer les opérations Numpy
# vectorisées aux boucles Python explicites dès que l'on manipule de grands
# volumes de données numériques.
#
# -----------------------------------------------------------------------
# POINTS DE VIGILANCE POUR L'ENCADRANT
# -----------------------------------------------------------------------
# - Pour de très petits N (quelques dizaines de points), Numpy peut être
#   PLUS LENT que la liste Python à cause du coût fixe de création de
#   l'objet ndarray. Avec 10 000 points, l'avantage de Numpy est déjà net,
#   mais un·e étudiant·e qui testerait avec N=10 pourrait être surpris et
#   conclure l'inverse : c'est l'occasion d'expliquer la notion de "coût
#   fixe" contre "coût par élément".
# - La mesure d'un seul appel peut être bruitée : proposer de répéter la
#   mesure plusieurs fois (voir remarque de l'exercice 2 sur `timeit`) pour
#   une conclusion plus robuste.
# - Vérifier que les étudiants comparent bien deux vecteurs contenant le
#   MÊME nombre de points et le même intervalle : une comparaison correcte
#   nécessite des conditions identiques des deux côtés.
#
# QUESTIONS À POSER
# -----------------------------------------------------------------------
# - Pourquoi Numpy est-il plus rapide qu'une boucle Python ? (vectorisation,
#   code compilé en C, absence de recréation d'objets Python à chaque tour)
# - Le facteur d'accélération serait-il le même avec N = 100 ou N = 1 000 000 ?
#   (à tester en direct si le temps le permet)
