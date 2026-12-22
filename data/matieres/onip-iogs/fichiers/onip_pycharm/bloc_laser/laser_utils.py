# -*- coding: utf-8 -*-
"""
Fonctions communes du Bloc Laser : caractérisation d'un faisceau gaussien (M^2).

Conventions (à respecter partout)
---------------------------------
- Une image est un tableau ``image[ligne, colonne]`` = ``image[y, x]`` : le
  PREMIER indice est l'ordonnée y (vers le bas), le second l'abscisse x.
- Coordonnées de pixels commençant à 0 (Python), et non à 1 comme dans les
  formules de l'énoncé.
- Unités SI dans les ajustements : mètres pour ω et z, afin que ω0 ~ 1e-4 m,
  z ~ 1e-2 m, λ ~ 1e-6 m (voir le conditionnement dans la documentation).
- Taille du pixel : 4,65 µm ; longueur d'onde : 1,3 µm (énoncé).
"""
from __future__ import annotations

import csv
from pathlib import Path

import numpy as np

CONTENU = Path(__file__).resolve().parent / "data"     # data/data.csv et data/Profils_sans_bruit/
IMG_DIR = CONTENU / "Profils_sans_bruit"
PIXEL = 4.65e-6          # m
LAMBDA = 1.3e-6          # m
FIG_DIR = Path(__file__).resolve().parent / "figures"


def read_positions(path=CONTENU / "data.csv"):
    """Lit data.csv -> (z en mètres, liste de noms de fichiers). z est donné en mm."""
    z_mm, names = [], []
    with open(path, "r", newline="") as handle:       # newline="" : recommandé pour csv
        for row in csv.reader(handle, delimiter=","):
            if row:
                z_mm.append(float(row[0]))
                names.append(row[1].strip())
    return np.array(z_mm) * 1e-3, names


def read_image(name, directory=IMG_DIR):
    """Lit un TIFF et le convertit en float64 (évite les dépassements de uint16)."""
    from PIL import Image

    return np.asarray(Image.open(Path(directory) / name)).astype(np.float64)


def barycentre(image):
    """
    Barycentre (x, y) en pixels (origine 0), pondéré par l'intensité.

    x_bary = sum(x * I) / sum(I) où x est l'indice de COLONNE ;
    y_bary = sum(y * I) / sum(I) où y est l'indice de LIGNE.
    Vectorisé avec ``meshgrid`` : X[i, j] = j et Y[i, j] = i.
    """
    ny, nx = image.shape
    X, Y = np.meshgrid(np.arange(nx), np.arange(ny))
    total = image.sum()
    return (X * image).sum() / total, (Y * image).sum() / total


def gauss(x, A, B, x0, w):
    """A + B exp(-2 (x - x0)^2 / w^2) : fond, amplitude, centre, rayon à 1/e^2."""
    return A + B * np.exp(-2.0 * (x - x0) ** 2 / w ** 2)


def rayon(z, w0, M2):
    """
    w(z) = w0 sqrt(1 + (z M^2 lambda / (pi w0^2))^2), waist supposé en z = 0.

    Exactement DEUX paramètres ajustables (w0, M2) ; la longueur d'onde est une
    constante du module. PIÈGE : si l'on écrivait ``rayon(z, w0, M2, lam)``,
    ``curve_fit`` sans ``p0`` compterait TROIS paramètres (il lit la signature)
    et ajusterait aussi lambda, qui est parfaitement corrélée à M2.
    """
    return w0 * np.sqrt(1.0 + (z * M2 * LAMBDA / (np.pi * w0 ** 2)) ** 2)


def rayon_z0(z, w0, M2, z0):
    """Même modèle avec la position du waist z0 libre (approfondissement)."""
    return rayon(z - z0, w0, M2)


def initial_guess_gauss(u, profile):
    """
    Valeurs de départ pour ``gauss`` à partir des données :
    A ~ minimum, B ~ maximum - minimum, x0 ~ position du maximum et
    w ~ FWHM / sqrt(2 ln 2) (largeur à mi-hauteur d'une gaussienne en intensité
    exp(-2 x^2 / w^2) : FWHM = w sqrt(2 ln 2)).
    """
    A = profile.min()
    B = profile.max() - A
    above = np.where(profile >= A + B / 2)[0]
    fwhm = (above[-1] - above[0] + 1) * (u[1] - u[0])
    return [A, B, u[np.argmax(profile)], fwhm / np.sqrt(2 * np.log(2))]


def savefig(fig, name):
    FIG_DIR.mkdir(exist_ok=True)
    fig.savefig(FIG_DIR / name, dpi=110, bbox_inches="tight")
