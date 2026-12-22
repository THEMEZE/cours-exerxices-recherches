# -*- coding: utf-8 -*-
"""
Fonctions réutilisables du Bloc AM (modulation d'amplitude).

Chaque fonction est volontairement écrite avec des outils de base de Numpy
(pas de boîte noire) afin que le principe reste lisible :

- lecture robuste d'un export CSV d'oscilloscope (en-tête et pied de page),
- décodage Base64 -> entiers 16 bits signés,
- spectre d'amplitude calibré en unités du signal,
- filtre passe-bas RIF à fenêtre (sinc fenêtrée),
- démodulation synchrone I/Q,
- écriture d'un fichier WAV.

Conventions
-----------
- Fréquences en Hz, temps en s, ``fs`` = fréquence d'échantillonnage.
- Les spectres d'amplitude sont "unilatéraux" : une sinusoïde d'amplitude A
  et de fréquence située exactement sur la grille de la FFT donne un pic de
  hauteur A (et A est partagée entre +f et -f dans le spectre bilatéral).
"""
from __future__ import annotations

import base64
from pathlib import Path

import numpy as np

DATA_DIR = Path(__file__).resolve().parent / "data"      # dossier data/ à côté du script
FIG_DIR = Path(__file__).resolve().parent / "figures"
OUT_DIR = Path(__file__).resolve().parent / "sorties"


# --------------------------------------------------------------------------
# Lecture de fichiers
# --------------------------------------------------------------------------
def read_oscilloscope_csv(path, n_columns: int = 3):
    """
    Lit un export CSV d'oscilloscope en ignorant en-tête et pied de page.

    Le fichier ``data_01.csv`` contient 3 lignes d'en-tête et, après les
    données, des lignes parasites (``CH2 OFF``...) : ``np.genfromtxt`` lève
    alors une erreur ("got 1 columns instead of 3"). On ne garde donc que les
    lignes comportant exactement ``n_columns`` nombres.

    Returns
    -------
    t, v : numpy.ndarray
        Colonnes 1 (temps, s) et 2 (tension, V ou unité brute).
    """
    rows = []
    with open(path, "r", encoding="utf-8", errors="replace") as handle:
        for line in handle:
            fields = line.strip().split(",")
            if len(fields) != n_columns:
                continue
            try:
                rows.append([float(x) for x in fields])
            except ValueError:
                continue            # ligne d'en-tête (texte)
    data = np.array(rows)
    return data[:, 1], data[:, 2]


def decode_base64_int16(path, verbose: bool = False):
    """
    Décode un fichier texte Base64 en tableau d'entiers 16 bits signés.

    Deux défauts rencontrés dans les données fournies sont corrigés :
    - le padding ``=`` peut manquer (``Incorrect padding``) : on le rétablit ;
    - un nombre impair d'octets est impossible pour de l'int16 : l'octet
      excédentaire (fichier tronqué) est ignoré.
    """
    raw = Path(path).read_bytes().strip()
    missing = (-len(raw)) % 4
    if missing and verbose:
        print(f"  [{Path(path).name}] padding Base64 absent : ajout de {missing} '='")
    decoded = base64.b64decode(raw + b"=" * missing)
    if len(decoded) % 2:
        if verbose:
            print(f"  [{Path(path).name}] {len(decoded)} octets (impair) : dernier octet ignoré")
        decoded = decoded[:-1]
    # '<i2' : entier 16 bits little-endian, format du fichier WAV
    return np.frombuffer(decoded, dtype="<i2")


def write_wav(path, signal, fs, peak: float = 0.9):
    """Écrit un WAV 16 bits mono, normalisé à ``peak`` x pleine échelle."""
    from scipy.io import wavfile

    signal = np.asarray(signal, dtype=float)
    amplitude = np.max(np.abs(signal))
    scaled = signal / amplitude if amplitude > 0 else signal
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    wavfile.write(str(path), int(fs), np.round(peak * 32767 * scaled).astype(np.int16))


