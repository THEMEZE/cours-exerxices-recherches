# -*- coding: utf-8 -*-
"""
Bloc Laser - Analyse critique et méthode D4-sigma.

1. Effet d'un fond non nul (barycentre, ajustement gaussien, D4sigma).
2. Effet d'une ellipse inclinée : largeur d'une coupe selon x ou y vs axes principaux.
3. D4sigma (moments d'ordre 2, ISO 11146) avec orientation, validé sur une ellipse
   synthétique de paramètres connus, puis appliqué aux 15 images.

Relations utilisées pour I(x,y) ~ exp(-2 (x'^2/a^2 + y'^2/b^2)) (axes principaux x', y' tournés de theta) :
  variances principales sigma_a^2 = a^2/4, sigma_b^2 = b^2/4  =>  D4sigma = 4 sigma = 2a (resp. 2b) ;
  coupe par le centre le long de x : w_cut = 1 / sqrt(cos^2(theta)/a^2 + sin^2(theta)/b^2).
"""
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit

from laser_utils import (PIXEL, barycentre, gauss, initial_guess_gauss, rayon_z0, read_image,
                         read_positions, savefig)


def moments(image, x0=0, y0=0):
    """Centroïde et matrice de covariance (moments centrés d'ordre 2) d'une image I[y, x]."""
    ny, nx = image.shape
    X, Y = np.meshgrid(np.arange(nx) + x0, np.arange(ny) + y0)
    total = image.sum()
    xc, yc = (X * image).sum() / total, (Y * image).sum() / total
    vxx = ((X - xc) ** 2 * image).sum() / total
    vyy = ((Y - yc) ** 2 * image).sum() / total
    vxy = ((X - xc) * (Y - yc) * image).sum() / total
    return xc, yc, vxx, vyy, vxy


def centre_robuste(image):
    """Centre du faisceau = centre de la zone >= 50 % du maximum (insensible au fond et aux ailes)."""
    ys, xs = np.where(image >= 0.5 * image.max())
    return xs.mean(), ys.mean()


def fond_bords(image, largeur=10):
    """Niveau de fond = moyenne d'une couronne de ``largeur`` pixels au bord (le faisceau n'y est pas)."""
    return np.concatenate([image[:largeur].ravel(), image[-largeur:].ravel(),
                           image[:, :largeur].ravel(), image[:, -largeur:].ravel()]).mean()


def d4sigma(image, demi_cote=None, n_iter=10, facteur_roi=1.5, retirer_fond=True):
    """
    D4-sigma dans une fenêtre d'intégration carrée, avec retrait du fond.

    - ``demi_cote`` fixé (en pixels) : fenêtre FIXE centrée sur le centre robuste (sert à étudier la
      sensibilité à la fenêtre) ;
    - ``demi_cote=None`` : procédure itérative de type ISO 11146 : fenêtre de côté 3 x D4sigma
      (demi-côté ``facteur_roi`` x D4sigma) centrée sur le centroïde, recalculée ``n_iter`` fois à
      partir d'une fenêtre initiale de demi-côté 100 px.
    Retourne (rayon grand axe, rayon petit axe) en pixels (= 2 sigma = D4sigma/2), angle du grand axe
    par rapport à x (rad), centroïde, fenêtre (x_lo, x_hi, y_lo, y_hi).
    """
    img = image.astype(float) - (fond_bords(image) if retirer_fond else 0.0)
    ny, nx = img.shape
    xc, yc = centre_robuste(image)
    demi = 100.0 if demi_cote is None else demi_cote
    for _ in range(1 if demi_cote is not None else n_iter):
        x_lo, x_hi = max(int(xc - demi), 0), min(int(xc + demi) + 1, nx)
        y_lo, y_hi = max(int(yc - demi), 0), min(int(yc + demi) + 1, ny)
        xc, yc, vxx, vyy, vxy = moments(img[y_lo:y_hi, x_lo:x_hi], x_lo, y_lo)
        valeurs = np.linalg.eigvalsh(np.array([[vxx, vxy], [vxy, vyy]]))
        demi = facteur_roi * 4 * np.sqrt(max(valeurs.max(), 1e-12))
    theta = 0.5 * np.arctan2(2 * vxy, vxx - vyy)
    return (2 * np.sqrt(max(valeurs.max(), 0.0)), 2 * np.sqrt(max(valeurs.min(), 0.0)),
            theta, (xc, yc), (x_lo, x_hi, y_lo, y_hi))


