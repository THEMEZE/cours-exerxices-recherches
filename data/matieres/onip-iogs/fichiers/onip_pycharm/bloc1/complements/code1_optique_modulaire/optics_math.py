# optics_math.py
def calc_image_distance(f, do):
    """
    Calcule la distance image di à partir de la distance focale f et de la distance objet do.
    Utilise la formule 1/f = 1/do + 1/di.
    """
    if do == f:
        raise ValueError("Objet au foyer, image à l'infini.")
    di = 1 / (1/f - 1/do)
    return di

def calc_magnification(di, do):
    """
    Calcule le grandissement M = -di / do.
    """
    return -di / do