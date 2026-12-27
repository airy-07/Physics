"""
Aturan Simpson 3/8 Komposit.

Setiap tiga subinterval didekati dengan polinomial derajat 3:
    I ~ 3h/8 [ f0 + 3 f1 + 3 f2 + 2 f3 + 3 f4 + 3 f5 + 2 f6 + ... + fn ]
    galat = -(b - a) h^4 / 80 * f''''(xi)   , O(h^4)
n harus kelipatan 3. Kegunaan utamanya: digabung dengan Simpson 1/3 supaya
jumlah subinterval ganjil juga dapat ditangani.
"""
import numpy as np


def simpson_3_8(f, a, b, n=99):
    """Integral f dari a ke b dengan n subinterval (n kelipatan 3)."""
    if n < 3 or n % 3:
        raise ValueError("n harus kelipatan 3.")
    x = np.linspace(a, b, n + 1)
    y = f(x) * np.ones_like(x)
    bobot = np.full(n + 1, 3.0)
    bobot[3:-1:3] = 2.0
    bobot[[0, -1]] = 1.0
    return 3 * (b - a) / (8 * n) * (bobot @ y)


def simpson_gabungan(y, h):
    """
    Integral data berjarak sama h untuk sembarang jumlah subinterval >= 2.
    Bila jumlahnya ganjil, tiga subinterval terakhir memakai aturan 3/8.
    """
    y = np.asarray(y, dtype=float)
    n = len(y) - 1
    if n < 2:
        raise ValueError("Butuh minimal 3 titik data.")
    total = 0.0
    if n % 2:
        total = 3 * h / 8 * (y[-4] + 3 * y[-3] + 3 * y[-2] + y[-1])
        y = y[:-3]
    if len(y) >= 3:
        total += h / 3 * (y[0] + 4 * np.sum(y[1:-1:2]) + 2 * np.sum(y[2:-1:2]) + y[-1])
    return float(total)


if __name__ == '__main__':
    print("=== ATURAN SIMPSON 3/8 ===")
    print("Integral exp(-x^2) dari 0 sampai 1, eksak 0,746824132812")
    eksak = 0.746824132812427
    for n in (3, 6, 12, 24, 48):
        I = simpson_3_8(lambda x: np.exp(-x**2), 0, 1, n)
        print(f"  n = {n:3d}: {I:.12f}, galat = {abs(I - eksak):.2e}")
    x = np.linspace(0, 1, 8)
    print(f"\n7 subinterval (gabungan 1/3 + 3/8): galat = "
          f"{abs(simpson_gabungan(np.exp(-x**2), x[1]) - eksak):.2e}")
