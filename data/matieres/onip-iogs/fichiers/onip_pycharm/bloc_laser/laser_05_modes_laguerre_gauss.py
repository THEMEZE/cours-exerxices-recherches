# -*- coding: utf-8 -*-
"""
Bloc Laser - "Pour aller encore plus loin" : modes de Laguerre-Gauss et D4-sigma.

Mode LG_p^l dans le plan du waist (z = 0), rayon de col w :
    E_p^l(r, phi) = C_p^l (sqrt(2) r / w)^|l| L_p^|l|(2 r^2 / w^2) exp(-r^2 / w^2) exp(i l phi)
avec L_p^a les polynômes de Laguerre généralisés et C_p^l tel que  integrale |E|^2 dA = 1.

Résultats analytiques servant de validation (second moment, mode seul) :
    <r^2> = (w^2 / 2) (2p + |l| + 1)   =>   D4sigma_x = D4sigma_y = 2 w sqrt(2p + |l| + 1)
Le facteur M^2 d'un mode LG_p^l vaut 2p + |l| + 1.
Pour HG_10 (x exp(-r^2/w^2)) :  D4sigma_x = 2 w sqrt(3),  D4sigma_y = 2 w.
"""
import matplotlib.pyplot as plt
import numpy as np
from scipy.special import eval_genlaguerre

from laser_utils import savefig

W = 1.0                                           # rayon de col (unité arbitraire)
N, L = 801, 8.0                                   # points par côté, demi-largeur de la fenêtre (en w)
x = np.linspace(-L, L, N) * W
X, Y = np.meshgrid(x, x)
R, PHI = np.hypot(X, Y), np.arctan2(Y, X)
dA = (x[1] - x[0]) ** 2


def laguerre(n, alpha, t):
    """
    Polynôme de Laguerre généralisé L_n^alpha(t) par la récurrence à trois termes
        (k+1) L_{k+1} = (2k + 1 + alpha - t) L_k - (k + alpha) L_{k-1},
        L_0 = 1,  L_1 = 1 + alpha - t.
    Stable pour les petits n ; comparé à scipy.special.eval_genlaguerre ci-dessous.
    """
    previous, current = np.ones_like(t), 1.0 + alpha - t
    if n == 0:
        return previous
    for k in range(1, n):
        previous, current = current, ((2 * k + 1 + alpha - t) * current - (k + alpha) * previous) / (k + 1)
    return current


# --- Validation du polynôme de Laguerre --------------------------------------------------------------
t_test = np.linspace(0, 10, 50)
for n in range(5):
    for alpha in (0, 1, 2):
        assert np.allclose(laguerre(n, alpha, t_test), eval_genlaguerre(n, alpha, t_test), rtol=1e-10, atol=1e-10)
print("Polynômes de Laguerre : récurrence = scipy.special.eval_genlaguerre (n <= 4, alpha <= 2)")


def lg_mode(p, l):
    """Champ complexe LG_p^l normalisé (intégrale de |E|^2 = 1 sur la grille)."""
    u = 2 * R ** 2 / W ** 2
    field = (np.sqrt(2) * R / W) ** abs(l) * laguerre(p, abs(l), u) * np.exp(-R ** 2 / W ** 2) * np.exp(1j * l * PHI)
    return field / np.sqrt((np.abs(field) ** 2).sum() * dA)


def d4sigma_xy(intensity):
    """D4sigma selon x et y (axes de la grille) et centroïde, par les moments d'ordre 2."""
    total = intensity.sum()
    xc, yc = (X * intensity).sum() / total, (Y * intensity).sum() / total
    vx = ((X - xc) ** 2 * intensity).sum() / total
    vy = ((Y - yc) ** 2 * intensity).sum() / total
    return 4 * np.sqrt(vx), 4 * np.sqrt(vy), xc, yc


print("1. Modes purs : D4sigma_x mesuré vs 2 w sqrt(2p+|l|+1)")
for p, l in [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (2, 0)]:
    dx, dy, *_ = d4sigma_xy(np.abs(lg_mode(p, l)) ** 2)
    theo = 2 * W * np.sqrt(2 * p + abs(l) + 1)
    print(f"   LG_{p}^{l:+d} : D4sigma_x = {dx:.5f}, D4sigma_y = {dy:.5f} ; théorie = {theo:.5f} ; M^2 = {2*p+abs(l)+1}")
    assert abs(dx - theo) / theo < 1e-4 and abs(dy - theo) / theo < 1e-4

print("2. Superpositions (amplitudes c1, c2 ; phase relative phi)")
e00, e01, em1, e10 = lg_mode(0, 0), lg_mode(0, 1), lg_mode(0, -1), lg_mode(1, 0)
# (a) LG_0^1 + LG_0^-1 = mode "HG_10" (deux lobes selon x) : l'intensité n'est PAS à symétrie de révolution
hg10 = (e01 + em1) / np.sqrt(2)
dx, dy, *_ = d4sigma_xy(np.abs(hg10) ** 2)
print(f"   (LG_0^1 + LG_0^-1)/sqrt2 : D4sigma_x = {dx:.4f} (théorie 2 w sqrt3 = {2*np.sqrt(3):.4f}) ; D4sigma_y = {dy:.4f} (théorie 2 w = 2.0000)")
assert abs(dx - 2 * np.sqrt(3)) < 1e-3 and abs(dy - 2.0) < 1e-3
# (b) LG_0^0 + c LG_0^1 : modes de même p mais l différents -> les termes croisés disparaissent dans <r^2>
print("   LG_0^0 + a LG_0^1 e^{i phi} : D4sigma_x et _y selon la phase (a = 1) :")
for phi in (0.0, np.pi / 2, np.pi):
    field = (e00 + np.exp(1j * phi) * e01) / np.sqrt(2)
    dx, dy, xc, yc = d4sigma_xy(np.abs(field) ** 2)
    print(f"      phi = {phi:4.2f} rad : D4sigma_x = {dx:.4f}, D4sigma_y = {dy:.4f} ; centroïde = ({xc:+.3f}, {yc:+.3f})")
# (c) LG_0^0 + c LG_1^0 : même l, p différents -> termes croisés NON nuls
print("   LG_0^0 + a LG_1^0 e^{i phi} (même l) : D4sigma selon la phase (a = 1) :")
for phi in (0.0, np.pi / 2, np.pi):
    field = (e00 + np.exp(1j * phi) * e10) / np.sqrt(2)
    dx, dy, *_ = d4sigma_xy(np.abs(field) ** 2)
    print(f"      phi = {phi:4.2f} rad : D4sigma = {dx:.4f}")

fig, ax = plt.subplots(1, 4, figsize=(13, 3.4))
for a, (champ, titre) in zip(ax, [(e00, "LG$_0^0$"), (e01, "LG$_0^1$"), (hg10, "(LG$_0^1$+LG$_0^{-1}$)/$\\sqrt{2}$"),
                                  ((e00 + e01) / np.sqrt(2), "LG$_0^0$ + LG$_0^1$")]):
    a.imshow(np.abs(champ) ** 2, extent=[-L, L, -L, L], cmap="inferno"); a.set_title(titre); a.set_xlabel("x / w")
fig.tight_layout()
savefig(fig, "laser_05_modes_LG.png")
if __name__ == "__main__":
    plt.show()
