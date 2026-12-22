# -*- coding: utf-8 -*-
"""
Bloc AM - Étape 4 : générer des signaux modulés et vérifier leur spectre.

Modèles
-------
- AM avec porteuse (GBF Agilent) : s(t) = (1 + K m(t)) Ap sin(2 pi fp t)
  Pour m(t) = cos(2 pi fm t) :
      s = Ap sin(wp t) + (K Ap / 2) [sin((wp+wm) t) + sin((wp-wm) t)]
  => raies en fp (Ap) et fp +/- fm (K Ap / 2).
- AM à porteuse supprimée (DSB-SC) : s(t) = m(t) Ap sin(2 pi fp t)
  => deux raies en fp +/- fm, chacune d'amplitude Ap/2, AUCUNE raie en fp.

Choix de l'échantillonnage : fe = 160 kHz, N = 16000 points (0.1 s) donc
df = 10 Hz. Si fp et fm sont des multiples de 10 Hz, la fenêtre contient un nombre
ENTIER de périodes : pas de fuite spectrale, les amplitudes se lisent exactement.
"""
import matplotlib.pyplot as plt
import numpy as np

from am_utils import amplitude_spectrum, savefig

FE, N = 160_000, 16_000
T = np.arange(N) / FE


def generate_am(t, fp, Ap, fm, K, with_carrier=True):
    """Signal AM : (1 + K cos(2 pi fm t)) Ap sin(2 pi fp t), ou DSB-SC si with_carrier=False."""
    message = np.cos(2 * np.pi * fm * t)
    carrier = Ap * np.sin(2 * np.pi * fp * t)
    return ((1 + K * message) if with_carrier else message) * carrier


def line_amplitude(x, fe, f0):
    """Amplitude de la raie à f0 (valeur lue exactement sur la grille de la FFT)."""
    f, amp = amplitude_spectrum(x, fe)
    return amp[int(round(f0 / (f[1] - f[0])))]


# --- 1. AM avec porteuse : comparaison théorie / mesure ---------------------------------
fp, fm, Ap, K = 20_000, 500, 2.0, 0.6
s = generate_am(T, fp, Ap, fm, K)
print("AM avec porteuse (fp = 20 kHz, fm = 500 Hz, Ap = 2 V, K = 0.6)")
for label, f0, theo in [("porteuse", fp, Ap), ("raie fp-fm", fp - fm, K * Ap / 2), ("raie fp+fm", fp + fm, K * Ap / 2)]:
    mes = line_amplitude(s, FE, f0)
    print(f"  {label:11s} f = {f0:6d} Hz : théorie {theo:.4f} V | mesure {mes:.4f} V | écart {abs(mes-theo):.1e}")
    assert abs(mes - theo) < 1e-9

# --- 2. DSB-SC ---------------------------------------------------------------------------
d = generate_am(T, fp, Ap, fm, K=None, with_carrier=False)
print("AM à porteuse supprimée (DSB-SC)")
a_c, a_l, a_u = (line_amplitude(d, FE, f0) for f0 in (fp, fp - fm, fp + fm))
print(f"  raie en fp : {a_c:.1e} V (attendu 0) | raies fp +/- fm : {a_l:.4f} et {a_u:.4f} V (attendu {Ap/2:.4f})")
assert a_c < 1e-9 and abs(a_l - Ap / 2) < 1e-9 and abs(a_u - Ap / 2) < 1e-9

# --- 3. Surmodulation K > 1 : l'enveloppe change de signe ---------------------------------
for K_test in (0.5, 1.0, 1.5):
    env = Ap * (1 + K_test * np.cos(2 * np.pi * fm * T))
    print(f"K = {K_test}: min de (1+K m) Ap = {env.min():+.2f} V -> {'surmodulation (inversion de phase, détecteur d enveloppe faux)' if env.min() < 0 else 'OK'}")

# --- 4. Raies prévues d'une modulante à deux tons ------------------------------------------
m2 = 0.5 * np.cos(2 * np.pi * 300 * T) + 0.5 * np.cos(2 * np.pi * 700 * T)
s2 = (1 + 0.8 * m2) * Ap * np.sin(2 * np.pi * fp * T)
raies = {fp - 700: 0.8 * 0.5 * Ap / 2, fp - 300: 0.8 * 0.5 * Ap / 2, fp: Ap,
         fp + 300: 0.8 * 0.5 * Ap / 2, fp + 700: 0.8 * 0.5 * Ap / 2}
print("Modulante à deux tons (300 et 700 Hz) : 5 raies attendues")
for f0, theo in raies.items():
    assert abs(line_amplitude(s2, FE, f0) - theo) < 1e-9
print("  amplitudes vérifiées (écart < 1e-9)")

# --- 5. Repliement : mauvaise fréquence d'échantillonnage -------------------------------------
fe_bad = 30_000
t_bad = np.arange(3000) / fe_bad
bad = generate_am(t_bad, 20_000, Ap, 500, 0.6)
f_b, a_b = amplitude_spectrum(bad, fe_bad)
f_peak = f_b[np.argmax(a_b[1:]) + 1]
print(f"fp = 20 kHz avec fe = {fe_bad} Hz (< 2 fp) : le pic apparaît à {f_peak:.0f} Hz = |20000 - 30000|")
assert abs(f_peak - 10_000) < 20

# --- 6. Figure ------------------------------------------------------------------------------
fig, ax = plt.subplots(2, 2, figsize=(11, 6))
for col, (sig, titre) in enumerate([(s, "AM avec porteuse (K = 0.6)"), (d, "DSB-SC (porteuse supprimée)")]):
    ax[0, col].plot(T[:800] * 1e3, sig[:800], lw=0.7)
    ax[0, col].set(title=titre, xlabel="Temps (ms)", ylabel="Tension (V)")
    f, a = amplitude_spectrum(sig, FE)
    ax[1, col].stem(f[(f > 18000) & (f < 22000)], a[(f > 18000) & (f < 22000)], basefmt=" ")
    ax[1, col].set(xlabel="Fréquence (Hz)", ylabel="Amplitude (V)", title="Spectre")
    for a_ in ax[:, col]:
        a_.grid(True)
fig.tight_layout()
savefig(fig, "am_05_generation.png")
print("Tous les contrôles sont passés.")
if __name__ == "__main__":
    plt.show()