# --------------------------------------------------------------------------
# Analyse spectrale
# --------------------------------------------------------------------------
def amplitude_spectrum(x, fs, window=None):
    """
    Spectre d'amplitude unilatéral calibré.

    Parameters
    ----------
    x : array_like
        Signal réel de N points.
    fs : float
        Fréquence d'échantillonnage (Hz).
    window : array_like, optional
        Fenêtre de pondération de longueur N (par défaut rectangulaire).

    Returns
    -------
    f, amp : numpy.ndarray
        Fréquences (0..fs/2) et amplitudes. Normalisation par ``sum(w)/2`` pour
        que l'amplitude d'une sinusoïde soit lue directement sur le pic ; la
        composante continue (k=0) est divisée par ``sum(w)`` seulement.
    """
    x = np.asarray(x, dtype=float)
    n = x.size
    w = np.ones(n) if window is None else np.asarray(window, dtype=float)
    spectrum = np.fft.rfft(x * w)
    amp = np.abs(spectrum) / (w.sum() / 2.0)
    amp[0] /= 2.0                                   # DC : pas de facteur 2
    if n % 2 == 0:
        amp[-1] /= 2.0                              # Nyquist : idem
    f = np.fft.rfftfreq(n, d=1.0 / fs)
    return f, amp


def refine_peak(f, amp, k):
    """
    Interpolation parabolique de la position d'un pic (indice ``k``).

    Ajuste une parabole sur (k-1, k, k+1) du LOGARITHME du module : pour une
    fenêtre gaussienne l'interpolation serait exacte ; pour une fenêtre de
    Hann elle donne une erreur de position bien inférieure à ``df``.
    """
    a, b, c = np.log(amp[k - 1] + 1e-300), np.log(amp[k] + 1e-300), np.log(amp[k + 1] + 1e-300)
    delta = 0.5 * (a - c) / (a - 2 * b + c)
    df = f[1] - f[0]
    return f[k] + delta * df, np.exp(b - 0.25 * (a - c) * delta)


def estimate_carrier_by_symmetry(x, fs, f_min, f_max, half_span=1200.0, step=0.05):
    """
    Estime la fréquence d'une porteuse SUPPRIMÉE à partir de la symétrie du spectre.

    Pour s(t) = m(t) cos(2 pi fc t) avec m réel, |S(fc + u)| = |S(fc - u)|.
    On cherche fc qui maximise la corrélation normalisée entre le spectre
    de module et son image miroir autour de fc.

    Returns
    -------
    (fc, correlation) : (float, float)
    """
    mod = np.abs(np.fft.rfft(np.asarray(x, dtype=float)))
    f = np.fft.rfftfreq(len(x), 1.0 / fs)
    u = np.arange(10.0, half_span, f[1])
    best = (None, -1.0)
    for fc in np.arange(f_min, f_max, step):
        a = np.interp(fc + u, f, mod)
        b = np.interp(fc - u, f, mod)
        corr = float(a @ b / np.sqrt((a @ a) * (b @ b)))
        if corr > best[1]:
            best = (float(fc), corr)
    return best


# --------------------------------------------------------------------------
# Filtrage et démodulation
# --------------------------------------------------------------------------
def lowpass_fir(x, fs, f_cut, numtaps=401):
    """
    Filtre passe-bas RIF à phase linéaire (méthode de la fenêtre).

    Réponse impulsionnelle idéale : h[n] = 2 fc/fs * sinc(2 fc (n - M)/fs)
    (sinc normalisé de Numpy), tronquée à ``numtaps`` points (impair) puis
    multipliée par une fenêtre de Hann pour atténuer les oscillations de Gibbs.
    Le gain continu est ramené à 1. Le retard de groupe ``M = (numtaps-1)/2``
    échantillons est compensé par ``mode='same'`` (filtre zéro-phase).

    Compromis : plus ``numtaps`` est grand, plus la transition est raide,
    mais plus le calcul est long (O(N * numtaps)) et plus les effets de bord
    s'étendent.
    """
    if numtaps % 2 == 0:
        raise ValueError("numtaps doit être impair")
    n = np.arange(numtaps) - (numtaps - 1) / 2
    h = 2 * f_cut / fs * np.sinc(2 * f_cut * n / fs) * np.hanning(numtaps)
    h /= h.sum()
    return np.convolve(x, h, mode="same")


