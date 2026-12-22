"""
Tri à bulles (version corrigée de seance1_intro/a_corriger/bubble_sort.py).

Bug de l'original : la comparaison ``values[j] < values[j+1]`` provoquait un
tri DÉCROISSANT alors que la sortie attendue est croissante.

Points à connaître
------------------
- Complexité : O(n^2) comparaisons dans le pire cas (deux boucles imbriquées).
- Le tri est fait EN PLACE : la liste passée en argument est modifiée, et la
  fonction renvoie ce même objet (``sorted_values is unsorted_values``).
- Le tri est stable : ``>`` strict n'échange pas deux éléments égaux.
"""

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


if __name__ == "__main__":
    # Liste non triée.
    unsorted_values = [64, 34, 25, 12, 22, 11, 90]

    # Tri de la liste et affichage du résultat.
    sorted_values = bubble_sort(unsorted_values)

    print("Sorted list:", sorted_values)

    # Validation : comparaison avec la fonction native sorted().
    import random
    random.seed(0)
    for _ in range(200):
        sample = [random.randint(-50, 50) for _ in range(random.randint(0, 15))]
        assert bubble_sort(sample.copy()) == sorted(sample)
