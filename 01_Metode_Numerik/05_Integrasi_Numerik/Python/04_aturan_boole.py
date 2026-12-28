"""
Aturan Boole Komposit.

Setiap empat subinterval didekati dengan polinomial derajat 4:
    I ~ 2h/45 [ 7 f0 + 32 f1 + 12 f2 + 32 f3 + 7 f4 ]
    galat komposit = -2 (b - a) h^6 / 945 * f^(6)(xi)   , O(h^6)
n harus kelipatan 4. Hasilnya eksak untuk polinomial derajat <= 5.
"""
import numpy as np


def boole(f, a, b, n=100):
    """Integral f dari a ke b dengan n subinterval (n kelipatan 4)."""
    if n < 4 or n % 4:
        raise ValueError("n harus kelipatan 4.")
    x = np.linspace(a, b, n + 1)
    y = f(x) * np.ones_like(x)
    bobot = np.array([32.0, 12.0, 32.0, 14.0] * (n // 4))  # bobot x1..xn
    bobot[-1] = 7.0
    return 2 * (b - a) / (45 * n) * (7 * y[0] + bobot @ y[1:])


if __name__ == '__main__':
    print("=== ATURAN BOOLE ===")
    print("Uji derajat ketelitian pada integral x^p dari 0 sampai 1 (n = 4):")
    for p in range(8):
        print(f"  p = {p}: galat = {abs(boole(lambda x: x**p, 0, 1, 4) - 1 / (p + 1)):.1e}")
    print("\nIntegral 1/(1+x) dari 0 sampai 1 = ln 2:")
    lama = None
    for n in (4, 8, 16, 32):
        g = abs(boole(lambda x: 1 / (1 + x), 0, 1, n) - np.log(2))
        print(f"  n = {n:3d}: galat = {g:.2e}" + (f", rasio = {lama / g:.1f}" if lama else ""))
        lama = g
    print("Rasio mendekati 64 menunjukkan galat O(h^6).")
