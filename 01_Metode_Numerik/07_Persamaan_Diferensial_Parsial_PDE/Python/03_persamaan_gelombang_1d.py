"""
Persamaan Gelombang 1D: u_tt = c^2 u_xx.

Skema leapfrog (beda pusat dalam ruang dan waktu):
    u_i^(n+1) = 2 u_i^n - u_i^(n-1) + C^2 (u_(i+1)^n - 2 u_i^n + u_(i-1)^n)
dengan bilangan Courant C = c dt / dx. Syarat stabil Courant-Friedrichs-Lewy (CFL)
adalah C <= 1; pada C = 1 skema ini eksak di titik kisi. Kedua ujung tali terikat.
"""
import numpy as np
import matplotlib.pyplot as plt


def tanya(teks, bawaan):
    """Meminta masukan pengguna; tekan Enter untuk memakai nilai bawaan."""
    try:
        jawaban = input(f"{teks} [{bawaan}]: ").strip()
    except EOFError:
        print()
        jawaban = ""
    return type(bawaan)(jawaban) if jawaban else bawaan


def gelombang_1d(u0, v0, C, dt, langkah):
    """
    Simulasi tali dengan kedua ujung terikat.

    Parameter:
        u0, v0 (ndarray) : simpangan dan kecepatan awal.
        C (float)        : bilangan Courant, 0 < C <= 1.
        dt (float)       : langkah waktu.
        langkah (int)    : jumlah langkah.
    Kembalian:
        ndarray (langkah+1, nx): simpangan pada setiap waktu.
    """
    if not 0 < C <= 1:
        raise ValueError("Skema tidak stabil: bilangan Courant harus 0 < C <= 1.")
    U = np.zeros((langkah + 1, len(u0)))
    U[0] = u0
    U[0, [0, -1]] = 0
    if langkah:
        # Langkah pertama dari deret Taylor agar tetap orde 2
        U[1, 1:-1] = (U[0, 1:-1] + dt * np.asarray(v0)[1:-1]
                      + C**2 / 2 * (U[0, 2:] - 2 * U[0, 1:-1] + U[0, :-2]))
    for n in range(1, langkah):
        U[n + 1, 1:-1] = (2 * U[n, 1:-1] - U[n - 1, 1:-1]
                          + C**2 * (U[n, 2:] - 2 * U[n, 1:-1] + U[n, :-2]))
    return U


if __name__ == '__main__':
    print("=== PERSAMAAN GELOMBANG 1D ===")
    c, L, nx = 1.0, 1.0, 101
    C = tanya("Bilangan Courant", 0.8)
    x = np.linspace(0, L, nx)
    dt = C * (x[1] - x[0]) / c
    n = int(round(2 * L / c / dt))
    U = gelombang_1d(np.sin(np.pi * x), np.zeros(nx), C, dt, n)
    eksak = np.sin(np.pi * x) * np.cos(np.pi * c * n * dt)
    print(f"Gelombang berdiri setelah satu periode: galat = {np.max(np.abs(U[-1] - eksak)):.2e}")
    U = gelombang_1d(np.exp(-((x - 0.3) / 0.05)**2), np.zeros(nx), C, dt, n)
    for k in (0, n // 8, n // 4, n // 2):
        plt.plot(x, U[k], label=f"t = {k * dt:.2f} s")
    plt.title("Pulsa terbelah dua dan memantul terbalik di ujung terikat")
    plt.xlabel("x (m)")
    plt.ylabel("u")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()
