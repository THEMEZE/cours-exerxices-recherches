# -*- coding: utf-8 -*-
"""
Bloc AM - Étape 1 (suite) : décoder data_02.txt (Base64 -> int16 -> signal sonore).

Fichiers : data_02.txt (24 kHz / 16 bits) et data_02_fr.txt (même format).
Ce script vérifie le décodage, mesure la bande occupée, la présence (ou non)
d'une raie de porteuse, et estime la fréquence de porteuse.
"""
import matplotlib.pyplot as plt
import numpy as np

from am_utils import (DATA_DIR, amplitude_spectrum, decode_base64_int16,
                      estimate_carrier_by_symmetry, savefig)

FS = 24_000                           # Hz, donné par l'énoncé
fig, axes = plt.subplots(2, 1, figsize=(9, 6))
for name, ax in zip(["data_02.txt", "data_02_fr.txt"], axes):
    print(f"--- {name}")
    x = decode_base64_int16(DATA_DIR / name, verbose=True)
    n = x.size
    print(f"  N = {n} échantillons -> durée {n/FS:.3f} s | min/max = {x.min()}/{x.max()} "
          f"| rms = {x.std():.0f} | moyenne = {x.mean():.1f}")
    assert x.dtype == np.dtype("<i2")
    f, amp = amplitude_spectrum(x, FS)
    # bande contenant 95 % de l'énergie
    energy = np.cumsum(amp ** 2) / np.sum(amp ** 2)
    f_lo, f_hi = f[np.searchsorted(energy, 0.025)], f[np.searchsorted(energy, 0.975)]
    print(f"  95 % de l'énergie entre {f_lo:.0f} et {f_hi:.0f} Hz")
    fc, corr = estimate_carrier_by_symmetry(x, FS, 5800, 6200)
    k_c = int(round(fc / (f[1] - f[0])))
    print(f"  Porteuse estimée par symétrie du spectre : fc = {fc:.2f} Hz "
          f"(corrélation miroir = {corr:.3f})")
    print(f"  Amplitude du spectre en fc : {amp[k_c-1:k_c+2].max():.1f} contre un maximum de "
          f"{amp.max():.1f} -> raie de porteuse {'ABSENTE' if amp[k_c-1:k_c+2].max() < 0.2*amp.max() else 'présente'}")
    ax.plot(f, amp)
    ax.set(xlim=(0, 12000), title=f"Spectre d'amplitude de {name}",
           xlabel="Fréquence (Hz)", ylabel="Amplitude (unités int16)")
    ax.axvline(fc, color="r", ls="--", lw=0.8, label=f"fc = {fc:.1f} Hz")
    ax.legend()
    ax.grid(True)
fig.tight_layout()
savefig(fig, "am_03_spectres_data_02.png")
if __name__ == "__main__":
    plt.show()
