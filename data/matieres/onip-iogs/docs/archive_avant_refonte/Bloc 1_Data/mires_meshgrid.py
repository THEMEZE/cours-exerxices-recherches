import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def grille(M, N):
    """Grille centree : X, Y de forme (N, M), origine au centre."""
    x = np.arange(M) - (M - 1) / 2
    y = np.arange(N) - (N - 1) / 2
    return np.meshgrid(x, y)

def disque(M, N, R):
    X, Y = grille(M, N)
    return (X**2 + Y**2 <= R**2).astype(float)

def anneaux(M, N, largeur):
    X, Y = grille(M, N)
    r = np.sqrt(X**2 + Y**2)
    return (np.floor(r / largeur) % 2 == 0).astype(float)

def damier(M, N, c):
    X, Y = grille(M, N)
    return ((np.floor(X / c) + np.floor(Y / c)) % 2 == 0).astype(float)

def mire_radiale_rect(M, N, n_secteurs):
    X, Y = grille(M, N)
    theta = np.arctan2(Y, X)
    return (np.floor(theta * n_secteurs / np.pi) % 2 == 0).astype(float)

def mire_radiale_sin(M, N, n_periodes):
    X, Y = grille(M, N)
    theta = np.arctan2(Y, X)
    return 0.5 * (1 + np.cos(n_periodes * theta))

def gaussienne(M, N, sigma):
    X, Y = grille(M, N)
    return np.exp(-(X**2 + Y**2) / (2 * sigma**2))

def spirale(M, N, n_bras, pas):
    X, Y = grille(M, N)
    r = np.sqrt(X**2 + Y**2)
    theta = np.arctan2(Y, X)
    return 0.5 * (1 + np.cos(n_bras * theta - 2 * np.pi * r / pas))

def etoile(M, N, R, n_branches, creux=0.3):
    X, Y = grille(M, N)
    r = np.sqrt(X**2 + Y**2)
    theta = np.arctan2(Y, X)
    r_max = R * (creux + (1 - creux) * (1 - np.abs(np.sin(n_branches * theta / 2))))
    return (r <= r_max).astype(float)

if __name__ == "__main__":
    M, N = 300, 300
    images = {
        "disque": disque(M, N, 100),
        "anneaux": anneaux(M, N, 15),
        "damier": damier(M, N, 30),
        "mire radiale rect.": mire_radiale_rect(M, N, 12),
        "mire radiale sin.": mire_radiale_sin(M, N, 8),
        "gaussienne": gaussienne(M, N, 40),
        "spirale": spirale(M, N, 3, 60),
        "etoile": etoile(M, N, 130, 5),
    }
    fig, axes = plt.subplots(2, 4, figsize=(12, 6))
    for ax, (nom, img) in zip(axes.ravel(), images.items()):
        ax.imshow(img, cmap="gray")
        ax.set_title(nom)
        ax.axis("off")
    plt.tight_layout()
    plt.savefig("montage.png", dpi=70)
    for k, v in images.items(): print(k, v.shape, v.min(), v.max())