# =================== 1. Fond non nul ===================================================================
image = read_image("Profil1.tif")
xb0, yb0 = barycentre(image)
print("1. Fond non nul (Profil1 + offset constant)")
u = np.arange(500) * PIXEL
iy = int(round(yb0))
for offset in (0, 5, 20):
    img = image + offset
    xb, yb = barycentre(img)
    po, _ = curve_fit(gauss, u, img[iy, :], p0=initial_guess_gauss(u, img[iy, :]))
    print(f"   offset = {offset:2d} : barycentre = ({xb:.2f}, {yb:.2f}) px [décalage {np.hypot(xb-xb0, yb-yb0):.2f} px] ; "
          f"w_x (fit, A libre) = {abs(po[3])*1e6:.2f} um ; A = {po[0]:.2f}")
# modèle : le barycentre est tiré vers le centre (249.5, 249.5) de l'image (fond uniforme)
S = image.sum(); N = image.size
for offset in (5, 20):
    xb_th = (S * xb0 + offset * N * 249.5) / (S + offset * N)
    print(f"   offset = {offset:2d} : barycentre prévu par le modèle (fond uniforme) = {xb_th:.2f} px")
d_nobg = d4sigma(image + 20, retirer_fond=False)
d_bg = d4sigma(image + 20, retirer_fond=True)
print(f"   D4sigma/2 (offset 20) sans retrait du fond : {d_nobg[0]*PIXEL*1e6:.0f} um ; "
      f"avec retrait (bords) : {d_bg[0]*PIXEL*1e6:.0f} um ; référence sans offset : "
      f"{d4sigma(image)[0]*PIXEL*1e6:.0f} um")

# --- Cas réel : Profil5ini.tif (fond ~1.4 partout) contre Profil5.tif (fond partiellement retiré) ---------
print("   Cas réel : Profil5ini.tif / Profil5.tif (même faisceau, fonds différents)")
for nom in ("Profil5ini.tif", "Profil5.tif"):
    im = read_image(nom)
    xb, yb = barycentre(im)
    xr, yr = centre_robuste(im)
    ix_r, iy_r = int(round(xr)), int(round(yr))
    po, _ = curve_fit(gauss, u, im[iy_r, :], p0=initial_guess_gauss(u, im[iy_r, :]))
    print(f"   {nom:15s}: barycentre = ({xb:6.1f}, {yb:6.1f}) ; centre robuste (>= 50 % max) = ({xr:6.1f}, {yr:6.1f}) ; "
          f"ajustement : A = {po[0]:.2f}, w_x = {abs(po[3])*1e6:.1f} um")
    # conséquence sur w_y : coupe verticale passant par x_bary (biaisé) ou par le centre robuste
    for etiq, col in (("colonne x_bary", int(round(xb))), ("colonne du centre robuste", ix_r)):
        pv, _ = curve_fit(gauss, u, im[:, col], p0=initial_guess_gauss(u, im[:, col]))
        print(f"        coupe verticale par la {etiq:26s} (x = {col}) : w_y = {abs(pv[3])*1e6:7.1f} um")

# =================== 2-3. Ellipse inclinée synthétique ================================================
print("2-3. Ellipse synthétique : a = 60 px, b = 90 px (axe b le plus grand), theta = 30 deg")
a_v, b_v, th = 60.0, 90.0, np.deg2rad(30.0)
Y, X = np.mgrid[0:500, 0:500]
xp = (X - 250) * np.cos(th) + (Y - 250) * np.sin(th)
yp = -(X - 250) * np.sin(th) + (Y - 250) * np.cos(th)
synth = 200 * np.exp(-2 * (xp ** 2 / a_v ** 2 + yp ** 2 / b_v ** 2))
w1, w2, ang, c, _ = d4sigma(synth, retirer_fond=False, facteur_roi=3.0)
print(f"   D4sigma/2 : {w1:.2f} et {w2:.2f} px (vrais : 90 et 60) ; angle du grand axe / x = {np.rad2deg(ang):.1f} deg "
      f"(vrai : axe b à 30 + 90 = 120 deg, soit -60 deg modulo 180) ; centroïde = ({c[0]:.2f}, {c[1]:.2f})")
