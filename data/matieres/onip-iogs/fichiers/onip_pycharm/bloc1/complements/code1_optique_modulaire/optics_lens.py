# optics_lens.py
def is_converging(f):
    """
    Retourne True si la lentille est convergente (f > 0).
    """
    return f > 0

def lens_type(f):
    """
    Retourne une chaîne décrivant le type de lentille.
    """
    if f > 0:
        return "Convergente"
    elif f < 0:
        return "Divergente"
    else:
        return "Lentille plane (f=0)"