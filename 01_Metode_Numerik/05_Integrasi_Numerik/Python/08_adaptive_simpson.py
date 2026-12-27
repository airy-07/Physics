"""
Simpson Adaptif.

Interval dibagi hanya di tempat yang membutuhkan. Dengan S(a,b) nilai Simpson pada
seluruh interval dan S(a,c) + S(c,b) pada dua paruhnya, galat ditaksir dengan
    E ~ [ S(a,c) + S(c,b) - S(a,b) ] / 15 .
Bila |E| > toleransi, kedua paruh diproses lagi dengan toleransi separuhnya.
Cocok untuk fungsi yang berubah tajam di sebagian kecil interval.
"""
import numpy as np


def simpson_adaptif(f, a, b, tol=1e-10, maks_kedalaman=50):
    """
    Integral f dari a ke b dengan toleransi galat mutlak tol.

    Kembalian:
        tuple (integral, jumlah evaluasi fungsi).
    """
    def simpson(fa, fm, fb, lebar):
        return lebar / 6 * (fa + 4 * fm + fb)

    jumlah = 3

    def bagi(a, b, fa, fm, fb, S, tol, sisa):
        nonlocal jumlah
        m = (a + b) / 2
        fkiri, fkanan = f((a + m) / 2), f((m + b) / 2)
        jumlah += 2
        Skiri, Skanan = simpson(fa, fkiri, fm, m - a), simpson(fm, fkanan, fb, b - m)
        E = (Skiri + Skanan - S) / 15
        if abs(E) <= tol:
            return Skiri + Skanan + E    # koreksi Richardson
        if sisa == 0:
            raise RuntimeError("Kedalaman maksimum tercapai; mungkin ada singularitas.")
        return (bagi(a, m, fa, fkiri, fm, Skiri, tol / 2, sisa - 1)
                + bagi(m, b, fm, fkanan, fb, Skanan, tol / 2, sisa - 1))

    fa, fm, fb = f(a), f((a + b) / 2), f(b)
    return bagi(a, b, fa, fm, fb, simpson(fa, fm, fb, b - a), tol, maks_kedalaman), jumlah


if __name__ == '__main__':
    print("=== SIMPSON ADAPTIF ===")
    eps = 1e-3
    f = lambda x: eps / ((x - 0.3)**2 + eps**2)      # puncak Lorentz yang sangat tajam
    eksak = np.arctan(0.7 / eps) + np.arctan(0.3 / eps)
    print("Puncak Lorentz selebar 0,001 di x = 0,3 pada [0, 1]")
    for tol in (1e-4, 1e-7, 1e-10):
        I, n = simpson_adaptif(f, 0.0, 1.0, tol)
        print(f"  tol = {tol:.0e}: I = {I:.12f}, galat = {abs(I - eksak):.1e}, {n} evaluasi")
    x = np.linspace(0, 1, 1001)
    y = f(x)
    I = (y[0] + 4 * y[1:-1:2].sum() + 2 * y[2:-1:2].sum() + y[-1]) / 3000
    print(f"  Simpson biasa 1001 evaluasi: galat = {abs(I - eksak):.1e}")
