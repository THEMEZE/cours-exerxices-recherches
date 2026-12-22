# -*- coding: utf-8 -*-
"""
Bloc Laser - Image seule, étapes 1 à 5 : lecture, barycentre, extrema, droites.

Points traités : lecture de data.csv ; lecture/affichage de Profil1.tif ;
barycentre (3 méthodes + la formule LITTÉRALE de l'énoncé) ; extrema ;
tracé des droites x = x_bary et y = y_bary.
"""
import matplotlib.pyplot as plt
import numpy as np

from laser_utils import IMG_DIR, barycentre, read_image, read_positions, savefig

# --- Étape 1 : que font les lignes de l'énoncé ? ----------------------------------
z, noms = read_positions()
print(f"data.csv : {z.size} lignes ; z de {z[0]*1e3:.0f} à {z[-1]*1e3:.0f} mm ; "
      f"{noms[0]} <-> z = {z[0]*1e3:.0f} mm")
assert z.size == 15 and abs(z[0] + 0.051) < 1e-12

# --- Étape 2 : lecture et type de données ----------------------------------------
from PIL import Image
brut = np.asarray(Image.open(IMG_DIR / "Profil9.tif"))
print(f"Profil9.tif brut : dtype = {brut.dtype}, forme = {brut.shape}  "
      "(l'énoncé annonce 8 bits ; le fichier est un conteneur uint16 big-endian)")
image = read_image("Profil1.tif")            # float64
ny, nx = image.shape

# --- Étape 4 : extrema -----------------------------------------------------------
print(f"Intensité max = {image.max():.0f}, min = {image.min():.0f}")

# --- Étape 3 : barycentre ----------------------------------------------------------
# (a) formule de l'énoncé, appliquée LITTÉRALEMENT (i = indice de ligne, 1..n ;
#     j = indice de colonne, 1..m) : le résultat appelé x_bary est en fait une
#     coordonnée de LIGNE, et l'origine est 1 au lieu de 0.
I = np.arange(1, ny + 1)[:, None]
J = np.arange(1, nx + 1)[None, :]
x_litteral = (I * image).sum() / image.sum()
y_litteral = (J * image).sum() / image.sum()
# (b) double boucle explicite (pédagogique, lente : 250 000 itérations Python)
total = sx = sy = 0.0
for i in range(ny):
    for j in range(nx):
        total += image[i, j]
        sx += j * image[i, j]            # x = colonne
        sy += i * image[i, j]            # y = ligne
x_boucle, y_boucle = sx / total, sy / total
# (c) vectorisé avec meshgrid
x_bary, y_bary = barycentre(image)
# (d) vérification avec np.average
X, Y = np.meshgrid(np.arange(nx), np.arange(ny))
x_avg = np.average(X, weights=image)
print(f"Barycentre (boucle)     : x = {x_boucle:.4f}, y = {y_boucle:.4f} px")
print(f"Barycentre (meshgrid)   : x = {x_bary:.4f}, y = {y_bary:.4f} px")
print(f"Formule littérale énoncé : 'x_bary' = {x_litteral:.4f}, 'y_bary' = {y_litteral:.4f} "
      f"=> (ligne+1, colonne+1) = ({y_bary + 1:.4f}, {x_bary + 1:.4f}) : x et y inversés, origine décalée de 1")
assert abs(x_boucle - x_bary) < 1e-9 and abs(y_boucle - y_bary) < 1e-9 and abs(x_avg - x_bary) < 1e-9
assert abs(x_litteral - (y_bary + 1)) < 1e-9 and abs(y_litteral - (x_bary + 1)) < 1e-9

# Piège des entiers non signés : soustraire un fond sur du uint16 "enroule".
fond = 5
enroule = brut - np.uint16(fond)
print(f"uint16 : (brut - {fond}) donne max = {enroule.max()} (enroulement) ; "
      f"en float64 : max = {(image - fond).max():.0f}, min = {(image - fond).min():.0f}")

# --- Étape 5 : droites -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(5.5, 5))
ax.imshow(image, cmap="inferno")
ax.axvline(x=x_bary, color="w", ls=":", lw=1.2, label=f"x = x_bary = {x_bary:.1f}")
ax.axhline(y=y_bary, color="c", ls=":", lw=1.2, label=f"y = y_bary = {y_bary:.1f}")
ax.plot(x_bary, y_bary, "w+", ms=14)
ax.set(title="Profil1.tif et barycentre", xlabel="x (pixels, colonnes)", ylabel="y (pixels, lignes)")
ax.legend(loc="upper right", fontsize=8)
savefig(fig, "laser_01_barycentre.png")
if __name__ == "__main__":
    plt.show()
