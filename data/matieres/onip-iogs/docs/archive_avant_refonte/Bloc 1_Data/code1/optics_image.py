# optics_image.py
def image_orientation(magnification):
    """
    Détermine l'orientation de l'image (droite ou renversée).
    """
    if magnification > 0:
        return "Droite"
    else:
        return "Renversée"

def image_size(object_size, magnification):
    """
    Calcule la taille de l'image à partir de la taille de l'objet et du grandissement.
    """
    return abs(object_size * magnification)