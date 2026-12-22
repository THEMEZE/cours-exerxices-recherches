# optics_utils.py
def format_distance(d):
    """
    Formate une distance en mètres avec 2 décimales.
    """
    return f"{d:.2f} m"

def format_magnification(m):
    """
    Formate le grandissement avec 2 décimales.
    """
    return f"{m:.2f}"

def print_results(f, do, di, m, obj_size):
    from optics_lens import lens_type
    from optics_image import image_orientation, image_size
    print(f"Lentille : {lens_type(f)} (f = {format_distance(f)})")
    print(f"Distance objet : {format_distance(do)}")
    print(f"Distance image : {format_distance(di)}")
    print(f"Grandissement : {format_magnification(m)}")
    print(f"Orientation image : {image_orientation(m)}")
    print(f"Taille objet : {format_distance(obj_size)}")
    print(f"Taille image : {format_distance(image_size(obj_size, m))}")