"""
Persamaan Difusi dengan Syarat Batas Neumann: c_t = D c_xx, c_x = 0 di dinding.

Dinding yang tidak tembus zat membuat massa total tetap. Skema dirumuskan dengan
fluks di antarmuka sel, F = -D dc/dx, sehingga massa kekal secara diskret:
    c_i^(n+1) = c_i^n - dt/dx (F_(i+1/2) - F_(i-1/2))
Solusi untuk pelepasan titik di domain luas:
    c(x, t) = M / sqrt(4 pi D t) exp(-x^2 / (4 D t)) , varians = 2 D t.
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


def difusi_neumann(c0, D, dx, dt, langkah):
    """
    Difusi 1D dengan dinding kedap di kedua ujung.

    Parameter:
        c0 (ndarray) : konsentrasi rata-rata tiap sel.
        D (float)    : koefisien difusi.
    Kembalian:
        ndarray: konsentrasi pada waktu akhir.
    """
    if D * dt / dx**2 > 0.5:
        raise ValueError("Tidak stabil: D dt/dx^2 harus <= 0,5.")
    c = np.array(c0, dtype=float)
    F = np.zeros(len(c) + 1)            # fluks di dinding tetap nol
    for _ in range(langkah):
        F[1:-1] = -D * np.diff(c) / dx
        c -= dt / dx * np.diff(F)
    return c


if __name__ == '__main__':
    print("=== PERSAMAAN DIFUSI (DINDING KEDAP) ===")
    D = tanya("Koefisien difusi (cm^2/s)", 0.1)
    n, L = 201, 10.0
    dx = L / n
    x = (np.arange(n) + 0.5) * dx - L / 2
    dt = 0.4 * dx**2 / D
    c0 = np.zeros(n)
    c0[n // 2] = 1 / dx                 # satu satuan massa di tengah
    for t in (0.5 / D * 0.1, 0.5 / D):
        langkah = int(round(t / dt))
        t = langkah * dt
        c = difusi_neumann(c0, D, dx, dt, langkah)
        eksak = np.exp(-x**2 / (4 * D * t)) / np.sqrt(4 * np.pi * D * t)
        print(f"t = {t:6.2f} s: massa = {c.sum() * dx:.12f}, varians = {np.sum(x**2 * c) * dx:.4f} "
              f"(2Dt = {2 * D * t:.4f}), galat maks = {np.max(np.abs(c - eksak)):.2e}")
        plt.plot(x, c, label=f"t = {t:.2f} s")
        plt.plot(x, eksak, "k:", lw=1)
    c = difusi_neumann(c0, D, dx, dt, 60_000)
    print(f"Keadaan akhir seragam: maks - min = {c.max() - c.min():.1e}, rata-rata = {c.mean():.4f}")
    plt.xlabel("x (cm)")
    plt.ylabel("Konsentrasi")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()
