#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Somme des éléments d'une liste : version corrigée de
seance1_intro/a_corriger/sum_list_elements.py (aucune version corrigée n'existait
jusqu'ici dans le projet : ce fichier la fournit).

Diagnostic
----------
La fonction ``sum_list_elements`` est CORRECTE. Le bug est dans l'APPEL de
l'original : ``sum_list_elements(sample_list[:-1])`` transmet la liste privée
de son dernier élément ([1, 2, 3, 4]), d'où 10 au lieu de 15.

Méthode de débogage conseillée : poser un point d'arrêt à l'appel, observer
la valeur réelle de l'argument dans l'onglet Variables (``[1, 2, 3, 4]``),
puis remonter à l'expression qui l'a produit.
"""


def sum_list_elements(values: list[float]) -> float:
    """
    Calcule la somme des éléments d'une liste.

    Parameters
    ----------
    values : list[float]
        Liste de nombres.

    Returns
    -------
    float
        Somme des éléments (0 pour une liste vide).
    """
    total = 0
    for value in values:  # parcours direct, sans passer par les indices
        total += value
    return total


if __name__ == "__main__":
    sample_list = [1, 2, 3, 4, 5]

    # CORRECTION : on transmet la liste entière.
    result = sum_list_elements(sample_list)
    print("Sum of elements =", result)

    # Validation indépendante : la fonction native sum() doit donner la même chose.
    assert result == sum(sample_list) == 15
    # Cas limites : liste vide et liste à un élément.
    assert sum_list_elements([]) == 0
    assert sum_list_elements([7]) == 7
