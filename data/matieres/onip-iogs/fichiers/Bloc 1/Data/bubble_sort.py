def bubble_sort(values: list[int]) -> list[int]:
    """
    Trie une liste d'entiers dans l'ordre croissant
    avec l'algorithme du tri à bulles.

    Parameters
    ----------
    values : list[int]
        Liste d'entiers à trier.

    Returns
    -------
    list[int]
        Liste triée dans l'ordre croissant.
    """

    # Nombre d'éléments dans la liste.
    number_of_values = len(values)

    # À chaque passage, le plus grand élément encore
    # non placé est déplacé vers la fin de la liste.
    for pass_number in range(number_of_values):

        # La partie située après number_of_values - pass_number - 1
        # est déjà triée : elle n'a plus besoin d'être parcourue.
        for index in range(0, number_of_values - pass_number - 1):

            # Pour obtenir un ordre croissant, on échange
            # les deux éléments si celui de gauche est plus grand.
            if values[index] > values[index + 1]:

                values[index], values[index + 1] = (
                    values[index + 1],
                    values[index]
                )

    return values


# Liste non triée.
unsorted_values = [64, 34, 25, 12, 22, 11, 90]

# Tri de la liste et affichage du résultat.
sorted_values = bubble_sort(unsorted_values)

print("Sorted list:", sorted_values)