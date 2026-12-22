# optics_plot.py
import matplotlib.pyplot as plt

def plot_setup(f, do, di, obj_size, img_size):
    """
    Trace la lentille, objet et image sur un axe horizontal.
    """
    lens_x = 0
    obj_x = -do
    img_x = di

    fig, ax = plt.subplots(figsize=(8,4))
    ax.axvline(lens_x, color='blue', label='Lentille')

    # Objet : flèche vers le haut
    ax.arrow(obj_x, 0, 0, obj_size, head_width=0.1, head_length=0.1, fc='green', ec='green', label='Objet')
    ax.text(obj_x, obj_size + 0.1, 'Objet', color='green', ha='center')

    # Image : flèche, orientation selon signe de img_size (taille)
    direction = 1 if img_size > 0 else -1
    ax.arrow(img_x, 0, 0, img_size * direction, head_width=0.1, head_length=0.1, fc='red', ec='red', label='Image')
    ax.text(img_x, img_size * direction + 0.1 * direction, 'Image', color='red', ha='center')

    ax.set_ylim(-max(obj_size, abs(img_size)) * 1.5, max(obj_size, abs(img_size)) * 1.5)
    ax.set_xlim(min(obj_x, img_x) - 1, max(obj_x, img_x) + 1)
    ax.axhline(0, color='black', linewidth=0.5)
    ax.set_xlabel('Position (m)')
    ax.set_ylabel('Hauteur (m)')
    ax.set_title('Configuration Lentille - Objet - Image')
    ax.legend()
    plt.grid(True)
    plt.show()