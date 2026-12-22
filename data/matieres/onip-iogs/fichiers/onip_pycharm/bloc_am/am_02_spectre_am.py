# -*- coding: utf-8 -*-
"""
Bloc AM - Étape 2 : spectre de data_01.csv et paramètres de la modulation.

Modèle (GBF Agilent) : s(t) = (K m(t) + 1) Ap sin(2 pi fp t), m(t) = cos(2 pi fm t)
=> raie de porteuse d'amplitude Ap en fp et deux raies latérales d'amplitude
   m_idx*Ap/2 en fp +/- fm, avec m_idx = K * (amplitude de m).

Deux méthodes INDÉPENDANTES pour l'indice de modulation :
  (a) à partir du spectre : m_idx = 2 * A_laterale / A_porteuse ;
  (b) à partir de l'enveloppe : m_idx = (Vmax - Vmin) / (Vmax + Vmin).
"""
import matplotlib.pyplot as plt
import numpy as np

from am_utils import (DATA_DIR, amplitude_spectrum, iq_demodulation,
                      read_oscilloscope_csv, refine_peak, savefig)

t, v = read_oscilloscope_csv(DATA_DIR / "data_01.csv")
n, Te = v.size, np.mean(np.diff(t))
fe = 1 / Te

# --- Spectre calibré -----------------------------------------------------------
f, amp = amplitude_spectrum(v, fe)
df = f[1] - f[0]
print(f"Résolution spectrale df = {df:.3f} Hz")

# Porteuse = plus grande raie hors continu
k_p = 1 + int(np.argmax(amp[1:]))
f_p, A_p = refine_peak(f, amp, k_p)

# Raies latérales = plus grandes raies à ±(100..1500) Hz de la porteuse
def strongest_in(lo, hi):
    mask = (f >= lo) & (f <= hi)
    k = int(np.argmax(np.where(mask, amp, 0)))
    return refine_peak(f, amp, k)

f_low, A_low = strongest_in(f_p - 1500, f_p - 100)
f_up, A_up = strongest_in(f_p + 100, f_p + 1500)
f_m_low, f_m_up = f_p - f_low, f_up - f_p
print(f"Porteuse : fp = {f_p:.1f} Hz, Ap = {A_p:.4f} V")
print(f"Raie basse : {f_low:.1f} Hz ({A_low:.4f} V) | raie haute : {f_up:.1f} Hz ({A_up:.4f} V)")
print(f"Fréquence de la modulante fm = {f_m_low:.1f} Hz (bas) / {f_m_up:.1f} Hz (haut)")

m_spectre = 2 * 0.5 * (A_low + A_up) / A_p
print(f"(a) indice de modulation par le spectre : m = {m_spectre:.3f}")

# --- Enveloppe temporelle -------------------------------------------------------
# (b1) Méthode NAÏVE : maximum par bloc de 2 périodes de porteuse (25 points).
#      Elle est BIAISÉE : pendant 1 ms l'enveloppe varie (fm = 400 Hz), et le
#      maximum du bloc retient le bord haut du bloc. Près du minimum de
#      l'enveloppe, le biais théorique est de +0.17 V sur 0.25 V : Vmin est
#      surestimé et l'indice de modulation sous-estimé.
bloc = int(round(2 * fe / f_p))
nb = n // bloc
env_max = v[:nb * bloc].reshape(nb, bloc).max(axis=1)
m_naif = (env_max.max() - env_max.min()) / (env_max.max() + env_max.min())
print(f"(b1) enveloppe par maxima de blocs : m = {m_naif:.3f}  (biaisé, voir commentaire)")

# (b2) Méthode CORRECTE : enveloppe sqrt(I^2 + Q^2) par démodulation en quadrature
#      puis passe-bas (coupure 1 kHz : > fm = 400 Hz et << 2 fp = 4 kHz).
#      On écarte les 250 premiers/derniers points (effets de bord du filtre RIF).
i_sig, q_sig = iq_demodulation(v - v.mean(), fe, f_p, f_cut=1000.0, numtaps=401)
enveloppe = np.hypot(i_sig, q_sig)[250:-250]
E_max, E_min = enveloppe.max(), enveloppe.min()
m_env = (E_max - E_min) / (E_max + E_min)
print(f"(b2) enveloppe I/Q : Emax = {E_max:.3f} V, Emin = {E_min:.3f} V -> m = {m_env:.3f}")
print(f"     (les extrema bruts sont biaisés : bruit + quantification de 0.04 V)")

# (b3) Ajustement linéaire de l'enveloppe : E(t) = a0 + a1 cos(wm t) + b1 sin(wm t)
#      (moindres carrés, comme à l'exercice de régression du Bloc 1). On moyenne
#      ainsi le bruit sur toute la durée : m = sqrt(a1^2 + b1^2) / a0.
t_env = t[250:-250]
w_m = 2 * np.pi * f_m_low
design = np.column_stack([np.ones_like(t_env), np.cos(w_m * t_env), np.sin(w_m * t_env)])
(a0, a1, b1), *_ = np.linalg.lstsq(design, enveloppe, rcond=None)
m_fit = np.hypot(a1, b1) / a0
print(f"(b3) ajustement de l'enveloppe : a0 = {a0:.4f} V (=Ap), m = {m_fit:.3f}")
print(f"     Écart relatif spectre/ajustement : {abs(m_spectre - m_fit)/m_spectre*100:.1f} %")

# --- Contrôles ------------------------------------------------------------------
assert abs(f_p - 2000) < 2 and abs(f_m_low - 400) < 2 and abs(f_m_up - 400) < 2
assert 0.45 < m_spectre < 0.55 and abs(m_fit - m_spectre) < 0.02

# --- Cohérence : fenêtre contenant un nombre entier de périodes ---------------
print(f"fp/df = {f_p/df:.2f} ; fm/df = {f_m_low/df:.2f}  "
      "(entiers => échantillonnage cohérent, pas de fuite spectrale notable)")
print(f"Amplitude de la composante continue : {amp[0]:.4f} V (offset de l'instrument)")

# --- Figure ---------------------------------------------------------------------
fig, ax = plt.subplots(1, 2, figsize=(11, 4))
ax[0].plot(f, amp)
ax[0].set(xlim=(0, 4000), title="Spectre d'amplitude de data_01",
          xlabel="Fréquence (Hz)", ylabel="Amplitude (V)")
ax[0].annotate("porteuse", (f_p, A_p), (f_p + 150, A_p * 0.9), arrowprops=dict(arrowstyle="->"))
ax[0].grid(True)
ax[1].semilogy(f, amp + 1e-6)
ax[1].set(xlim=(0, fe / 2), title="Même spectre en échelle log (plancher de bruit)",
          xlabel="Fréquence (Hz)", ylabel="Amplitude (V)")
ax[1].grid(True, which="both", alpha=0.4)
fig.tight_layout()
savefig(fig, "am_02_spectre_data_01.png")
if __name__ == "__main__":
    plt.show()
