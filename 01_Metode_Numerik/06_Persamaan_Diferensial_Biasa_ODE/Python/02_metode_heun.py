"""
Metode Heun (Euler yang diperbaiki) untuk y' = f(t, y).

    prediktor : y* = y_n + h f(t_n, y_n)
    korektor  : y_(n+1) = y_n + h/2 [ f(t_n, y_n) + f(t_(n+1), y*) ]
Kemiringan yang dipakai adalah rata-rata kemiringan di awal dan akhir langkah.
Galat globalnya O(h^2).
"""
import numpy as np


def tanya(teks, bawaan):
    """Meminta masukan pengguna; tekan Enter untuk memakai nilai bawaan."""
    try:
        jawaban = input(f"{teks} [{bawaan}]: ").strip()
    except EOFError:
        print()
        jawaban = ""
    return type(bawaan)(jawaban) if jawaban else bawaan


def heun(f, t0, y0, t_akhir, n, verbose=False):
    """
    Menyelesaikan y' = f(t, y) dengan metode Heun, n langkah.

    Kembalian:
        tuple (t, y).
    """
    t = np.linspace(t0, t_akhir, n + 1)
    h = (t_akhir - t0) / n
    y = np.zeros((n + 1,) + np.shape(y0))
    y[0] = y0
    for i in range(n):
        k1 = np.asarray(f(t[i], y[i]))
        prediksi = y[i] + h * k1
        k2 = np.asarray(f(t[i + 1], prediksi))
        y[i + 1] = y[i] + h / 2 * (k1 + k2)
        if verbose:
            print(f"  t = {t[i + 1]:.3f}  prediksi = {prediksi:.6f}  koreksi = {y[i + 1]:.6f}")
    return t, y


if __name__ == '__main__':
    print("=== METODE HEUN ===")
    print("Pendinginan Newton: T' = -0,1 (T - 25), T(0) = 90 C")
    f = lambda t, T: -0.1 * (T - 25)
    eksak = lambda t: 25 + 65 * np.exp(-0.1 * t)
    heun(f, 0, 90.0, 20, tanya("Jumlah langkah yang ditampilkan", 5), verbose=True)
    lama = None
    for n in (5, 10, 20, 40, 80):
        t, T = heun(f, 0, 90.0, 20, n)
        g = np.max(np.abs(T - eksak(t)))
        print(f"n = {n:3d}: galat maksimum = {g:.3e} C" + (f", rasio = {lama / g:.2f}" if lama else ""))
        lama = g
    print("Rasio mendekati 4 menunjukkan orde 2.")
