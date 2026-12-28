"""
Persamaan Panas 1D: u_t = alpha u_xx.

Tiga skema beda hingga, dengan r = alpha dt / dx^2:
    FTCS            : eksplisit, O(dt, dx^2), stabil hanya bila r <= 1/2
    BTCS            : implisit,  O(dt, dx^2), selalu stabil
    Crank-Nicolson  : implisit,  O(dt^2, dx^2), selalu stabil
Skema implisit menyelesaikan SPL tridiagonal setiap langkah (algoritma Thomas).
Syarat batas: suhu tetap di kedua ujung (Dirichlet).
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


def thomas(a, b, c, d):
    """SPL tridiagonal dengan koefisien konstan: a (bawah), b (utama), c (atas)."""
    n = len(d)
    cp, dp = np.zeros(n), np.zeros(n)
    cp[0], dp[0] = c / b, d[0] / b
    for i in range(1, n):
        m = b - a * cp[i - 1]
        cp[i], dp[i] = c / m, (d[i] - a * dp[i - 1]) / m
    for i in range(n - 2, -1, -1):
        dp[i] -= cp[i] * dp[i + 1]
    return dp


def panas_1d(u0, alpha, dx, dt, langkah, skema="CN"):
    """
    Memajukan persamaan panas 1D dengan suhu ujung tetap.

    Parameter:
        u0 (ndarray)  : suhu awal, termasuk kedua ujung.
        alpha (float) : difusivitas termal (m^2/s).
        dx, dt        : jarak kisi (m) dan langkah waktu (s).
        langkah (int) : jumlah langkah waktu.
        skema (str)   : 'FTCS', 'BTCS', atau 'CN'.
    Kembalian:
        ndarray: suhu pada waktu akhir.
    """
    theta = {"FTCS": 0.0, "BTCS": 1.0, "CN": 0.5}[skema]   # bobot bagian implisit
    u, r = np.array(u0, dtype=float), alpha * dt / dx**2
    if skema == "FTCS" and r > 0.5:
        raise ValueError(f"FTCS tidak stabil: r = {r:.3f} > 0,5. Perkecil dt.")
    for _ in range(langkah):
        d = u[1:-1] + (1 - theta) * r * (u[2:] - 2 * u[1:-1] + u[:-2])
        if theta:
            d[0] += theta * r * u[0]
            d[-1] += theta * r * u[-1]
            d = thomas(-theta * r, 1 + 2 * theta * r, -theta * r, d)
        u[1:-1] = d
    return u


if __name__ == '__main__':
    print("=== PERSAMAAN PANAS 1D ===")
    alpha = tanya("Difusivitas termal (m^2/s), tembaga", 1.11e-4)
    L, nx = 1.0, 51
    x = np.linspace(0, L, nx)
    dx = x[1] - x[0]
    u0 = 100 * np.sin(np.pi * x)
    eksak = lambda t: u0 * np.exp(-alpha * (np.pi / L)**2 * t)
    T = 0.1 / alpha * L**2
    print(f"Batang 1 m, kedua ujung 0 C, t akhir = {T:.0f} s")
    for skema, n in (("FTCS", 625), ("BTCS", 625), ("CN", 625), ("BTCS", 25), ("CN", 25)):
        dt = T / n
        u = panas_1d(u0, alpha, dx, dt, n, skema)
        print(f"  {skema:4s} r = {alpha * dt / dx**2:6.2f}: galat maksimum = {np.max(np.abs(u - eksak(T))):.2e} C")
    for frak in (0, 0.25, 0.5, 1):
        plt.plot(x, panas_1d(u0, alpha, dx, T / 400, int(400 * frak)), label=f"t = {frak * T:.0f} s")
    plt.xlabel("x (m)")
    plt.ylabel("Suhu (°C)")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()
