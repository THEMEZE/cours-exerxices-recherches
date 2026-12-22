# -*- coding: utf-8 -*-
"""
Bloc AM - Vérification du théorème de Bedrosian (enveloppe par signal analytique).

Théorème : si m est réel à spectre dans [-B, B] et f0 > B, alors H[m(t) cos(2 pi f0 t)] = m(t) sin(2 pi f0 t).
Conséquence : le module du signal analytique de m cos(...) vaut |m|.
Test 1 : cas conforme (f0 = 2000 Hz, B = 300 Hz) -> erreur à la précision machine.
Test 2 : cas violé (f0 = 1000 Hz, B = 1500 Hz) -> erreur d'ordre 1.
Test 3 : sur data_01 (porteuse 2000 Hz, modulante 400 Hz, fenêtre à nombre entier de périodes),
         enveloppe par module du signal analytique puis ajustement -> indice m.
"""
import numpy as np
from scipy.signal import hilbert

from am_utils import DATA_DIR, read_oscilloscope_csv

fs, N = 40_000, 4000
t = np.arange(N) / fs                       # 0.1 s : f0 et raies de m sur la grille (df = 10 Hz)


def erreur(f0, B):
    m = sum(np.cos(2 * np.pi * f * t + f) for f in np.arange(50, B + 1, 50))
    s = m * np.cos(2 * np.pi * f0 * t)
    h = np.imag(hilbert(s))
    return np.max(np.abs(h - m * np.sin(2 * np.pi * f0 * t))) / np.max(np.abs(m))


e1, e2 = erreur(2000, 300), erreur(1000, 1500)
print(f"Test 1 (f0 = 2000 > B = 300)  : erreur relative max = {e1:.1e}")
print(f"Test 2 (f0 = 1000 < B = 1500) : erreur relative max = {e2:.2f}")
assert e1 < 1e-10 and e2 > 0.1

_, v = read_oscilloscope_csv(DATA_DIR / "data_01.csv")
tt = np.arange(v.size) / 25_000
env = np.abs(hilbert(v - v.mean()))
J = np.column_stack([np.ones_like(tt), np.cos(2 * np.pi * 400 * tt), np.sin(2 * np.pi * 400 * tt)])
(a0, a1, b1), *_ = np.linalg.lstsq(J, env, rcond=None)
m_idx = np.hypot(a1, b1) / a0
print(f"Test 3 (data_01) : enveloppe analytique, a0 = {a0:.4f} V, indice de modulation m = {m_idx:.3f} (spectre : 0.501)")
assert abs(m_idx - 0.501) < 0.02
