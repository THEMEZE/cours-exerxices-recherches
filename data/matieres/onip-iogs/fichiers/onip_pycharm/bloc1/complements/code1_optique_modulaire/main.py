'''
Le code calcule la position de l'image et son grandissement pour une lentille mince.
Il affiche des informations textuelles claires.
Il trace la configuration optique (lentille, objet, image) avec matplotlib.
Il est modulaire, chaque fichier a une responsabilité claire.
'''
# main.py
from optics_math import calc_image_distance, calc_magnification
from optics_utils import print_results
from optics_plot import plot_setup

def main():
    print("Calcul image lentille mince\n")

    # Paramètres (exemple)
    f = 0.1          # distance focale en mètres (10 cm)
    do = 0.3         # distance objet en mètres (30 cm)
    obj_size = 0.05  # taille objet en mètres (5 cm)

    try:
        di = calc_image_distance(f, do)
    except ValueError as e:
        print("Erreur :", e)
        return

    m = calc_magnification(di, do)

    print_results(f, do, di, m, obj_size)

    img_size = obj_size * m

    plot_setup(f, do, di, obj_size, img_size)

if __name__ == "__main__":
    main()