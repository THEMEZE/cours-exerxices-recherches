# -*- coding: utf-8 -*-
"""
Bloc Laser - Image seule, étapes 6 à 8 : profils, fonction gaussienne, curve_fit.

Convention : la coupe "y = y_bary" (ligne de l'image) est une fonction de x et
donne w_x ; la coupe "x = x_bary" (colonne) est une fonction de y et donne w_y.
"""
import warnings

import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit

from laser_utils import PIXEL, barycentre, gauss, initial_guess_gauss, read_image, savefig

# --- 0. Validation de la chaîne sur un signal SYNTHÉTIQUE de paramètres connus -----------
rng = np.random.default_rng(0)
u_test = np.arange(500) * PIXEL
vrai = [1.0, 160.0, 240 * PIXEL, 70 * PIXEL]                    # A, B, x0, w
mesure = gauss(u_test, *vrai) + rng.normal(0, 1.0, u_test.size)
po, pc = curve_fit(gauss, u_test, mesure, p0=initial_guess_gauss(u_test, mesure))
for nom, v, p, s in zip("A B x0 w".split(), vrai, po, np.sqrt(np.diag(pc))):
    print(f"  test synthétique {nom:2s} : vrai = {v:.6g}  ajusté = {p:.6g} +/- {s:.2g}")
assert abs(po[3] - vrai[3]) < 3 * np.sqrt(pc[3, 3]) and abs(po[2] - vrai[2]) < 3 * np.sqrt(pc[2, 2])

# --- 1. Profils de Profil1.tif ---------------------------------------------------------------
image = read_image("Profil1.tif")
x_bary, y_bary = barycentre(image)
ix, iy = int(round(x_bary)), int(round(y_bary))
profils = {"x": image[iy, :], "y": image[:, ix]}               # (ligne iy) -> f(x) ; (colonne ix) -> f(y)
u = np.arange(500) * PIXEL                                      # position en mètres

# --- 2. Que représentent A, B, x0, w ? --------------------------------------------------------
#  A : fond (niveau hors faisceau) ; B : amplitude du pic au-dessus du fond ;
#  x0 : centre ; w : rayon à 1/e^2 de l'intensité (I(x0 +/- w) = A + B/e^2 ~ A + 0.135 B)
print("Test : gauss(x0 + w) - A = B/e^2 ->", round(float(gauss(1.0 + 0.3, 0.0, 1.0, 1.0, 0.3)), 6), "= 1/e^2 =", round(np.exp(-2), 6))

# --- 3. Ajustement : initialisation par défaut vs raisonnée ---------------------------------
resultats = {}
for axe, profil in profils.items():
    print(f"Profil selon {axe} (coupe passant par {'y' if axe == 'x' else 'x'} = "
          f"{iy if axe == 'x' else ix}) : max = {profil.max():.0f}")
    for unite, echelle in (("pixels", 1.0), ("mètres", PIXEL)):
        v = np.arange(500) * echelle
        try:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                p_def, _ = curve_fit(gauss, v, profil)          # p0 = [1, 1, 1, 1]
            dessus = f"w = {p_def[3]:.4g}, x0 = {p_def[2]:.4g}"
        except RuntimeError as err:
            dessus = "ÉCHEC (RuntimeError : nombre maximal d'évaluations atteint)"
        print(f"   p0 par défaut, unité {unite:6s} : {dessus}")
    p0 = initial_guess_gauss(u, profil)
    popt, pcov = curve_fit(gauss, u, profil, p0=p0)
    sigma = np.sqrt(np.diag(pcov))
    popt[3] = abs(popt[3])                                      # w n'intervient que par w^2 : signe indéterminé
    resultats[axe] = (popt, sigma)
    residu = profil - gauss(u, *popt)
    print(f"   p0 raisonné = {np.round(p0, 8)} -> A = {popt[0]:.3f}, B = {popt[1]:.2f}, "
          f"x0 = {popt[2]/PIXEL:.2f} px, w = {popt[3]/PIXEL:.3f} px = {popt[3]*1e6:.2f} um "
          f"(+/- {sigma[3]*1e6:.2f} um, erreur statistique)")
    print(f"   résidu rms = {residu.std():.2f} niveaux (pic = {popt[1]:.0f}) ; "
          f"écart centre ajusté - barycentre = {popt[2]/PIXEL - (x_bary if axe == 'x' else y_bary):+.2f} px")

wx, wy = resultats["x"][0][3], resultats["y"][0][3]
print(f"=> w_x = {wx*1e6:.1f} um, w_y = {wy*1e6:.1f} um ; ellipticité w_y/w_x = {wy/wx:.3f}")
assert 320e-6 < wx < 340e-6 and 325e-6 < wy < 345e-6

# --- 4. Figure ------------------------------------------------------------------------------------
fig, ax = plt.subplots(1, 2, figsize=(11, 4))
for a, (axe, profil) in zip(ax, profils.items()):
    popt = resultats[axe][0]
    a.plot(u * 1e3, profil, ".", ms=3, label="données")
    a.plot(u * 1e3, gauss(u, *popt), "r", label=f"ajustement : w = {popt[3]*1e6:.1f} um")
    a.set(xlabel=f"{axe} (mm)", ylabel="Intensité (niveaux)", title=f"Coupe selon {axe} - Profil1")
    a.legend(); a.grid(True)
fig.tight_layout()
savefig(fig, "laser_02_profils.png")
if __name__ == "__main__":
    plt.show()
