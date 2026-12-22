# -*- coding: utf-8 -*-
"""
Bloc Laser - Ensemble des images : w_x(z), w_y(z), puis w0 et M^2 par moindres carrés.

Une SEULE boucle for (consigne de l'énoncé) : celle sur les 15 images.
"""
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit

from laser_utils import (LAMBDA, PIXEL, barycentre, gauss, initial_guess_gauss,
                         rayon, rayon_z0, read_image, read_positions, savefig)

z, noms = read_positions()
print('z :', z)# z en mètres
n = len(noms)
wx, wy = np.zeros(n), np.zeros(n)
sx, sy = np.zeros(n), np.zeros(n)               # erreurs statistiques de curve_fit
u = np.arange(500) * PIXEL

for k, nom in enumerate(noms):                  # <- l'unique boucle for
    image = read_image(nom)
    x_bary, y_bary = barycentre(image)
    ix, iy = int(round(x_bary)), int(round(y_bary))
    for profil, w, s in ((image[iy, :], wx, sx), (image[:, ix], wy, sy)):
        popt, pcov = curve_fit(gauss, u, profil, p0=initial_guess_gauss(u, profil))
        w[k], s[k] = abs(popt[3]), np.sqrt(pcov[3, 3])

print("   z (mm)   w_x (um)   w_y (um)   sigma_stat (um)")
for k in range(n):
    print(f"  {z[k]*1e3:6.0f}   {wx[k]*1e6:8.2f}   {wy[k]*1e6:8.2f}   {sx[k]*1e6:6.2f}")

# --- Validation de la chaîne d'ajustement w(z) sur données synthétiques -----------------------
rng = np.random.default_rng(1)
w_vrai = rayon(z, 80e-6, 1.3) * (1 + rng.normal(0, 0.01, n))
p_test, _ = curve_fit(rayon, z, w_vrai, p0=[w_vrai.min(), 1.0])
print(f"Test synthétique : vrais (w0 = 80 um, M2 = 1.30) -> ajustés ({p_test[0]*1e6:.1f} um, {p_test[1]:.2f})")

# --- Ajustement de l'énoncé : waist supposé en z = 0 --------------------------------------------
resultats = {}
for axe, w in (("x", wx), ("y", wy)):
    p0 = [w.min(), 1.0]                          # w0 ~ plus petit rayon mesuré ; M2 ~ 1
    popt, pcov = curve_fit(rayon, z, w, p0=p0)
    sd = np.sqrt(np.diag(pcov))
    corr = pcov[0, 1] / (sd[0] * sd[1])
    residu = w - rayon(z, *popt)
    # divergence theta = M2 lambda / (pi w0) et incertitude par propagation (covariance !)
    theta = popt[1] * LAMBDA / (np.pi * popt[0])
    var_rel = (sd[1] / popt[1]) ** 2 + (sd[0] / popt[0]) ** 2 - 2 * pcov[0, 1] / (popt[0] * popt[1])
    s_theta = theta * np.sqrt(max(var_rel, 0.0))
    resultats[axe] = popt
    print(f"Axe {axe} (waist fixé en z=0) : w0 = {popt[0]*1e6:.1f} +/- {sd[0]*1e6:.1f} um ; "
          f"M2 = {popt[1]:.3f} +/- {sd[1]:.3f} ; corr(w0, M2) = {corr:.3f}")
    print(f"    résidu rms = {residu.std()*1e6:.1f} um (>> erreurs statistiques de 0.1-3 um : défaut de modèle) ; "
          f"theta = {theta*1e3:.2f} +/- {s_theta*1e3:.2f} mrad")

# --- Waist libre : le modèle suppose z = 0 au waist, ce que les données contredisent -----------------
for axe, w in (("x", wx), ("y", wy)):
    p0 = [resultats[axe][0], resultats[axe][1], 0.0]
    popt, pcov = curve_fit(rayon_z0, z, w, p0=p0)
    sd = np.sqrt(np.diag(pcov))
    residu = w - rayon_z0(z, *popt)
    print(f"Axe {axe} (z0 libre)         : w0 = {popt[0]*1e6:.1f} +/- {sd[0]*1e6:.1f} um ; "
          f"M2 = {popt[1]:.3f} +/- {sd[1]:.3f} ; z0 = {popt[2]*1e3:+.2f} +/- {sd[2]*1e3:.2f} mm ; "
          f"résidu rms = {residu.std()*1e6:.1f} um")
    resultats[axe + "_z0"] = popt

