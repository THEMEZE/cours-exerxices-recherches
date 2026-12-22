# -*- coding: utf-8 -*-
"""
Bloc Laser - Vérification numérique des DÉMONSTRATIONS du TD04 (niveau ENS / X).

1. Loi de propagation des moments : sigma_x^2(z) = s0 + 2 z C/k0 + (z/k0)^2 sigma_k^2 pour un champ
   QUELCONQUE (HG_2 avec courbure, super-gaussienne, gaussienne avec courbure), par propagation
   exacte dans l'espace de Fourier (équation paraxiale).
2. Invariant I = sigma_x^2 sigma_k^2 - C^2 >= 1/4 (Robertson-Schrödinger), égalité pour la gaussienne.
3. M^2 = 2 sqrt(I) : HG_m -> 2m+1.
4. Récurrence de Laguerre u L_p = -(p+1) L_{p+1} + (2p+a+1) L_p - (p+a) L_{p-1}.
5. Modes LG : <r^2> = (w^2/2)(2p+|l|+1) ET M^2_x = 2p+|l|+1 (spectre par FFT 2D).
Unités : k0 = 1 (la distance z est alors en unités de k0 w^2).
"""
import numpy as np
from numpy.polynomial.hermite import hermval
from scipy.special import eval_genlaguerre

# ---------------------------------------------------------------- 1D
N = 2 ** 14
x = np.linspace(-60, 60, N, endpoint=False)
dx = x[1] - x[0]
k = 2 * np.pi * np.fft.fftfreq(N, dx)


def hg(m, w=1.0):
    c = np.zeros(m + 1); c[m] = 1.0
    return hermval(np.sqrt(2) * x / w, c) * np.exp(-x ** 2 / w ** 2)


def moments(psi):
    """sigma_x^2, sigma_k^2, C = covariance symétrisée Re<(x-xb)(k-kb)>."""
    intensity = np.abs(psi) ** 2; intensity /= intensity.sum()
    xb = (x * intensity).sum(); sx2 = ((x - xb) ** 2 * intensity).sum()
    spec = np.fft.fft(psi)
    j = np.abs(spec) ** 2; j /= j.sum()
    kb = (k * j).sum(); sk2 = ((k - kb) ** 2 * j).sum()
    kpsi = np.fft.ifft(k * spec)
    C = np.real(((x - xb) * np.conj(psi) * (kpsi - kb * psi)).sum() / (np.abs(psi) ** 2).sum())
    return sx2, sk2, C


def propagate(psi, z):
    return np.fft.ifft(np.fft.fft(psi) * np.exp(-1j * z * k ** 2 / 2))


cas = {"HG_2 avec courbure": hg(2) * np.exp(1j * 0.15 * x ** 2),
       "super-gaussienne avec courbure": np.exp(-(x / 3.0) ** 4) * np.exp(1j * 0.05 * x ** 2),
       "gaussienne avec courbure": np.exp(-x ** 2 / 4) * np.exp(1j * 0.2 * x ** 2)}
print("1-3. Loi quadratique, invariant, M^2 (1D)")
for nom, psi0 in cas.items():
    sx2, sk2, C = moments(psi0)
    inv = sx2 * sk2 - C ** 2
    zs = np.array([-6, -2, 0, 3, 8.0])
    mesure = np.array([moments(propagate(psi0, z))[0] for z in zs])
    pred = sx2 + 2 * zs * C + zs ** 2 * sk2
    inv_z = [moments(propagate(psi0, z))[0] * sk2 - (moments(propagate(psi0, z))[2]) ** 2 for z in zs]
    z0 = -C / sk2
    print(f"   {nom:32s}: écart relatif max à la loi quadratique = {np.max(np.abs(mesure - pred) / pred):.1e} ; "
          f"invariant = {inv:.6f} (>= 0.25) ; invariance à z quelconque : écart relatif max {np.max(np.abs(np.array(inv_z) - inv))/inv:.1e} ; "
          f"M^2 = {2*np.sqrt(inv):.4f} ; col en z0 = {z0:+.3f}")
    assert np.max(np.abs(mesure - pred) / pred) < 1e-8 and inv >= 0.25 - 1e-9
    assert np.max(np.abs(np.array(inv_z) - inv)) / inv < 1e-4   # tolérance relative : discrétisation (fenêtre finie)
    # largeur au col : sigma_0^2 = sx2 - C^2/sk2
    assert abs(moments(propagate(psi0, z0))[0] - (sx2 - C ** 2 / sk2)) < 1e-9
print("   M^2 de HG_m (sans courbure) :", [round(float(2 * np.sqrt(np.prod(moments(hg(m) + 0j)[:2]) - moments(hg(m) + 0j)[2] ** 2)), 4) for m in range(4)])

# ---------------------------------------------------------------- Laguerre
u = np.linspace(0, 12, 7)
for p in (1, 2, 3):
    for a in (0, 1, 2):
        lhs = u * eval_genlaguerre(p, a, u)
        rhs = -(p + 1) * eval_genlaguerre(p + 1, a, u) + (2 * p + a + 1) * eval_genlaguerre(p, a, u) - (p + a) * eval_genlaguerre(p - 1, a, u)
        assert np.allclose(lhs, rhs)
print("4. Récurrence de Laguerre vérifiée (p <= 3, alpha <= 2)")

# ---------------------------------------------------------------- LG 2D
W = 1.0
M, Lh = 512, 8.0
xs = np.linspace(-Lh, Lh, M, endpoint=False) * W
X, Y = np.meshgrid(xs, xs)
R, PHI = np.hypot(X, Y), np.arctan2(Y, X)
dxx = xs[1] - xs[0]
kk = 2 * np.pi * np.fft.fftfreq(M, dxx)
KX, KY = np.meshgrid(kk, kk)


def lg(p, l):
    f = (np.sqrt(2) * R / W) ** abs(l) * eval_genlaguerre(p, abs(l), 2 * R ** 2 / W ** 2) * np.exp(-R ** 2 / W ** 2) * np.exp(1j * l * PHI)
    return f / np.sqrt((np.abs(f) ** 2).sum())


print("5. Modes LG : <r^2>/(w^2/2) = 2p+|l|+1 et M^2_x = 2 sqrt(sigma_x^2 sigma_kx^2 - C_xx^2)")
for p, l in [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (2, 0), (2, 3)]:
    f = lg(p, l)
    inten = np.abs(f) ** 2
    r2 = (R ** 2 * inten).sum() / inten.sum()
    sx2 = (X ** 2 * inten).sum() / inten.sum()
    spec = np.fft.fft2(f)
    j = np.abs(spec) ** 2; j /= j.sum()
    skx2 = (KX ** 2 * j).sum()
    # covariance x-kx symétrisée (nulle au col pour un mode à phase radiale nulle)
    kxf = np.fft.ifft2(KX * spec)
    C = np.real((X * np.conj(f) * kxf).sum() / (np.abs(f) ** 2).sum())
    n = 2 * p + abs(l) + 1
    m2x = 2 * np.sqrt(sx2 * skx2 - C ** 2)
    print(f"   LG_{p}^{l}: <r^2>/(w^2/2) = {r2/(W**2/2):.5f} (attendu {n}) ; M^2_x = {m2x:.5f} (attendu {n})")
    assert abs(r2 / (W ** 2 / 2) - n) < 1e-3 and abs(m2x - n) < 1e-3
print("Toutes les démonstrations sont confirmées numériquement.")
