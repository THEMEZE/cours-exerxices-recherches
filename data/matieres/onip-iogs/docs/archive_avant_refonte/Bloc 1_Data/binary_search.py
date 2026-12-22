def binary_search(
    sorted_values: list[int],
    lower_index: int,
    upper_index: int,
    target: int
) -> int:
    """
    Recherche un élément dans une liste triée par dichotomie.

    Parameters
    ----------
    sorted_values : list[int]
        Liste d'entiers triée dans l'ordre croissant.
    lower_index : int
        Indice de début de la zone de recherche.
    upper_index : int
        Indice de fin de la zone de recherche.
    target : int
        Valeur recherchée.

    Returns
    -------
    int
        Indice de la valeur recherchée si elle est présente,
        -1 sinon.
    """

    # Si la zone de recherche est vide, la valeur n'est pas présente.
    if upper_index < lower_index:
        return -1

    # On choisit l'indice situé au milieu de la zone de recherche.
    middle_index = (lower_index + upper_index) // 2

    # Si la valeur centrale est la valeur recherchée,
    # la recherche est terminée.
    if sorted_values[middle_index] == target:
        return middle_index

    # Si la valeur centrale est plus petite que la cible,
    # la cible se trouve nécessairement dans la partie droite
    # puisque la liste est triée dans l'ordre croissant.
    elif sorted_values[middle_index] < target:
        return binary_search(
            sorted_values,
            middle_index + 1,
            upper_index,
            target
        )

    # Sinon, la cible se trouve dans la partie gauche.
    else:
        return binary_search(
            sorted_values,
            lower_index,
            middle_index - 1,
            target
        )


# Liste triée sur laquelle effectuer la recherche.
sorted_values = [2, 3, 4, 10, 40]

# Valeur que l'on souhaite rechercher.
target = 10

# Lancement de la recherche sur toute la liste.
result_index = binary_search(
    sorted_values,
    0,
    len(sorted_values) - 1,
    target
)

# Affichage du résultat de la recherche.
if result_index != -1:
    print(f"{target} est présent à l'indice {result_index}.")
else:
    print(f"{target} n'est pas présent dans la liste.")