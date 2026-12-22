#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Séance 3 / Exercice 1 - Transformée de Fourier
Notions : Functions | Numpy Basics - Using Vectors | Matplotlib Basics
          | FFT - Calculate the FFT of a signal

CORRECTION COMMENTÉE À DESTINATION DE L'ENCADRANT.
"""

import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Les figures sont enregistrées dans le dossier figures/ situé à côté de ce script.
FIG_DIR = Path(__file__).resolve().parent / "figures"
FIG_DIR.mkdir(exist_ok=True)


# =============================================================================
# Question 1 : Fonction générant une sinusoïde (amplitude, fréquence, vecteur
#              temps en paramètres).
# =============================================================================
def generate_sine_signal(
    amplitude: float,
    frequency: float,
    time_vector: np.ndarray,
) -> np.ndarray:
    """
    Génère un signal sinusoïdal.

    Parameters
    ----------
    amplitude : float
        Amplitude du signal.
    frequency : float
        Fréquence du signal, en hertz.
    time_vector : numpy.ndarray
        Vecteur temps, en secondes.

    Returns
    -------
    numpy.ndarray
        Valeurs du signal sinusoïdal.
    """
    return amplitude * np.sin(2 * np.pi * frequency * time_vector)


# =============================================================================
# Question 2 : Générer un signal sinusoïdal de fréquence 200 Hz avec une
#              période d'échantillonnage de 300 µs, sur un intervalle de
#              temps de 0.1 s.
# =============================================================================
frequency = 200          # Hz
Te = 300e-6              # 300 µs, en secondes
duration = 0.1           # s
amplitude = 3

# np.arange(0, duration, Te) : le nombre de points N n'est pas fixé
# directement, il découle de Te et duration. C'est cohérent avec l'énoncé,
# qui donne Te et la durée plutôt qu'un nombre de points.
time_vector = np.arange(0, duration, Te)
N = len(time_vector)
print(f"Nombre de points générés : N = {N}")
print(f"Fréquence d'échantillonnage fe = 1/Te = {1/Te:.1f} Hz")
print(f"Critère de Nyquist (fe > 2f = {2*frequency} Hz) : "
      f"{'respecté' if 1/Te > 2*frequency else 'NON respecté'}")

signal = generate_sine_signal(amplitude, frequency, time_vector)

# =============================================================================
# Question 3 : Afficher ce signal.
# =============================================================================
plt.figure()
plt.plot(time_vector, signal)
plt.xlabel("Temps (s)")
plt.ylabel("Amplitude")
plt.title("Signal sinusoïdal - 200 Hz")
plt.grid()
plt.savefig(FIG_DIR / "ex1_q3_signal_temporel.png", dpi=100)
plt.show()

# =============================================================================
# Question 4 : Calculer la transformée de Fourier (TF) discrète du signal,
#              en utilisant l'algorithme FFT.
# =============================================================================
# np.fft.fft calcule la Transformée de Fourier Discrète (TFD) via
# l'algorithme FFT (Fast Fourier Transform), qui est juste une manière
# rapide (O(N log N) au lieu de O(N²)) de calculer EXACTEMENT la même chose
# qu'une TFD "naïve". Le résultat est un tableau de nombres COMPLEXES,
# de même taille N que le signal d'entrée.
TF = np.fft.fft(signal)
print("\nType des éléments de TF :", TF.dtype)   # complex128
print("Taille de TF :", TF.shape)                 # (N,), identique au signal

# =============================================================================
# Question 5 : Afficher le résultat (parties réelle et imaginaire).
#              Titre, axes, légende. Rôle de np.fft.fftshift() ?
# =============================================================================
# Par défaut, np.fft.fft renvoie les fréquences dans un ordre "naturel" pour
# l'algorithme mais peu intuitif pour nous : d'abord les fréquences
# POSITIVES croissantes (0, f1, f2, ..., fmax), puis les fréquences
# NÉGATIVES, elles aussi croissantes (-fmax, ..., -f1). Le zéro (fréquence
# nulle, "composante continue") est donc au tout DÉBUT du tableau, pas au
# centre.
#
# np.fft.fftshift() réordonne simplement ce tableau pour placer la
# fréquence 0 au CENTRE et les fréquences dans l'ordre croissant de gauche
# à droite (..., -f2, -f1, 0, f1, f2, ...) : c'est uniquement un
# réarrangement d'affichage, qui ne change ni les valeurs ni leur
# interprétation physique, mais rend le graphique bien plus lisible.
TF_shifted = np.fft.fftshift(TF)

plt.figure()
plt.plot(np.real(TF_shifted), label="Partie réelle")
plt.plot(np.imag(TF_shifted), label="Partie imaginaire")
plt.xlabel("Indice (après fftshift, axe des fréquences pas encore construit)")
plt.ylabel("Amplitude de la TF")
plt.title("TF discrète du signal (indices bruts, avant reconstruction de l'axe)")
plt.legend()
plt.grid()
plt.savefig(FIG_DIR / "ex1_q5_TF_indices.png", dpi=100)
plt.show()

# =============================================================================
# Question 6 : Reconstruire l'axe des fréquences.
# =============================================================================
# np.fft.fftfreq(N, Te) donne directement le vecteur des fréquences
# correspondant à chaque case du résultat de np.fft.fft, dans le MÊME ordre
# "naturel" que la FFT elle-même. Il faut donc lui appliquer EXACTEMENT le
# même fftshift que celui appliqué à TF, pour que les deux vecteurs restent
# alignés indice par indice.
freq_axis = np.fft.fftfreq(N, d=Te)
freq_axis_shifted = np.fft.fftshift(freq_axis)

plt.figure()
plt.plot(freq_axis_shifted, np.real(TF_shifted), label="Partie réelle")
plt.plot(freq_axis_shifted, np.imag(TF_shifted), label="Partie imaginaire")
plt.xlabel("Fréquence (Hz)")
plt.ylabel("Amplitude de la TF")
plt.title("TF discrète du signal - axe des fréquences reconstruit")
plt.legend()
plt.grid()
plt.savefig(FIG_DIR / "ex1_q6_TF_frequences.png", dpi=100)
plt.show()

# =============================================================================
# Question 7 : Afficher le module de la TF discrète. Est-ce le résultat
#              voulu ?
# =============================================================================
module_TF = np.abs(TF_shifted)

plt.figure()
plt.plot(freq_axis_shifted, module_TF)
plt.xlabel("Fréquence (Hz)")
plt.ylabel("Module de la TF")
plt.title("Module de la TF discrète du signal")
plt.grid()
plt.savefig(FIG_DIR / "ex1_q7_module_TF.png", dpi=100)
plt.show()

# Zoom autour de 0 pour bien voir les deux pics du signal sinusoïdal :
plt.figure()
plt.plot(freq_axis_shifted, module_TF)
plt.xlabel("Fréquence (Hz)")
plt.ylabel("Module de la TF")
plt.title("Module de la TF (zoom autour de ±200 Hz)")
plt.xlim(-1000, 1000)
plt.grid()
plt.savefig(FIG_DIR / "ex1_q7_module_TF_zoom.png", dpi=100)
plt.show()

# On cherche le pic sur les fréquences POSITIVES uniquement : le spectre d'un
# signal réel est symétrique, donc argmax sur tout l'axe renverrait +f ou -f
# selon l'arrondi (c'était -199,6 Hz dans la version précédente).
positive = freq_axis_shifted > 0
pic = freq_axis_shifted[positive][np.argmax(module_TF[positive])]
# Résolution fréquentielle RÉELLE : 1/(N*Te) = 1/durée effectivement échantillonnée.
# Ici N = 334 (et non 333,33) donc N*Te = 0,1002 s et df = 9,98 Hz, pas 10 Hz.
df = 1 / (N * Te)
print(f"\nFréquence du plus grand pic détecté : {pic:.1f} Hz")
print(f"Résolution fréquentielle du spectre 1/(N*Te) = {df:.2f} Hz")
print(f"Indice du pic : {round(pic / df)}  (200 Hz correspondrait à l'indice {200 / df:.2f})")
# Un sinus réel IMPAIR a une TF purement imaginaire pour une fenêtre symétrique
# autour de t=0 ; ici la fenêtre est [0, T] (non centrée) et le nombre de
# périodes n'est pas entier, donc la partie imaginaire DOMINE sans annuler la réelle :
print(f"max|Re(TF)| = {np.abs(TF.real).max():.2f}   max|Im(TF)| = {np.abs(TF.imag).max():.2f}")

# CE QU'IL FAUT FAIRE DIRE AUX ÉTUDIANTS SUR "EST-CE LE RÉSULTAT VOULU ?" :
# - Oui ET non. Oui : on retrouve bien DEUX pics, situés (à la résolution
#   fréquentielle près, ici 9,98 Hz) à +200 Hz et -200 Hz, ce qui est cohérent
#   avec la fréquence du signal généré. La présence de DEUX pics symétriques
#   (et non un seul à +200 Hz) est normale et attendue : un signal réel
#   (non complexe) a toujours un spectre symétrique par rapport à 0 Hz
#   (TF(-f) = conjugué de TF(f)).
# - Le pic n'est pas exactement à 200 Hz mais au multiple de la résolution
#   fréquentielle le plus proche (1/durée = 10 Hz ici, car durée = 0.1 s),
#   donc ici à +/-199,6 Hz (indice 20 ; 200 Hz tomberait à l'indice 20,04) :
#   bonne occasion de relier
#   la RÉSOLUTION fréquentielle du spectre à la DURÉE du signal analysé
#   (et non au nombre de points ni à Te), point souvent mal compris.
# - Le "non" éventuel porte sur la lisibilité : sans savoir où chercher, un
#   œil non averti pourrait ne pas repérer immédiatement les deux pics au
#   milieu d'un spectre qui semble presque nul ailleurs ; un zoom (ci-dessus)
#   ou un tracé en échelle logarithmique aide à mieux visualiser un spectre
#   plus complexe (plusieurs fréquences, bruit...).

# -----------------------------------------------------------------------
# POINTS DE VIGILANCE POUR L'ENCADRANT
# -----------------------------------------------------------------------
# - np.arange(0, duration, Te) peut, selon les arrondis flottants, générer
#   N = 333 ou 334 points au lieu d'une valeur "ronde" : bien faire vérifier
#   N avant de commenter la résolution fréquentielle.
# - Piège classique : appliquer fftshift à TF mais PAS à freq_axis (ou
#   l'inverse) : les deux courbes ne sont alors plus alignées et le pic
#   semble apparaître à la mauvaise fréquence.
# - np.fft.fft(signal) et non np.fft.fft(signal, N) avec un N différent de
#   len(signal) sauf si l'on souhaite volontairement du zero-padding
#   (complément de zéros, hors programme ici mais bonne question de niveau
#   supérieur si elle vient d'un·e étudiant·e curieux·se).
# - Insister sur le fait que l'amplitude de la TF n'est pas directement
#   l'amplitude du signal : elle est proportionnelle à N (nombre de
#   points). Pour retrouver une amplitude physique comparable à celle du
#   signal, il faudrait diviser le module par N (et multiplier par 2 sauf
#   pour la composante continue, hors programme de cet exercice mais bonne
#   remarque si le temps le permet).
#
# QUESTIONS À POSER
# -----------------------------------------------------------------------
# - Pourquoi y a-t-il deux pics symétriques et non un seul ?
# - Que se passerait-il sur le spectre si on augmentait la durée totale du
#   signal sans changer Te ? Et si on diminuait Te sans changer la durée ?
# - Que représente exactement np.fft.fftfreq(N, Te) ? Pourquoi a-t-on
#   besoin de lui donner Te et pas seulement N ?
