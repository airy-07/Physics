"""
Difusi Zat dalam Cairan (Hukum Fick).

    J = -D dC/dx ,   C_t = D C_xx
Permukaan pada konsentrasi tetap C_s yang bersentuhan dengan cairan bersih:
    C(x, t) = C_s erfc( x / (2 sqrt(D t)) ) ,   kedalaman difusi ~ sqrt(D t)
Koefisien difusi partikel bulat (Stokes-Einstein): D = k_B T / (6 pi mu r).
"""
import numpy as np
import matplotlib.pyplot as plt
from math import erfc


def tanya(teks, bawaan):
    """Meminta masukan pengguna; tekan Enter untuk memakai nilai bawaan."""
    try:
        jawaban = input(f"{teks} [{bawaan}]: ").strip()
    except EOFError:
        print()
        jawaban = ""
    return type(bawaan)(jawaban) if jawaban else bawaan

KB = 1.380649e-23


def stokes_einstein(r, T=298.15, mu=0.89e-3):
    """Koefisien difusi (m^2/s) partikel berjari-jari r (m) dalam cairan."""
    return KB * T / (6 * np.pi * mu * r)


def difusi_permukaan(Cs, D, L, waktu, n=200, langkah=2000):
    """
    Difusi dari permukaan x = 0 (C = Cs) ke cairan bersih sedalam L (Crank-Nicolson).

    Kembalian:
        tuple (x, C) pada akhir `waktu`.
    """
    x = np.linspace(0, L, n + 1)
    r = D * waktu / langkah / x[1]**2
    A = np.diag(np.full(n + 1, 1 + r)) - r / 2 * (np.eye(n + 1, k=1) + np.eye(n + 1, k=-1))
    B = np.diag(np.full(n + 1, 1 - r)) + r / 2 * (np.eye(n + 1, k=1) + np.eye(n + 1, k=-1))
    for M in (A, B):
        M[0], M[0, 0] = 0, 1                 # permukaan: C tetap
    A[-1, -2], B[-1, -2] = -r, r             # dasar kedap: dC/dx = 0
    maju = np.linalg.solve(A, B)
    C = np.zeros(n + 1)
    C[0] = Cs
    for _ in range(langkah):
        C = maju @ C
    return x, C


if __name__ == '__main__':
    print("=== DIFUSI ZAT CAIR ===")
    for nama, r in (("molekul gula (0,5 nm)", 0.5e-9), ("protein (3 nm)", 3e-9), ("bakteri (0,5 um)", 0.5e-6)):
        D = stokes_einstein(r)
        print(f"  {nama:22s}: D = {D:.2e} m^2/s, waktu menempuh 1 mm ~ {1e-6 / (2 * D) / 3600:8.2f} jam")
    D = tanya("Koefisien difusi (m^2/s)", 5e-10)
    for jam in (1, 6, 24):
        t = jam * 3600
        x, C = difusi_permukaan(1.0, D, 0.05, t)
        eksak = np.array([erfc(s / (2 * np.sqrt(D * t))) for s in x])
        print(f"  t = {jam:2d} jam: kedalaman sqrt(Dt) = {1000 * np.sqrt(D * t):.2f} mm, "
              f"galat maks = {np.max(np.abs(C - eksak)):.1e}")
        plt.plot(1000 * x, C, label=f"{jam} jam")
        plt.plot(1000 * x, eksak, "k:", lw=1)
    plt.xlabel("Kedalaman (mm)")
    plt.ylabel("C/Cs")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()
