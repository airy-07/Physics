"""
Persamaan Gelombang 2D: u_tt = c^2 (u_xx + u_yy) pada membran dengan tepi terikat.

    u^(n+1) = 2 u^n - u^(n-1) + C^2 (u_kanan + u_kiri + u_atas + u_bawah - 4 u^n)
dengan C = c dt / dx dan dx = dy. Syarat stabilnya C <= 1/sqrt(2) ~ 0,707.
Frekuensi eksak membran persegi satuan: f_mn = c/2 sqrt(m^2 + n^2).
"""
import numpy as np
import matplotlib.pyplot as plt


def laplacian(u):
    """Laplacian lima titik (dx = 1) untuk titik dalam."""
    return u[2:, 1:-1] + u[:-2, 1:-1] + u[1:-1, 2:] + u[1:-1, :-2] - 4 * u[1:-1, 1:-1]


def gelombang_2d(u0, C, langkah):
    """
    Memajukan membran dari simpangan awal u0 dengan kecepatan awal nol.

    Kembalian:
        ndarray: simpangan setelah `langkah` langkah waktu.
    """
    if not 0 < C <= 1 / np.sqrt(2):
        raise ValueError("Skema tidak stabil: C harus <= 1/sqrt(2).")
    lama = np.array(u0, dtype=float)
    lama[[0, -1], :] = lama[:, [0, -1]] = 0
    if langkah == 0:
        return lama
    u = lama.copy()
    u[1:-1, 1:-1] += C**2 / 2 * laplacian(lama)
    for _ in range(langkah - 1):
        baru = np.zeros_like(u)
        baru[1:-1, 1:-1] = 2 * u[1:-1, 1:-1] - lama[1:-1, 1:-1] + C**2 * laplacian(u)
        lama, u = u, baru
    return u


if __name__ == '__main__':
    print("=== PERSAMAAN GELOMBANG 2D ===")
    C = 0.5
    print("Mode (1,2) setelah satu periode, galat terhadap solusi eksak:")
    for n in (21, 41, 81):
        x = np.linspace(0, 1, n)
        X, Y = np.meshgrid(x, x, indexing="ij")
        u0 = np.sin(np.pi * X) * np.sin(2 * np.pi * Y)
        dt = C * x[1]
        langkah = int(round(2 / np.sqrt(5) / dt))
        u = gelombang_2d(u0, C, langkah)
        g = np.max(np.abs(u - u0 * np.cos(np.pi * np.sqrt(5) * langkah * dt)))
        print(f"  kisi {n:3d} x {n:3d}: {g:.2e}")
    n = 121
    x = np.linspace(0, 1, n)
    X, Y = np.meshgrid(x, x, indexing="ij")
    awal = np.exp(-((X - 0.5)**2 + (Y - 0.5)**2) / 0.002)
    fig, ax = plt.subplots(1, 3, figsize=(11, 3.5))
    for a, k in zip(ax, (0, 60, 150)):
        u = gelombang_2d(awal, C, k)
        a.imshow(u.T, origin="lower", extent=(0, 1, 0, 1), cmap="RdBu", vmin=-0.3, vmax=0.3)
        a.set_title(f"t = {k * C * x[1]:.2f}")
    plt.show()
