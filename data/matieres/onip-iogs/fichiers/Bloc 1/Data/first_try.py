
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Digital methods / Semester 5 / Institut d'Optique

Generation and visualization of a sine signal.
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


numpy_matplotlib = """python -m pip install numpy matplotlib"""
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