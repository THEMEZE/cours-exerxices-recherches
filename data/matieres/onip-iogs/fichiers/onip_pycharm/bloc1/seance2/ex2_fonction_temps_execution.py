#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Séance 2 / Exercice 2 - Temps d'exécution et fonction
Notions : Functions | Execution Time

CORRECTION COMMENTÉE À DESTINATION DE L'ENCADRANT.
"""

import time


# =============================================================================
# Question 1 : Créer une fonction get_list qui génère une liste de N nombres
#              réels régulièrement répartis entre une valeur start et une
#              valeur stop. N, start et stop seront des paramètres.
#              start aura une valeur par défaut de 0.
# =============================================================================
def get_list(N: int, stop: float, start: float = 0) -> list[float]:
    """
    Génère une liste de N nombres réels régulièrement répartis
    entre start et stop (bornes incluses).

    Parameters
    ----------
    N : int
        Nombre de points à générer.
    stop : float
        Valeur de fin de l'intervalle.
    start : float, optional
        Valeur de début de l'intervalle (0 par défaut).

    Returns
    -------
    list[float]
        Liste de N valeurs régulièrement réparties entre start et stop.
    """
    # Même remarque que l'exercice 1 : N points -> N - 1 intervalles.
    step = (stop - start) / (N - 1)
    return [start + i * step for i in range(N)]


# Remarque de conception : l'ordre des paramètres (N, stop, start=0) suit
# exactement l'énoncé. C'est un choix un peu inhabituel (on aurait plutôt
# l'habitude de voir (start, stop, N) comme dans np.linspace), à signaler
# aux étudiants qui s'inspireraient de la signature de np.linspace(start,
# stop, num) : ici, l'ordre est différent. Cet ordre est en réalité IMPOSÉ par
# la syntaxe Python : un paramètre sans valeur par défaut (stop) ne peut pas
# suivre un paramètre avec valeur par défaut (start=0). Bon exemple pour faire
# lire la signature plutôt que la deviner.

# Petit test de bon sens avant de mesurer le temps d'exécution :
print("Test rapide :", get_list(5, 1))          # start par défaut = 0
print("Test rapide :", get_list(5, 10, 5))       # entre 5 et 10


# =============================================================================
# Question 2 : Mesurer le temps d'exécution de la création d'une liste
#              L_test de 10 000 points répartis entre 0 et 1.
# =============================================================================
# time.perf_counter() est recommandé pour mesurer un temps d'exécution (plus
# précis que time.time(), et insensible aux ajustements de l'horloge système).
# On NE mesure QUE l'appel de la fonction, pas l'affichage ni l'import.

debut = time.perf_counter()
L_test = get_list(10_000, 1)
fin = time.perf_counter()

duree_liste_python = fin - debut
print(f"Temps d'exécution (liste Python, 10 000 points) : {duree_liste_python:.6f} s")

# -----------------------------------------------------------------------
# POINTS DE VIGILANCE POUR L'ENCADRANT
# -----------------------------------------------------------------------
# - Le résultat de la mesure varie beaucoup d'une machine à l'autre et d'une
#   exécution à l'autre (de l'ordre de la milliseconde). Ce qui compte n'est
#   pas la valeur absolue mais l'ORDRE DE GRANDEUR, pour la comparaison avec
#   l'exercice 3 (Numpy).
# - Pour une mesure plus stable, on peut répéter la mesure plusieurs fois et
#   prendre le minimum ou la moyenne (utile si un·e étudiant·e obtient une
#   mesure "bizarre" à cause d'une autre tâche qui tournait sur son PC) :
#
#       import timeit
#       duree = timeit.timeit(lambda: get_list(10_000, 1), number=100) / 100
#
# - Erreur fréquente : mesurer aussi l'affichage (print) dans le chronomètre,
#   ce qui fausse la comparaison avec l'exercice 3 si on ne fait pas la même
#   chose des deux côtés. Bien encadrer perf_counter() juste autour de la
#   ligne à mesurer.
# - Si N=1 est testé, (stop - start) / (N - 1) provoque une division par
#   zéro : bon exemple à donner si un·e étudiant·e curieux·se le demande,
#   mais ce n'est pas un cas à gérer pour cet exercice (N=1 n'a pas de sens
#   pour une répartition "régulière").
#
# QUESTIONS À POSER
# -----------------------------------------------------------------------
# - Pourquoi utiliser time.perf_counter() plutôt que time.time() ?
# - Si on double N, le temps d'exécution double-t-il aussi ? (à peu près oui,
#   la boucle est en O(N) ; bon lien vers la complexité algorithmique vue en
#   séance 1.)
