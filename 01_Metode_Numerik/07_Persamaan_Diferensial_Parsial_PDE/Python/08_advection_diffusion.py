"""
Persamaan Adveksi-Difusi 1D: c_t + v c_x = D c_xx dengan batas periodik.

Dua diskretisasi suku adveksi:
    upwind  : memakai titik di hulu, stabil tetapi menambah difusi semu
              D_num = v dx/2 (1 - v dt/dx)
    pusat   : O(dx^2), berosilasi bila bilangan Peclet sel Pe = v dx/D > 2
Langkah waktu harus memenuhi v dt/dx <= 1 dan 2 D dt/dx^2 <= 1 (gabungan untuk
upwind: v dt/dx + 2 D dt/dx^2 <= 1; untuk pusat juga v^2 dt <= 2 D).
"""
import numpy as np
import matplotlib.pyplot as plt


def adveksi_difusi(c0, v, D, dx, dt, langkah, skema="upwind"):
    """
    Memajukan adveksi-difusi 1D periodik.

    Parameter:
        c0 (ndarray) : konsentrasi awal.
        v (float)    : kecepatan aliran (boleh negatif).
        D (float)    : koefisien difusi.
        skema (str)  : 'upwind' atau 'pusat'.
    """
    C, r = v * dt / dx, D * dt / dx**2
    stabil = abs(C) + 2 * r <= 1 + 1e-12 if skema == "upwind" else (2 * r <= 1 and C**2 <= 2 * r)
    if not stabil:
        raise ValueError(f"Parameter tidak stabil untuk skema {skema}: C = {C:.3f}, r = {r:.3f}.")
    c = np.array(c0, dtype=float)
    for _ in range(langkah):
        kiri, kanan = np.roll(c, 1), np.roll(c, -1)
        if skema == "upwind":
            adveksi = C * (c - kiri) if v >= 0 else C * (kanan - c)
        else:
            adveksi = C / 2 * (kanan - kiri)
        c = c - adveksi + r * (kanan - 2 * c + kiri)
    return c


def gauss_eksak(x, t, v, D, L, s0):
    """Solusi eksak pulsa Gauss selebar s0 pada domain periodik panjang L."""
    s2 = s0**2 + 2 * D * t
    return sum(s0 / np.sqrt(s2) * np.exp(-(x - L / 4 - v * t + k * L)**2 / (2 * s2)) for k in range(-3, 6))


if __name__ == '__main__':
    print("=== ADVEKSI-DIFUSI 1D ===")
    L, v, D, s0, T = 10.0, 1.0, 0.02, 0.4, 4.0
    for n in (100, 200, 400):
        x = np.arange(n) * L / n
        dx = L / n
        dt = 0.4 * min(dx / v, dx**2 / (2 * D), 2 * D / v**2)
        langkah = int(np.ceil(T / dt))
        dt = T / langkah
        eksak = gauss_eksak(x, T, v, D, L, s0)
        hasil = {s: adveksi_difusi(gauss_eksak(x, 0, v, D, L, s0), v, D, dx, dt, langkah, s)
                 for s in ("upwind", "pusat")}
        print(f"n = {n}: Pe sel = {v * dx / D:.2f}, " + ", ".join(
            f"galat {s} = {np.max(np.abs(c - eksak)):.3e}" for s, c in hasil.items()))
    plt.plot(x, gauss_eksak(x, 0, v, D, L, s0), "k:", label="Awal")
    plt.plot(x, eksak, "k", label="Eksak")
    for s, c in hasil.items():
        plt.plot(x, c, "--", label=f"Skema {s}")
    plt.xlabel("x")
    plt.ylabel("Konsentrasi")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()