assert abs(w1 - 90) < 0.5 and abs(w2 - 60) < 0.5
coupe_x = synth[250, :]
coupe_y = synth[:, 250]
for nom, cp in (("x", coupe_x), ("y", coupe_y)):
    po, _ = curve_fit(gauss, np.arange(500.0), cp, p0=initial_guess_gauss(np.arange(500.0), cp))
    print(f"   coupe selon {nom} : w ajusté = {abs(po[3]):.2f} px", end="")
    c2, s2 = np.cos(th) ** 2, np.sin(th) ** 2
    th_ = 1 / np.sqrt(c2 / a_v ** 2 + s2 / b_v ** 2) if nom == "x" else 1 / np.sqrt(s2 / a_v ** 2 + c2 / b_v ** 2)
    print(f" | formule 1/sqrt(cos^2/a^2 + sin^2/b^2) = {th_:.2f} px")
    assert abs(abs(po[3]) - th_) < 0.1
print("   => une coupe selon x ou y ne donne ni a ni b : c'est une combinaison en 1/w^2 pondérée par cos^2 et sin^2 (biais d'orientation).")

# =================== 2b. Sensibilité du D4sigma à la fenêtre (images réelles) =========================
print("2b. Sensibilité à la fenêtre d'intégration : rayon D4sigma/2 (um) du grand axe, Profil7 (z = 0)")
im7 = read_image("Profil7.tif")
w_fit7 = None
for demi in (30, 40, 60, 90, 130, 200, 249):
    w_a, w_b, *_ = d4sigma(im7, demi_cote=demi)
    print(f"   fenêtre ±{demi:3d} px : grand axe = {w_a*PIXEL*1e6:7.1f} um, petit axe = {w_b*PIXEL*1e6:7.1f} um")
w_iso = d4sigma(im7)
print(f"   procédure itérative (3 x D4sigma) : {w_iso[0]*PIXEL*1e6:.1f} / {w_iso[1]*PIXEL*1e6:.1f} um ; "
      f"à comparer à l'ajustement gaussien : w_x = 84.1 um, w_y = 84.5 um")

# =================== 3. D4sigma sur les 15 images : protocole à fenêtre fixe =======================
# La procédure itérative diverge en présence du halo (voir 2b). Protocole retenu, REPRODUCTIBLE :
#  1. w_fit = plus grand des deux rayons gaussiens ajustés (étape précédente) ;
#  2. fenêtre carrée fixe de demi-côté 2.5 w_fit = 5 sigma : la troncature d'une gaussienne y est
#     négligeable, mais l'essentiel du halo est exclu ;
#  3. fond = moyenne des pixels d'une couronne de 15 px juste à l'extérieur de la fenêtre ;
#  4. si la fenêtre sort de l'image (faisceau trop grand pour le capteur), le D4sigma est déclaré
#     NON APPLICABLE pour cette image.
def d4sigma_fenetre_fixe(image, w_px, k=2.5, couronne=15):
    xc, yc = centre_robuste(image)
    demi = int(round(k * w_px))
    x_lo, x_hi, y_lo, y_hi = int(xc - demi), int(xc + demi) + 1, int(yc - demi), int(yc + demi) + 1
    if x_lo < 0 or y_lo < 0 or x_hi > image.shape[1] or y_hi > image.shape[0]:
        return None                                              # fenêtre hors capteur
    Y, X = np.mgrid[0:image.shape[0], 0:image.shape[1]]
    dedans = (X >= x_lo) & (X < x_hi) & (Y >= y_lo) & (Y < y_hi)
    externe = (X >= x_lo - couronne) & (X < x_hi + couronne) & (Y >= y_lo - couronne) & (Y < y_hi + couronne)
    if not (externe & ~dedans).any():
        return None
    fond = image[externe & ~dedans].mean()
    _, _, vxx, vyy, vxy = moments(image[y_lo:y_hi, x_lo:x_hi] - fond, x_lo, y_lo)
    valeurs = np.linalg.eigvalsh(np.array([[vxx, vxy], [vxy, vyy]]))
    return (2 * np.sqrt(valeurs.max()), 2 * np.sqrt(valeurs.min()),
            0.5 * np.arctan2(2 * vxy, vxx - vyy), fond)


