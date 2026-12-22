#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Séance 2 / Exercice 4 - Génération de signaux et affichage
Notions : Functions | Numpy Basics - Using Vectors | Matplotlib Basics

CORRECTION COMMENTÉE À DESTINATION DE L'ENCADRANT.
C'est l'exercice le plus long du bloc : il combine échantillonnage,
tracé matplotlib et écriture d'une fonction avec argument optionnel.
"""

import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Les figures sont enregistrées dans le dossier figures/ situé à côté de ce script.
FIG_DIR = Path(__file__).resolve().parent / "figures"
FIG_DIR.mkdir(exist_ok=True)

# =============================================================================
# Question 1 : Créer un vecteur temps de 101 points régulièrement répartis
#              entre 0 et 1 s. Quelle est la période d'échantillonnage ?
# =============================================================================
time_vector = np.linspace(0, 1, 101)
Te = time_vector[1] - time_vector[0]
print(f"Période d'échantillonnage Te = {Te} s  (soit fe = {1/Te} Hz)")

# =============================================================================
# Question 2 : Importer la bibliothèque matplotlib.pyplot.
# =============================================================================
# -> déjà fait plus haut (import matplotlib.pyplot as plt), regroupé avec les
#    autres imports en toute logique, mais l'énoncé le liste séparément car
#    c'est la première fois que les étudiants l'utilisent dans le TD.

# =============================================================================
# Question 3 : Tracer une sinusoïde de période 50 ms en rouge. Ajouter un
#              titre, des axes et une légende.
# =============================================================================
periode_1 = 0.050  # 50 ms
frequence_1 = 1 / periode_1  # 20 Hz

signal_1 = np.sin(2 * np.pi * frequence_1 * time_vector)

plt.figure()
plt.plot(time_vector, signal_1, color="red", label=f"Période = {periode_1*1000:.0f} ms")
plt.xlabel("Temps (s)")
plt.ylabel("Amplitude")
plt.title("Sinusoïde de période 50 ms")
plt.legend()
plt.grid()
plt.savefig(FIG_DIR / "ex4_q3_premier_essai.png", dpi=100)
plt.show()

# =============================================================================
# Question 4 : Que pensez-vous du résultat ? Améliorer le résultat.
# =============================================================================
# CE QUI DOIT ÊTRE VU / DISCUTÉ EN SÉANCE :
# Avec Te = 1/100 s = 10 ms et une sinusoïde de période 50 ms, on n'a que
# 5 points par période (50 ms / 10 ms). La courbe tracée par matplotlib
# relie les points par des segments de droite, ce qui donne une sinusoïde
# à l'aspect anguleux / "cassé", peu représentatif d'une vraie sinusoïde.
#
# Ce n'est PAS du sous-échantillonnage au sens strict de Nyquist (5 points
# par période reste au-dessus du minimum théorique de 2), mais c'est
# insuffisant pour un rendu visuel lisse. Bon prétexte pour rappeler le
# critère de Nyquist vu en séance 1 (first_try.py) : au-delà du seuil
# théorique de repliement, il faut encore plus de points pour un AFFICHAGE
# visuellement satisfaisant (en pratique on vise 10 à 100 points/période).
#
# Amélioration : augmenter le nombre de points du vecteur temps (donc
# diminuer Te), sans changer la durée totale du signal.
# [CORRECTION DE REVUE] La version précédente refaisait np.linspace(0, 1, 101),
# c'est-à-dire EXACTEMENT le même vecteur qu'à la question 1 (Te = 10 ms, et non
# 0,5 ms comme l'indiquait le commentaire) : la courbe "améliorée" était
# identique à la première. Pour améliorer, il faut AUGMENTER le nombre de
# points : 2001 points sur 1 s donnent Te = 0,5 ms, soit 100 points par période
# pour la sinusoïde de 50 ms et 40 points par période pour celle de 20 ms.
time_vector_fin = np.linspace(0, 1, 2001)
Te_fin = time_vector_fin[1] - time_vector_fin[0]
print(f"Vecteur amélioré : Te = {Te_fin*1000:.1f} ms, "
      f"{periode_1/Te_fin:.0f} points par période (50 ms)")
signal_1_fin = np.sin(2 * np.pi * frequence_1 * time_vector_fin)

plt.figure()
plt.plot(time_vector_fin, signal_1_fin, color="red", label=f"Période = {periode_1*1000:.0f} ms")
plt.xlabel("Temps (s)")
plt.ylabel("Amplitude")
plt.title("Sinusoïde de période 50 ms (mieux échantillonnée)")
plt.legend()
plt.grid()
plt.savefig(FIG_DIR / "ex4_q4_ameliore.png", dpi=100)
plt.show()

# =============================================================================
# Question 5 : Tracer sur le même graphique une sinusoïde de période 20 ms
#              en bleu.
# =============================================================================
periode_2 = 0.020  # 20 ms
frequence_2 = 1 / periode_2  # 50 Hz
signal_2_fin = np.sin(2 * np.pi * frequence_2 * time_vector_fin)

plt.figure()
plt.plot(time_vector_fin, signal_1_fin, color="red", label=f"Période = {periode_1*1000:.0f} ms")
plt.plot(time_vector_fin, signal_2_fin, color="blue", label=f"Période = {periode_2*1000:.0f} ms")
plt.xlabel("Temps (s)")
plt.ylabel("Amplitude")
plt.title("Deux sinusoïdes de périodes différentes")
plt.legend()
plt.grid()
plt.savefig(FIG_DIR / "ex4_q5_deux_sinusoides.png", dpi=100)
plt.show()

# -----------------------------------------------------------------------------
# POURQUOI CE CORRECTIF EST ESSENTIEL : le piège de la sinusoïde de 20 ms
# -----------------------------------------------------------------------------
# Avec le vecteur INITIAL (101 points, fe = 100 Hz), la sinusoïde de 20 ms
# (f = 50 Hz = fe/2) tombe EXACTEMENT sur la limite de Nyquist : elle est
# échantillonnée à 2 points par période, aux instants t_k = k / 100 s, donc
# sin(2*pi*50*k/100) = sin(pi*k) = 0 pour tout entier k. Le signal affiché est
# nul (aux erreurs d'arrondi près, ~1e-14) : le programme "marche" mais la
# courbe est fausse. C'est le critère STRICT fe > 2f qui est violé (fe = 2f).
signal_2_grossier = np.sin(2 * np.pi * frequence_2 * time_vector)
print(f"Sinusoïde 50 Hz échantillonnée à 100 Hz : max|signal| = "
      f"{np.abs(signal_2_grossier).max():.1e}  (devrait valoir 1)")

fig, axes = plt.subplots(1, 2, figsize=(10, 3.5), sharey=True)
axes[0].plot(time_vector, signal_2_grossier, "o-", color="blue")
axes[0].set_title("101 points (fe = 100 Hz = 2f) : signal NUL")
axes[1].plot(time_vector_fin, signal_2_fin, color="blue")
axes[1].set_title("2001 points (fe = 2 kHz = 40f) : correct")
for ax in axes:
    ax.set_xlabel("Temps (s)")
    ax.set_xlim(0, 0.1)
    ax.grid()
axes[0].set_ylabel("Amplitude")
plt.tight_layout()
plt.savefig(FIG_DIR / "ex4_q5_bis_nyquist_limite.png", dpi=100)
plt.show()

# =============================================================================
# Question 6 : Faire un zoom pour n'afficher que quelques périodes des deux
#              sinusoïdes.
# =============================================================================
# plt.xlim() restreint la fenêtre d'affichage SANS recalculer les données :
# c'est la méthode la plus simple pour "zoomer" sur un graphique déjà tracé.
plt.figure()
plt.plot(time_vector_fin, signal_1_fin, color="red", label=f"Période = {periode_1*1000:.0f} ms")
plt.plot(time_vector_fin, signal_2_fin, color="blue", label=f"Période = {periode_2*1000:.0f} ms")
plt.xlabel("Temps (s)")
plt.ylabel("Amplitude")
plt.title("Zoom : quelques périodes des deux sinusoïdes")
plt.legend()
plt.grid()
plt.xlim(0, 0.1)  # 0 à 100 ms : 2 périodes de la rouge, 5 périodes de la bleue
plt.savefig(FIG_DIR / "ex4_q6_zoom.png", dpi=100)
plt.show()


# =============================================================================
# Question 7 : Fonction qui génère un signal sinusoïdal sur 10 périodes avec
#              une fréquence d'échantillonnage 6 fois supérieure à la
#              fréquence du signal. Arguments : période et amplitude.
# =============================================================================
def generate_sine_10_periods(period: float, amplitude: float) -> tuple[np.ndarray, np.ndarray]:
    """
    Génère un signal sinusoïdal sur 10 périodes, échantillonné à une
    fréquence 6 fois supérieure à la fréquence du signal.

    Parameters
    ----------
    period : float
        Période du signal sinusoïdal, en secondes.
    amplitude : float
        Amplitude du signal.

    Returns
    -------
    time_vector : numpy.ndarray
        Vecteur temps généré, en secondes.
    signal : numpy.ndarray
        Valeurs du signal sinusoïdal correspondantes.
    """
    frequency = 1 / period
    sampling_frequency = 6 * frequency
    Te = 1 / sampling_frequency

    # 10 périodes à 6 points par période = 60 points. Le nombre de points est
    # fixé par un ENTIER : np.arange(0, 10*period, Te) avec des flottants peut
    # produire un point de trop ou de moins à cause des arrondis.
    n_points = round(10 * sampling_frequency * period)
    time_vector = np.arange(n_points) * Te

    signal = amplitude * np.sin(2 * np.pi * frequency * time_vector)
    return time_vector, signal


# =============================================================================
# Question 8 : Tester cette fonction avec une période de 30 ms et afficher
#              le signal ainsi généré.
# =============================================================================
t_30ms, sig_30ms = generate_sine_10_periods(period=0.030, amplitude=2)

plt.figure()
plt.plot(t_30ms, sig_30ms, color="green", marker="o", label="Période = 30 ms")
plt.xlabel("Temps (s)")
plt.ylabel("Amplitude")
plt.title("Signal généré par generate_sine_10_periods (période 30 ms)")
plt.legend()
plt.grid()
plt.savefig(FIG_DIR / "ex4_q8_fonction_30ms.png", dpi=100)
plt.show()

# Note : avec seulement 6 points par période, la sinusoïde a un rendu très
# "anguleux" (voir marker="o" pour bien visualiser les points réels) :
# c'est volontaire dans l'énoncé (fe = 6 x f), et un bon point de discussion
# en écho à la question 4 (6 points/période est théoriquement suffisant pour
# respecter Nyquist -2x- mais reste visuellement grossier).


# =============================================================================
# Question 9 : Compléter la fonction précédente pour qu'elle prenne un
#              vecteur temps en argument supplémentaire (valeur par défaut :
#              une liste vide). Si vide, comportement identique à avant.
#              Sinon, générer le signal sur ce vecteur temps. Renvoyer un
#              message si la fréquence d'échantillonnage n'est pas correcte.
# =============================================================================
def generate_sine_10_periods_v2(
    period: float,
    amplitude: float,
    time_vector: np.ndarray | list = [],
) -> tuple[np.ndarray, np.ndarray]:
    """
    Génère un signal sinusoïdal, soit sur 10 périodes avec une fréquence
    d'échantillonnage 6 fois supérieure à la fréquence du signal (comportement
    par défaut), soit sur un vecteur temps fourni par l'utilisateur.

    Parameters
    ----------
    period : float
        Période du signal sinusoïdal, en secondes.
    amplitude : float
        Amplitude du signal.
    time_vector : numpy.ndarray or list, optional
        Vecteur temps sur lequel générer le signal. Si vide (défaut),
        un vecteur temps est généré automatiquement sur 10 périodes avec
        fe = 6 x f.

    Returns
    -------
    time_vector : numpy.ndarray
        Vecteur temps utilisé (généré ou fourni).
    signal : numpy.ndarray
        Valeurs du signal sinusoïdal correspondantes.
    """
    frequency = 1 / period

    # len(time_vector) == 0 fonctionne à la fois pour une liste vide [] et
    # pour un tableau Numpy vide np.array([]) : plus robuste que
    # "time_vector == []", qui provoquerait une erreur avec un ndarray non
    # vide (comparaison élément par élément, résultat ambigu pour un if).
    if len(time_vector) == 0:
        sampling_frequency = 6 * frequency
        Te = 1 / sampling_frequency
        n_points = round(10 * sampling_frequency * period)   # 10 périodes
        time_vector = np.arange(n_points) * Te
    else:
        time_vector = np.asarray(time_vector)
        # On déduit la fréquence d'échantillonnage réelle du vecteur temps
        # fourni, à partir de l'écart moyen entre points consécutifs.
        Te_fourni = np.mean(np.diff(time_vector))
        sampling_frequency = 1 / Te_fourni

        # Critère de Nyquist-Shannon : il faut fe > 2 x f pour reconstruire
        # le signal sans ambiguïté (repliement de spectre sinon).
        if sampling_frequency <= 2 * frequency:
            print(
                f"ATTENTION : fréquence d'échantillonnage insuffisante "
                f"(fe = {sampling_frequency:.1f} Hz, signal à {frequency:.1f} Hz). "
                f"Le critère de Nyquist (fe > 2 x f) n'est pas respecté : "
                f"le signal généré ne sera pas exploitable."
            )

    signal = amplitude * np.sin(2 * np.pi * frequency * time_vector)
    return time_vector, signal


# -----------------------------------------------------------------------
# NOTE IMPORTANTE SUR L'ARGUMENT PAR DÉFAUT MUTABLE (piège Python classique)
# -----------------------------------------------------------------------
# La signature `time_vector: ... = []` reproduit fidèlement l'énoncé, mais
# c'est un piège Python bien connu : une valeur par défaut MUTABLE (liste,
# dict...) est créée UNE SEULE FOIS à la définition de la fonction, et
# partagée entre tous les appels qui ne fournissent pas cet argument. Ici,
# la fonction ne modifie jamais time_vector en place (elle le réaffecte
# localement avec `time_vector = np.arange(...)`), donc il n'y a PAS de bug
# dans ce cas précis. Mais c'est une bonne occasion de montrer le piège aux
# étudiants avec un contre-exemple simple :
#
#     def ajoute(valeur, ma_liste=[]):
#         ma_liste.append(valeur)   # <- modifie l'objet par défaut en place
#         return ma_liste
#     print(ajoute(1))   # [1]
#     print(ajoute(2))   # [1, 2]  <- surprise : la liste précédente est réutilisée !
#
# La pratique recommandée en dehors de tout contexte pédagogique imposé
# serait d'utiliser `time_vector=None` puis `if time_vector is None: ...`
# à l'intérieur de la fonction.


# =============================================================================
# Question 10 : Tester cette nouvelle fonctionnalité.
# =============================================================================
# Cas 1 : sans vecteur temps fourni -> comportement identique à la question 8.
t_defaut, sig_defaut = generate_sine_10_periods_v2(period=0.030, amplitude=2)
print("Cas par défaut : nombre de points générés =", len(t_defaut))

# Cas 2 : vecteur temps fourni, correctement échantillonné.
t_manuel_ok = np.linspace(0, 0.3, 1000)  # très largement suffisant pour 30 ms
_, sig_manuel_ok = generate_sine_10_periods_v2(0.030, 2, time_vector=t_manuel_ok)

plt.figure()
plt.plot(t_manuel_ok, sig_manuel_ok, label="Vecteur temps fourni (bien échantillonné)")
plt.xlabel("Temps (s)")
plt.ylabel("Amplitude")
plt.title("Question 10 - vecteur temps fourni par l'utilisateur")
plt.legend()
plt.grid()
plt.savefig(FIG_DIR / "ex4_q10_vecteur_fourni_ok.png", dpi=100)
plt.show()

# Cas 3 : vecteur temps fourni, mal échantillonné (doit afficher le message).
t_manuel_ko = np.linspace(0, 0.3, 5)  # bien trop peu de points pour 30 ms
_, sig_manuel_ko = generate_sine_10_periods_v2(0.030, 2, time_vector=t_manuel_ko)

# -----------------------------------------------------------------------
# POINTS DE VIGILANCE POUR L'ENCADRANT
# -----------------------------------------------------------------------
# - np.arange(0, duration, Te) peut, à cause des arrondis flottants, générer
#   parfois un point de plus ou de moins que prévu (contrairement à
#   linspace, où le nombre de points est fixé explicitement). Le signaler si
#   des étudiants s'étonnent d'avoir 60 ou 61 points au lieu de 60 pile pour
#   10 périodes à 6 points/période.
# - Vérifier que les étudiants ne confondent pas 'fréquence d'échantillonnage
#   du signal généré par la fonction' (fixée à 6xf, question 7-8) et
#   'fréquence d'échantillonnage déduite d'un vecteur temps fourni'
#   (question 9) : ce sont deux calculs différents dans le même exercice.
# - Le test du vecteur "mal échantillonné" (cas 3 ci-dessus) doit afficher
#   le message d'avertissement dans la console : bon test de compréhension à
#   faire vérifier aux étudiants avant de considérer l'exercice terminé.
# - Rappeler que le critère utilisé ici (fe > 2f, Nyquist strict) est un
#   MINIMUM théorique de reconstruction du signal, différent du critère
#   "confort visuel" évoqué en question 4 (qui demande bien plus de points).
#
# QUESTIONS À POSER
# -----------------------------------------------------------------------
# - Pourquoi 6 points par période à la question 7 ne donnent-ils pas une
#   belle sinusoïde à l'écran, alors que le critère de Nyquist est respecté ?
# - Que se passerait-il si l'on fournissait un vecteur temps NON régulier
#   (par exemple avec un pas qui augmente) ? Le calcul de Te par
#   np.mean(np.diff(...)) resterait-il pertinent ?
# - Pourquoi utiliser `len(time_vector) == 0` plutôt que
#   `time_vector == []` pour tester si l'argument par défaut a été utilisé ?