# --- Waist libre ET pondération : une erreur RELATIVE à peu près constante sur w ------------------------------
# Les erreurs statistiques de w croissent avec w (0.07 um à 84 um, 3.3 um à 775 um) : un ajustement non
# pondéré laisse les grands z (grands w) dominer. On pondère avec sigma_w = 1 % de w et on met à l'échelle
# l'incertitude par sqrt(chi2 réduit) pour tenir compte de la dispersion RÉELLE (erreur de modèle comprise).
for axe, w in (("x", wx), ("y", wy)):
    sig = 0.01 * w
    popt, pcov = curve_fit(rayon_z0, z, w, p0=[w.min(), 1.3, 0.0], sigma=sig, absolute_sigma=True)
    chi2_red = np.sum(((w - rayon_z0(z, *popt)) / sig) ** 2) / (w.size - 3)
    sd = np.sqrt(np.diag(pcov) * chi2_red)
    resultats[axe + "_pond"] = popt
    print(f"Axe {axe} (z0 libre, pondéré) : w0 = {popt[0]*1e6:.1f} +/- {sd[0]*1e6:.1f} um ; M2 = {popt[1]:.3f} +/- {sd[1]:.3f} ; "
          f"z0 = {popt[2]*1e3:+.2f} +/- {sd[2]*1e3:.2f} mm ; chi2 réduit = {chi2_red:.1f} "
          f"=> dispersion réelle ~ {100*np.sqrt(chi2_red)*0.01:.1f} % de w")

# --- Forme close : w^2(z) = c0 + c1 z + c2 z^2 (régression LINÉAIRE pondérée, sans p0) -----------------------
#     w^2 = w0^2 + theta^2 (z - z0)^2 avec theta = M2 lambda / (pi w0)  =>  M2 = pi w0 theta / lambda
for axe, w in (("x", wx), ("y", wy)):
    W2 = w ** 2
    poids = 1.0 / W2                        # sigma(w^2) = 2 w sigma_w ∝ w^2  =>  lignes divisées par w^2
    J = np.column_stack([np.ones_like(z), z, z ** 2])
    c, *_ = np.linalg.lstsq(J * poids[:, None], W2 * poids, rcond=None)
    z0 = -c[1] / (2 * c[2]); w0 = np.sqrt(c[0] - c[1] ** 2 / (4 * c[2])); theta = np.sqrt(c[2])
    print(f"Axe {axe} (forme close, pondérée) : w0 = {w0*1e6:.1f} um ; M2 = {np.pi*w0*theta/LAMBDA:.3f} ; "
          f"z0 = {z0*1e3:+.2f} mm ; theta = {theta*1e3:.2f} mrad")
    # même régression SANS pondération : l'ordonnée à l'origine peut devenir négative
    c_nw, *_ = np.linalg.lstsq(J, W2, rcond=None)
    w02_nw = c_nw[0] - c_nw[1] ** 2 / (4 * c_nw[2])
    print(f"    sans pondération : w0^2 = {w02_nw:.3e} m^2 -> {'IMPOSSIBLE (négatif)' if w02_nw < 0 else 'w0 = %.1f um' % (np.sqrt(w02_nw)*1e6)}")

# --- Conditionnement : que fait curve_fit sans p0 ? ----------------------------------------------------
# Pour la fonction ``rayon`` à DEUX paramètres, p0 = [1, 1] (w0 = 1 m !) converge ici vers le même
# minimum que p0 raisonné : on ne peut PAS en conclure que p0 est anodin (il est critique pour
# l'ajustement gaussien des profils, voir laser_02) ; on vérifie, on ne généralise pas.
try:
    p_def, _ = curve_fit(rayon, z, wx)           # p0 = [1, 1]
    meme = np.allclose(p_def, resultats["x"], rtol=1e-3)
    print(f"p0 par défaut : w0 = {p_def[0]*1e6:.1f} um, M2 = {p_def[1]:.3f} -> "
          f"{'même minimum que p0 raisonné' if meme else 'minimum DIFFÉRENT'}")
except RuntimeError:
    print("p0 par défaut : ÉCHEC de la convergence")

# --- Figure ---------------------------------------------------------------------------------------------
zz = np.linspace(z.min(), z.max(), 400)
fig, ax = plt.subplots(1, 2, figsize=(11, 4), sharey=True)
for a, axe, w in zip(ax, "xy", (wx, wy)):
    a.scatter(z * 1e3, w * 1e6, label="mesures")
    a.plot(zz * 1e3, rayon(zz, *resultats[axe]) * 1e6, "r", label="z0 = 0 (énoncé)")
    a.plot(zz * 1e3, rayon_z0(zz, *resultats[axe + "_z0"]) * 1e6, "g--", label="z0 libre")
    a.plot(zz * 1e3, rayon_z0(zz, *resultats[axe + "_pond"]) * 1e6, "m:", label="z0 libre, pondéré")
    a.set(xlabel="z (mm)", title=f"Rayon selon {axe}")
    a.grid(True); a.legend()
ax[0].set_ylabel("w (um)")
fig.tight_layout()
savefig(fig, "laser_03_rayon_vs_z.png")
if __name__ == "__main__":
    plt.show()
