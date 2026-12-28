"""
Persamaan Panas 2D: u_t = alpha (u_xx + u_yy).

Metode ADI (Alternating Direction Implicit) Peaceman-Rachford membagi tiap langkah
waktu menjadi dua setengah langkah: implisit pada arah x lalu pada arah y. Setiap
setengah langkah hanya berisi SPL tridiagonal. Metode ini O(dt^2, dx^2) dan selalu
stabil. Sebagai pembanding, FTCS 2D mensyaratkan r_x + r_y <= 1/2.
"""
import numpy as np
import matplotlib.pyplot as plt


def ftcs_2d(u, rx, ry):
    """Satu langkah FTCS; tepi dipertahankan."""
    if rx + ry > 0.5:
        raise ValueError("FTCS 2D tidak stabil: r_x + r_y harus <= 0,5.")
    v = u.copy()
    v[1:-1, 1:-1] += (rx * (u[2:, 1:-1] - 2 * u[1:-1, 1:-1] + u[:-2, 1:-1])
                      + ry * (u[1:-1, 2:] - 2 * u[1:-1, 1:-1] + u[1:-1, :-2]))
    return v


def _implisit_sumbu0(d, r, bawah, atas):
    """Menyelesaikan (1 + r) v_i - r/2 (v_(i-1) + v_(i+1)) = d_i untuk semua kolom sekaligus."""
    d = d.copy()
    d[0] += r / 2 * bawah
    d[-1] += r / 2 * atas
    n, a, b = len(d), -r / 2, 1 + r
    c = np.zeros(n)
    c[0] = a / b
    d[0] /= b
    for i in range(1, n):
        m = b - a * c[i - 1]
        c[i] = a / m
        d[i] = (d[i] - a * d[i - 1]) / m
    for i in range(n - 2, -1, -1):
        d[i] -= c[i] * d[i + 1]
    return d


def adi_2d(u, rx, ry):
    """
    Satu langkah penuh ADI Peaceman-Rachford; suhu tepi tetap.

    Parameter:
        u (ndarray nx x ny) : suhu saat ini (sumbu 0 = x, sumbu 1 = y).
        rx, ry (float)      : alpha dt/dx^2 dan alpha dt/dy^2.
    """
    dalam = (slice(1, -1), slice(1, -1))
    # Setengah langkah 1: implisit di x, eksplisit di y
    d = u[dalam] + ry / 2 * (u[1:-1, 2:] - 2 * u[dalam] + u[1:-1, :-2])
    v = u.copy()
    v[dalam] = _implisit_sumbu0(d, rx, u[0, 1:-1], u[-1, 1:-1])
    # Setengah langkah 2: implisit di y, eksplisit di x
    d = v[dalam] + rx / 2 * (v[2:, 1:-1] - 2 * v[dalam] + v[:-2, 1:-1])
    w = v.copy()
    w[dalam] = _implisit_sumbu0(d.T, ry, u[1:-1, 0], u[1:-1, -1]).T
    return w


if __name__ == '__main__':
    print("=== PERSAMAAN PANAS 2D ===")
    n, alpha = 41, 1.0
    x = np.linspace(0, 1, n)
    dx = x[1] - x[0]
    X, Y = np.meshgrid(x, x, indexing="ij")
    awal = np.sin(np.pi * X) * np.sin(np.pi * Y)
    T = 0.05
    eksak = awal * np.exp(-2 * np.pi**2 * alpha * T)
    for nama, metode, langkah in (("FTCS", ftcs_2d, 400), ("ADI", adi_2d, 400), ("ADI", adi_2d, 20)):
        u, r = awal.copy(), alpha * T / langkah / dx**2
        for _ in range(langkah):
            u = metode(u, r, r)
        print(f"  {nama:4s} {langkah:4d} langkah (r = {r:.2f}): galat maksimum = {np.max(np.abs(u - eksak)):.2e}")

    u = np.zeros((n, n))
    u[:, -1] = 100.0            # tepi atas dipanaskan
    for _ in range(40):
        u = adi_2d(u, 1.0, 1.0)
    plt.contourf(X, Y, u, 30, cmap="inferno")
    plt.colorbar(label="Suhu (°C)")
    plt.title(f"Pelat dengan tepi atas 100 °C, t = {40 * dx**2:.3f}")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.gca().set_aspect("equal")
    plt.show()
