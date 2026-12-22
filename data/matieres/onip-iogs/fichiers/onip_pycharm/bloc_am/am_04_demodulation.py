# -*- coding: utf-8 -*-
"""
Bloc AM - Étape 3 : démoduler data_02.txt (et data_02_fr.txt) et produire un WAV.

Trois approches comparées
-------------------------
(A) Démodulation NAÏVE (celle de l'énoncé) : d(t) = s(t) * 2 sin(2 pi fc t), puis
    passe-bas. Elle suppose que la porteuse locale est EN PHASE avec celle de
    l'émetteur. Ici elle ne l'est pas, et la phase DÉRIVE (horloges différentes).
(B) Enveloppe sqrt(I^2 + Q^2) : insensible à la phase mais perd le signe de m(t)
    (redressement double alternance) -> son redressé, donc distordu.
(C) Démodulation COHÉRENTE avec suivi de phase (``coherent_demodulation``).
"""
import matplotlib.pyplot as plt
import numpy as np

from am_utils import (DATA_DIR, OUT_DIR, amplitude_spectrum, coherent_demodulation,
                      decode_base64_int16, iq_demodulation, savefig,
                      synchronous_demodulation, write_wav)

FS = 24_000
F_CUT = 1500.0                       # Hz : > demi-bande du message (~1.2 kHz), << 2 fc = 12 kHz
FC_NOMINAL = 6000.0                  # Hz : lue sur le spectre (am_03)

summary = {}
for name in ["data_02.txt", "data_02_fr.txt"]:
    print(f"--- {name}")
    s = decode_base64_int16(DATA_DIR / name).astype(float)
    t = np.arange(s.size) / FS

    # (A) naïf : porteuse sin(2 pi fc t), phase nulle
    naive = synchronous_demodulation(s, FS, FC_NOMINAL, F_CUT, phase=0.0)
    # (B) enveloppe
    i_sig, q_sig = iq_demodulation(s, FS, FC_NOMINAL, F_CUT)
    envelope = np.hypot(i_sig, q_sig)
    # (C) cohérent
    message, df_est, residual = coherent_demodulation(s, FS, FC_NOMINAL, F_CUT)
    print(f"  Écart de fréquence estimé : {df_est:+.4f} Hz -> fréquence de porteuse = "
          f"{FC_NOMINAL + df_est:.3f} Hz (erreur relative {abs(df_est)/FC_NOMINAL:.1e})")
    print(f"  Dérive de phase cumulée sur la durée : {2*np.pi*df_est*t[-1]:+.2f} rad")
    print(f"  Résidu en quadrature après correction : {residual*100:.1f} % de l'énergie-rms")

    # Quantification de l'évanouissement de la méthode naïve : rms par fenêtre de 0.5 s
    w = int(0.5 * FS)
    nwin = s.size // w
    rms = lambda y: np.array([np.sqrt(np.mean(y[k*w:(k+1)*w] ** 2)) for k in range(nwin)])
    r_coh = rms(message)
    active = r_coh > 0.05 * r_coh.max()          # on ignore les fenêtres de silence
    ratio = rms(naive)[active] / r_coh[active]
    print(f"  rms(naïf)/rms(cohérent) sur {active.sum()}/{nwin} fenêtres actives de 0.5 s : "
          f"min = {ratio.min():.2f}, max = {ratio.max():.2f}  (1 = idéal ; <<1 = évanouissement)")
    # Corrélation locale avec la référence cohérente : +1 = même polarité, -1 = signe inversé.
    # La méthode naïve donne m(t) cos(delta(t) + theta0) : l'amplitude s'effondre quand
    # le cosinus s'annule et la polarité s'inverse quand il devient négatif.
    local = [f"{np.corrcoef(naive[k*w:(k+1)*w], message[k*w:(k+1)*w])[0, 1]:+.2f}"
             if message[k*w:(k+1)*w].std() > 0.05 * message.std() else " -- "
             for k in range(nwin)]
    print("  Corrélation locale naïf/cohérent par fenêtre de 0.5 s :", " ".join(local))

    # Fichiers audio : on garde la voie cohérente
    OUT_DIR.mkdir(exist_ok=True)
    out = OUT_DIR / f"{name.replace('.txt', '')}_demodule.wav"
    write_wav(out, message, FS)
    print(f"  WAV écrit : {out.name} ({message.size/FS:.2f} s à {FS} Hz)")
    summary[name] = (t, naive, envelope, message)

# --- Figures ------------------------------------------------------------------------
t, naive, envelope, message = summary["data_02.txt"]
fig, ax = plt.subplots(3, 1, figsize=(10, 7), sharex=True)
ax[0].plot(t, naive, lw=0.5); ax[0].set_title("(A) Démodulation à phase fixe : le message s'évanouit par moments")
ax[1].plot(t, envelope, lw=0.5, color="C1"); ax[1].set_title("(B) Enveloppe sqrt(I²+Q²) : toujours visible mais redressée")
ax[2].plot(t, message, lw=0.5, color="C2"); ax[2].set_title("(C) Démodulation cohérente avec suivi de phase")
for a in ax:
    a.set_ylabel("Amplitude (unités int16)"); a.grid(True)
ax[2].set_xlabel("Temps (s)")
fig.tight_layout()
savefig(fig, "am_04_comparaison_demodulations.png")

fig2, ax2 = plt.subplots(1, 2, figsize=(11, 4))
f, a_mod = amplitude_spectrum(decode_base64_int16(DATA_DIR / "data_02.txt").astype(float), FS)
f2, a_dem = amplitude_spectrum(message, FS)
ax2[0].plot(f, a_mod); ax2[0].set(xlim=(0, 12000), title="Avant : signal modulé (porteuse 6 kHz)",
                                  xlabel="Fréquence (Hz)", ylabel="Amplitude")
ax2[1].plot(f2, a_dem); ax2[1].set(xlim=(0, 3000), title="Après démodulation cohérente : message en bande de base",
                                   xlabel="Fréquence (Hz)", ylabel="Amplitude")
for a in ax2: a.grid(True)
fig2.tight_layout()
savefig(fig2, "am_04_spectres_avant_apres.png")
if __name__ == "__main__":
    plt.show()
