
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Digital methods / Semester 5 / Institut d'Optique

Génération et visualisation d'un signal sinusoïdal (version corrigée de
seance1_intro/a_corriger/first_try.py).

Historique des modifications (voir aussi docs/CHANGELOG.md)
-----------------------------------------------------------
- numpy importé sous l'alias standard ``np`` (et non ``nu``).
- ``import matplotlib.pyplot as plt`` ajouté (NameError dans l'original).
- ``3.14`` remplacé par ``np.pi`` : l'erreur relative de 5e-4 sur la phase
  devient énorme quand 2*pi*f*t est grand.
- Échantillonnage cohérent : fe = 1 MHz >> 2 x 850 Hz (l'original avait
  fe = 2 Hz, soit un aliasing massif).
- Fonction typée et documentée (numpydoc).
- [revue] variable résiduelle ``numpy_matplotlib`` (commande pip en chaîne) supprimée :
  elle n'avait aucun effet et polluait l'espace de noms du module.
"""

import numpy as np
import numpy.typing as npt
import matplotlib.pyplot as plt


def generate_sine_signal(
    amplitude: float,
    frequency: float,
    time: npt.NDArray[np.float64]
) -> npt.NDArray[np.float64]:
    """
    Génère un signal sinusoïdal.

    Parameters
    ----------
    amplitude : float
        Amplitude du signal.
    frequency : float
        Fréquence du signal en hertz.
    time : numpy.ndarray
        Vecteur temporel en secondes.

    Returns
    -------
    numpy.ndarray
        Valeurs du signal sinusoïdal.
    """
    return amplitude * np.sin(
        2 * np.pi * frequency * time
    )


if __name__ == '__main__':
    amplitude = 20
    frequency = 850

    time = np.linspace(0, 0.01, 10001)

    signal = generate_sine_signal(
        amplitude,
        frequency,
        time
    )

    print(f"Amplitude : {amplitude}")
    print(f"Fréquence : {frequency} Hz")
    print(f"Nombre de points : {len(time)}")

    plt.figure()
    plt.plot(time, signal)

    plt.xlabel("Temps (s)")
    plt.ylabel("Amplitude")
    plt.title("Signal sinusoïdal")
    plt.grid()
    plt.show()