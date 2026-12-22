# -*- coding: utf-8 -*-
"""
Bloc AM - Étape 1 : lire et afficher data_01.csv (export d'oscilloscope).

Questions traitées
------------------
1. Pourquoi np.genfromtxt échoue-t-il sur ce fichier ? Comment lire proprement ?
2. Quels sont la période et la fréquence d'échantillonnage, la durée, la
   résolution de quantification ?
3. Afficher le signal avec axes, unités, titre et légende.
"""
import matplotlib.pyplot as plt
import numpy as np

from am_utils import DATA_DIR, read_oscilloscope_csv, savefig

# --- 1. Le piège du pied de page --------------------------------------------
try:
    np.genfromtxt(DATA_DIR / "data_01.csv", delimiter=",", skip_header=3)
except ValueError as error:
    print("np.genfromtxt échoue tel quel :", str(error).splitlines()[1].strip())

t, v = read_oscilloscope_csv(DATA_DIR / "data_01.csv")

# --- 2. Grandeurs d'échantillonnage -------------------------------------------
n = t.size
Te = np.mean(np.diff(t))
fe = 1 / Te
duree = n * Te                       # durée d'observation = N*Te (et non t[-1]-t[0])
levels = np.unique(np.round(v, 6))
pas_quantif = np.min(np.diff(levels))
print(f"N = {n} points | Te = {Te*1e6:.1f} us | fe = {fe/1e3:.1f} kHz")
print(f"Régularité de Te : écart-type = {np.std(np.diff(t)):.1e} s (doit être ~0)")
print(f"Durée N*Te = {duree*1e3:.1f} ms | résolution spectrale 1/(N*Te) = {1/duree:.2f} Hz")
print(f"Tension : min = {v.min():.2f} V, max = {v.max():.2f} V, moyenne = {v.mean():.4f} V")
print(f"Pas de quantification observé = {pas_quantif:.3f} V "
      f"(=> {(v.max()-v.min())/pas_quantif:.0f} niveaux utilisés)")

# Contrôles automatiques
assert n == 4000 and abs(fe - 25e3) < 1
assert np.std(np.diff(t)) < 1e-12

# --- 3. Figure ----------------------------------------------------------------
fig, axes = plt.subplots(2, 1, figsize=(9, 6))
axes[0].plot(t * 1e3, v, lw=0.8, label="data_01.csv")
axes[0].set(title="Signal modulé en amplitude (acquisition oscilloscope)",
            xlabel="Temps (ms)", ylabel="Tension (V)")
axes[0].grid(True)
axes[0].legend(loc="upper right")
mask = t < 5e-3
axes[1].plot(t[mask] * 1e3, v[mask], "o-", ms=2.5, lw=0.7, label="zoom : 5 premières ms")
axes[1].set(title="Zoom : les échantillons individuels (Te = 40 µs)",
            xlabel="Temps (ms)", ylabel="Tension (V)")
axes[1].grid(True)
axes[1].legend(loc="upper right")
fig.tight_layout()
savefig(fig, "am_01_signal_data_01.png")
if __name__ == "__main__":
    plt.show()
