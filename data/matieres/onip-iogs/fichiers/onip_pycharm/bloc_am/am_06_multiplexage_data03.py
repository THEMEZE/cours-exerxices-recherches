# -*- coding: utf-8 -*-
"""
Bloc AM - Étape 4 (suite) : multiplex de data_03 (plusieurs porteuses).

Démarche
--------
1. Charger data_03.csv (2 s à 160 kHz) et comparer à data_03.txt (Base64).
2. Repérer les canaux : porteuses SUPPRIMÉES, donc on les cherche par la symétrie
   du spectre dans les zones où l'énergie se concentre.
3. Démoduler chaque canal (cohérent), réduire la fréquence d'échantillonnage à
   16 kHz (audio) et écrire un WAV par canal.
4. Lister les tons dominants de chaque canal.

ATTENTION aux unités : la colonne s'appelle "Volt(V)" mais contient des ENTIERS
(|x| < 7200) : ce sont des échantillons int16, pas des volts.
"""
import matplotlib.pyplot as plt
import numpy as np

from am_utils import (DATA_DIR, OUT_DIR, amplitude_spectrum, coherent_demodulation,
                      decimate, decode_base64_int16, estimate_carrier_by_symmetry,
                      read_oscilloscope_csv, savefig, write_wav)

FS = 160_000
_, x = read_oscilloscope_csv(DATA_DIR / "data_03.csv")
print(f"data_03.csv : N = {x.size} points -> {x.size/FS:.3f} s | valeurs entières : "
      f"{np.all(x == np.round(x))} | min/max = {x.min():.0f}/{x.max():.0f}")

# --- 1. Cohérence avec data_03.txt ------------------------------------------------------
xt = decode_base64_int16(DATA_DIR / "data_03.txt", verbose=True)
print(f"data_03.txt : {xt.size} échantillons -> {xt.size/FS:.3f} s ; "
      f"identique au début du CSV : {np.array_equal(xt, x[:xt.size].astype(np.int16))}")

# --- 2. Où est l'énergie ? bandes de 1 kHz ----------------------------------------------
f, amp = amplitude_spectrum(x, FS)
energy = amp ** 2 / np.sum(amp ** 2)
occupied = [(int(lo), float(energy[(f >= lo) & (f < lo + 1000)].sum()))
            for lo in range(0, 80000, 1000) if energy[(f >= lo) & (f < lo + 1000)].sum() > 0.005]
print("Bandes de 1 kHz contenant > 0.5 % de l'énergie :", [(lo // 1000, f"{e*100:.1f}%") for lo, e in occupied])

# --- 3. Porteuses par symétrie, puis démodulation de chaque canal ------------------------
channels = {}
for nominal in (12_000, 24_000, 36_000):
    fc, corr = estimate_carrier_by_symmetry(x, FS, nominal - 100, nominal + 100,
                                            half_span=1500.0, step=0.5)
    msg, df_est, resid = coherent_demodulation(x, FS, fc, 1500.0, smooth_s=0.2, numtaps=1601)
    base, fs_audio = decimate(msg, 10, FS, numtaps=801)
    channels[nominal] = (fc, base, fs_audio)
    OUT_DIR.mkdir(exist_ok=True)
    write_wav(OUT_DIR / f"data_03_canal_{nominal//1000}kHz.wav", base, fs_audio)
    fb, ab = amplitude_spectrum(base, fs_audio)
    mask = (fb > 50) & (fb < 4000)
    top = np.argsort(ab[mask])[::-1]
    # raies bien séparées (>= 30 Hz entre elles)
    tones = []
    for k in top:
        fk = fb[mask][k]
        if all(abs(fk - g) > 30 for g, _ in tones):
            tones.append((fk, ab[mask][k]))
        if len(tones) == 3:
            break
    print(f"Canal {nominal//1000:2d} kHz : fc = {fc:9.2f} Hz (miroir {corr:.3f}) | dérive de phase résiduelle "
          f"df = {df_est:+.3f} Hz | quadrature résiduelle {resid*100:.1f} %")
    print("    tons dominants en bande de base :",
          ", ".join(f"{fk:.0f} Hz ({a:.0f})" for fk, a in tones))

# --- 4. Figure -----------------------------------------------------------------------------
fig, ax = plt.subplots(2, 1, figsize=(10, 7))
ax[0].semilogy(f / 1e3, amp + 1e-3, lw=0.5)
ax[0].set(xlim=(0, 80), title="Spectre du multiplex data_03", xlabel="Fréquence (kHz)", ylabel="Amplitude (u.a.)")
for nominal, (fc, _, _) in channels.items():
    ax[0].axvline(fc / 1e3, color="r", ls=":", lw=0.8)
ax[0].grid(True, which="both", alpha=0.3)
for nominal, (fc, base, fsa) in channels.items():
    fb, ab = amplitude_spectrum(base, fsa)
    ax[1].plot(fb, ab, lw=0.7, label=f"canal {nominal//1000} kHz")
ax[1].set(xlim=(0, 3000), title="Canaux démodulés (bande de base)", xlabel="Fréquence (Hz)", ylabel="Amplitude (u.a.)")
ax[1].legend(); ax[1].grid(True)
fig.tight_layout()
savefig(fig, "am_06_multiplexage.png")
if __name__ == "__main__":
    plt.show()
