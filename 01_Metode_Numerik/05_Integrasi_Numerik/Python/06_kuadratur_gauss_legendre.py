"""
Kuadratur Gauss-Legendre.

    int_(-1)^(1) f(t) dt ~ sum_i w_i f(t_i)
Titik t_i adalah akar polinomial Legendre P_n dan bobotnya
    w_i = 2 / [ (1 - t_i^2) P_n'(t_i)^2 ].
Dengan n titik, hasilnya eksak untuk polinomial derajat <= 2n - 1. Interval [a, b]
dipetakan dengan x = (a + b)/2 + (b - a)/2 t.
"""
import numpy as np


def titik_bobot_legendre(n):
    """
    Titik dan bobot Gauss-Legendre pada [-1, 1], dihitung dengan Newton-Raphson.

    Kembalian: tuple (t, w), masing-masing ndarray panjang n dan t menaik.
    """
    if n < 1:
        raise ValueError("n minimal 1.")
    t = -np.cos(np.pi * (np.arange(1, n + 1) - 0.25) / (n + 0.5))  # tebakan awal yang sangat baik
    for _ in range(100):
        p0, p1 = np.ones(n), t.copy()
        for k in range(2, n + 1):    # rekursi: k P_k = (2k-1) t P_(k-1) - (k-1) P_(k-2)
            p0, p1 = p1, ((2 * k - 1) * t * p1 - (k - 1) * p0) / k
        dp = n * (t * p1 - p0) / (t**2 - 1)
        dt = p1 / dp
        t = t - dt
        if np.max(np.abs(dt)) < 1e-15:
            break
    return t, 2 / ((1 - t**2) * dp**2)


def gauss_legendre(f, a, b, n=5):
    """Integral f dari a ke b dengan n titik Gauss-Legendre."""
    t, w = titik_bobot_legendre(n)
    return (b - a) / 2 * np.sum(w * f((a + b) / 2 + (b - a) / 2 * t))


if __name__ == '__main__':
    print("=== KUADRATUR GAUSS-LEGENDRE ===")
    for n in (2, 3, 5):
        t, w = titik_bobot_legendre(n)
        print(f"n = {n}: t = {np.round(t, 6)}, w = {np.round(w, 6)}")
    print("\nIntegral exp(x) dari 0 sampai 1 (eksak e - 1):")
    for n in range(1, 8):
        print(f"  n = {n}: galat = {abs(gauss_legendre(np.exp, 0, 1, n) - (np.e - 1)):.2e}")
    t, w = titik_bobot_legendre(20)
    t0, w0 = np.polynomial.legendre.leggauss(20)
    print(f"\nSelisih dengan NumPy untuk n = 20: {np.max(np.abs(t - t0)):.1e} dan {np.max(np.abs(w - w0)):.1e}")
