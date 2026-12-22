import cmath
import numpy as np

def racines_reelles(a, b, c):
    """a, b, c reels avec a != 0 : renvoie les racines reelles (0, 1 ou 2)."""
    delta = b**2 - 4 * a * c
    if delta > 0:
        return ((-b - delta**0.5) / (2 * a), (-b + delta**0.5) / (2 * a))
    elif delta == 0:
        return (-b / (2 * a),)
    else:
        return ()

def racines(a, b, c, tol=1e-12):
    """a, b, c reels OU complexes : renvoie toutes les racines complexes."""
    if abs(a) < tol:                       # equation du premier degre
        if abs(b) < tol:
            raise ValueError("equation degeneree : a = b = 0")
        return (-c / b,)
    delta = b**2 - 4 * a * c
    if abs(delta) < tol:                   # racine double
        return (-b / (2 * a),)
    s = cmath.sqrt(delta)                  # racine carree complexe
    return ((-b - s) / (2 * a), (-b + s) / (2 * a))

def racines_np(a, b, c):
    """Version vectorisee : a, b, c tableaux Numpy de meme forme."""
    a, b, c = (np.asarray(t, dtype=complex) for t in (a, b, c))
    delta = b**2 - 4 * a * c
    s = np.sqrt(delta)
    return (-b - s) / (2 * a), (-b + s) / (2 * a)

def verifie(a, b, c, rac):
    return [abs(a * x**2 + b * x + c) for x in rac]

if __name__ == "__main__":
    tests = [(1, -3, 2), (1, 2, 1), (1, 1, 1), (1, 0, 1),
             (1, -(3 + 1j), 2 + 2j), (1j, 1 - 3j, -2 + 2j), (0, 2, -4)]
    for a, b, c in tests:
        r = racines(a, b, c)
        print((a, b, c), r, max(verifie(a, b, c, r)))
    print(racines_reelles(1, -3, 2), racines_reelles(1, 1, 1))
    A = np.array([1, 1, 1]); B = np.array([-3, 2, 1]); C = np.array([2, 1, 1])
    print(racines_np(A, B, C))
    print(np.roots([1j, 1 - 3j, -2 + 2j]))
