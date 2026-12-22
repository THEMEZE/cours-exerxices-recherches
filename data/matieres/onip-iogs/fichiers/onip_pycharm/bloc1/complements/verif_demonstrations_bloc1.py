# -*- coding: utf-8 -*-
"""
Vérification numérique des démonstrations de niveau ENS / X ajoutées au Bloc 1.

1. Formule de Poisson (repliement) : sum_n x(n Te) e^{-2 i pi f n Te} = fe sum_m X(f - m fe)
   pour la gaussienne x(t) = exp(-pi t^2 / a^2), X(f) = a exp(-pi a^2 f^2).
2. Théorème de Gauss-Markov pour la droite : Var(estimateur linéaire sans biais) = sigma^2 (1/Sxx + ||d||^2).
3. Perte d'amplitude par fenêtrage (fuite spectrale) : |sinc(delta)| (rectangulaire) et
   |sinc(delta)/(1 - delta^2)| (Hann), niveaux des lobes secondaires.
"""
import numpy as np

# ---------------------------------------------------------------- 1. Poisson
a, Te = 1.7, 0.5
fe = 1 / Te
n = np.arange(-200, 201)
xs = np.exp(-np.pi * (n * Te) ** 2 / a ** 2)
print("1. Formule de Poisson (gaussienne) : |côté gauche - côté droit|")
for f in (0.3, 0.9, 1.7):
    lhs = (xs * np.exp(-2j * np.pi * f * n * Te)).sum()
    rhs = fe * sum(a * np.exp(-np.pi * a ** 2 * (f - m * fe) ** 2) for m in range(-30, 31))
    print(f"   f = {f}: {abs(lhs - rhs):.1e}")
    assert abs(lhs - rhs) < 1e-12
# repliement d'une sinusoïde : 1300 Hz échantillonnée à 2000 Hz -> -700 Hz
k = np.arange(40)
assert np.allclose(np.sin(2 * np.pi * 1300 * k / 2000), -np.sin(2 * np.pi * 700 * k / 2000))
# limite de Nyquist : x_k = A (-1)^k sin(phi)
phi = 0.7
assert np.allclose(np.sin(np.pi * k + phi), (-1.0) ** k * np.sin(phi))
print("   repliement 1300 Hz -> 700 Hz (signe -) et cas f = fe/2 : x_k = A(-1)^k sin(phi) vérifiés")

# ---------------------------------------------------------------- 2. Gauss-Markov
x = np.linspace(0, 10, 20)
Sxx = ((x - x.mean()) ** 2).sum()
c_mco = (x - x.mean()) / Sxx                       # coefficients des moindres carrés pour la pente
rng = np.random.default_rng(0)
A = np.vstack([np.ones(20), x])
print("2. Gauss-Markov : somme c_i^2 - 1/Sxx = ||c - c_MCO||^2 pour des estimateurs linéaires sans biais quelconques")
for _ in range(3):
    d = rng.normal(size=20)
    d = d - A.T @ np.linalg.solve(A @ A.T, A @ d)  # d dans le noyau des contraintes : sum d = 0 et sum d x = 0
    c = c_mco + d
    assert abs(c.sum()) < 1e-12 and abs(c @ x - 1) < 1e-12          # sans biais pour la pente
    print(f"   {(c**2).sum() - 1/Sxx:.6f} = {(d**2).sum():.6f}")
    assert abs((c ** 2).sum() - 1 / Sxx - (d ** 2).sum()) < 1e-12
# estimateur "deux points" (y_20 - y_1)/(x_20 - x_1) : variance 2 sigma^2/(delta x)^2
var2 = 2 / (x[-1] - x[0]) ** 2
rng = np.random.default_rng(3)
y = 2.5 * x - 4.2 + rng.normal(0, 1, (200000, 20))
s2 = (y[:, -1] - y[:, 0]) / (x[-1] - x[0])
sm = (y @ c_mco)
print(f"   variance (deux points) : théorie {var2:.5f}, simulation {s2.var():.5f} ; variance MCO : théorie {1/Sxx:.5f}, simulation {sm.var():.5f} ; rapport {var2*Sxx:.2f}")
assert abs(s2.var() / var2 - 1) < 0.02 and abs(sm.var() * Sxx - 1) < 0.02

# ---------------------------------------------------------------- 3. Fenêtres
print("3. Amplitude lue d'un pic à delta bin de la grille (N = 8192, cos à 100 + delta bins)")
N = 8192
nn = np.arange(N)
for name, w, theo in (("rectangulaire", np.ones(N), lambda d: abs(np.sinc(d))),
                      ("Hann", np.hanning(N), lambda d: abs(np.sinc(d) / (1 - d ** 2)))):
    for delta in (0.25, 0.5):
        xx = np.cos(2 * np.pi * (100 + delta) * nn / N)
        lu = np.abs(np.fft.rfft(xx * w)).max() / (w.sum() / 2)
        print(f"   {name:13s} delta = {delta} : mesuré {lu:.4f} ; théorie {theo(delta):.4f}")
        assert abs(lu - theo(delta)) < 3e-3          # écart ~ 1/(2 pi k0) : contribution de la fréquence image
# lobes secondaires : maximum du module du noyau hors lobe principal
d = np.linspace(0, 40, 400001)
rect = np.abs(np.sinc(d)); hann = np.abs(np.sinc(d) / (1 - d ** 2 + 1e-300))
hann[np.isclose(d, 1.0, atol=1e-9)] = 0.5
def side(kernel, d0):
    return 20 * np.log10(kernel[d >= d0].max() / kernel[0])
print(f"   premier lobe secondaire : rectangulaire {side(rect, 1.0):.1f} dB ; Hann {side(hann, 2.0):.1f} dB ; zéros à |delta| = 1 et 2")
print("Démonstrations du Bloc 1 confirmées numériquement.")