z, noms = read_positions()
u = np.arange(500) * PIXEL
print("3. D4sigma (protocole à fenêtre fixe 2.5 w_fit)")
print("   z (mm)  w_fit x/y (um)   D4s/2 grand (um)  petit (um)  ellipticité  angle (deg)  fond")
valides, w_maj, w_min, angles = [], [], [], []
for k, nom in enumerate(noms):
    image = read_image(nom)
    xb, yb = barycentre(image)
    ix, iy = int(round(xb)), int(round(yb))
    wf = []
    for profil in (image[iy, :], image[:, ix]):
        po, _ = curve_fit(gauss, u, profil, p0=initial_guess_gauss(u, profil))
        wf.append(abs(po[3]) / PIXEL)
    res = d4sigma_fenetre_fixe(image, max(wf))
    if res is None:
        print(f"  {z[k]*1e3:6.0f}   {wf[0]*PIXEL*1e6:6.1f}/{wf[1]*PIXEL*1e6:6.1f}   NON APPLICABLE : fenêtre 2.5 w hors du capteur (faisceau trop grand ou décentré ; w = {max(wf):.0f} px)")
        continue
    a_, b_, ang, fond = res
    valides.append(k); w_maj.append(a_ * PIXEL); w_min.append(b_ * PIXEL); angles.append(np.rad2deg(ang))
    print(f"  {z[k]*1e3:6.0f}   {wf[0]*PIXEL*1e6:6.1f}/{wf[1]*PIXEL*1e6:6.1f}   {a_*PIXEL*1e6:10.1f}   {b_*PIXEL*1e6:10.1f}   "
          f"{b_/a_:9.3f}   {np.rad2deg(ang):8.1f}   {fond:.2f}")
w_maj, w_min, zv = np.array(w_maj), np.array(w_min), z[valides]
print(f"   {len(valides)} images exploitables sur 15 (z de {zv.min()*1e3:.0f} à {zv.max()*1e3:.0f} mm)")
print("   M^2 par D4sigma (waist libre) sur les images exploitables :")
for nom, w in (("grand axe", w_maj), ("petit axe", w_min)):
    popt, pcov = curve_fit(rayon_z0, zv, w, p0=[w.min(), 1.3, 0.0])
    sd = np.sqrt(np.diag(pcov))
    print(f"   {nom} : w0 = {popt[0]*1e6:.1f} +/- {sd[0]*1e6:.1f} um ; M2 = {popt[1]:.3f} +/- {sd[1]:.3f} ; "
          f"z0 = {popt[2]*1e3:+.2f} +/- {sd[2]*1e3:.2f} mm ; résidu rms = {(w - rayon_z0(zv, *popt)).std()*1e6:.1f} um")

fig, ax = plt.subplots(1, 2, figsize=(11, 4))
ax[0].imshow(synth, cmap="inferno"); ax[0].set_title("Ellipse synthétique inclinée (a = 60, b = 90 px, 30°)")
ax[1].plot(zv * 1e3, w_maj * 1e6, "o-", label="grand axe (D4$\\sigma$/2)")
ax[1].plot(zv * 1e3, w_min * 1e6, "s-", label="petit axe (D4$\\sigma$/2)")
ax[1].set(xlabel="z (mm)", ylabel="rayon (um)", title="Rayons principaux par D4sigma"); ax[1].legend(); ax[1].grid(True)
fig.tight_layout()
savefig(fig, "laser_04_d4sigma.png")
if __name__ == "__main__":
    plt.show()