def synchronous_demodulation(s, fs, fc, f_cut, phase=0.0, numtaps=401):
    """
    Démodulation synchrone : d(t) = s(t) * 2 sin(2 pi fc t + phase) puis passe-bas.

    Si s(t) = m(t) sin(2 pi fc t), alors
    s * 2 sin(wt) = m (1 - cos 2wt) : le terme en 2fc est éliminé par le
    passe-bas et il reste m(t). Le facteur 2 compense le 1/2 du produit.
    Une erreur de phase ``phi`` multiplie le résultat par cos(phi) : à
    phi = pi/2 le message disparaît (c'est la voie en quadrature).
    """
    t = np.arange(len(s)) / fs
    mixed = np.asarray(s, dtype=float) * 2.0 * np.sin(2 * np.pi * fc * t + phase)
    return lowpass_fir(mixed, fs, f_cut, numtaps)


def iq_demodulation(s, fs, fc, f_cut, numtaps=401):
    """
    Démodulation en quadrature : renvoie (I, Q) avec I = m cos(phi), Q = m sin(phi)
    pour une porteuse de phase inconnue phi ; l'enveloppe sqrt(I^2 + Q^2) = |m|
    ne dépend pas de phi.
    """
    t = np.arange(len(s)) / fs
    s = np.asarray(s, dtype=float)
    q = lowpass_fir(s * 2.0 * np.sin(2 * np.pi * fc * t), fs, f_cut, numtaps)
    i = lowpass_fir(s * 2.0 * np.cos(2 * np.pi * fc * t), fs, f_cut, numtaps)
    return i, q


def decimate(x, factor, fs, numtaps=401):
    """Sous-échantillonnage d'un facteur entier après filtre anti-repliement."""
    filtered = lowpass_fir(x, fs, 0.45 * fs / factor, numtaps)
    return filtered[::factor], fs / factor


def savefig(fig, name):
    """Enregistre une figure dans ``figures/`` (créé au besoin)."""
    FIG_DIR.mkdir(exist_ok=True)
    fig.savefig(FIG_DIR / name, dpi=110, bbox_inches="tight")


def coherent_demodulation(s, fs, fc, f_cut, smooth_s=0.5, numtaps=401):
    """
    Démodulation cohérente avec suivi de la phase de la porteuse.

    Problème : la porteuse de l'émetteur et l'horloge d'échantillonnage ne sont
    pas parfaitement synchrones. Si la vraie fréquence vaut fc + df, le signal
    démodulé en phase fixe est multiplié par cos(2 pi df t + phi0) : il
    "s'évanouit" quand cet argument passe par pi/2.

    Principe. Soit z = I + jQ (voir ``iq_demodulation``). Pour un message réel
    m(t) et un écart de phase delta(t) : z = m(t) exp(-j delta(t)). Le carré
    z^2 = m^2 exp(-2j delta) a une amplitude m^2 >= 0 qui ne change JAMAIS de
    signe : une moyenne glissante de z^2 ne s'annule donc pas et son argument
    donne -2 delta(t) (méthode de type boucle de Costas, en bloc).

    Returns
    -------
    message : numpy.ndarray   partie réelle de z exp(+j delta_hat), signe défini à pi près
    df_est : float            écart de fréquence estimé (Hz) : f_porteuse = fc + df_est
    residual : float          rapport rms(partie imaginaire)/rms(partie réelle) après correction
    """
    i, q = iq_demodulation(s, fs, fc, f_cut, numtaps)
    z = i + 1j * q
    k = int(smooth_s * fs)
    z2 = np.convolve(z ** 2, np.ones(k) / k, mode="same")
    delta = -np.unwrap(np.angle(z2)) / 2.0          # delta_hat(t)
    t = np.arange(len(s)) / fs
    edge = slice(k, -k)
    slope = np.polyfit(t[edge], delta[edge], 1)[0]   # rad/s
    corrected = z * np.exp(1j * delta)
    residual = float(np.std(corrected.imag) / np.std(corrected.real))
    return corrected.real, slope / (2 * np.pi), residual
