"""
Adveksi-Difusi Zat dalam Aliran Geser (dispersi Taylor).

Zat terbawa aliran Poiseuille antara dua pelat sejajar berjarak H:
    C_t + u(y) C_x = D (C_xx + C_yy) ,   u(y) = 6 U (y/H)(1 - y/H)
Setelah t >> H^2/D, zat menyebar di arah aliran seperti difusi 1D dengan koefisien efektif
    D_eff = D (1 + Pe^2 / 210) ,   Pe = U H / D
Jadi aliran geser memperbesar penyebaran jauh di atas difusi molekuler.
"""
import numpy as np
import matplotlib.pyplot as plt


def simulasi(Pe=20.0, T=3.0, panjang=40.0, nx=400, ny=20):
    """
    Simulasi dalam satuan H = D = 1 pada kerangka yang bergerak dengan kecepatan rata-rata.

    Kembalian:
        tuple (x, waktu, varians rata-rata penampang, C akhir).
    """
    dx, dy = panjang / nx, 1 / ny
    x = (np.arange(nx) + 0.5) * dx - panjang / 2
    y = (np.arange(ny) + 0.5) * dy
    u = (Pe * (6 * y * (1 - y) - 1))[None, :]
    u = u - u.mean()
    dt = 0.4 / (2 / dx**2 + 2 / dy**2 + np.abs(u).max() / dx)
    n = int(np.ceil(T / dt))
    dt = T / n
    C = np.exp(-x**2 / (2 * 0.5**2))[:, None] * np.ones((1, ny))
    C /= C.sum() * dx * dy
    waktu, varians = [0.0], [np.sum(x**2 * C.mean(axis=1)) * dx]
    for k in range(1, n + 1):
        kiri, kanan = np.roll(C, 1, 0), np.roll(C, -1, 0)
        # adveksi beda pusat + suku Lax-Wendroff agar stabil tanpa difusi semu
        adv = u * (kanan - kiri) / (2 * dx) - u**2 * dt / 2 * (kanan - 2 * C + kiri) / dx**2
        P = np.pad(C, ((0, 0), (1, 1)), mode="edge")         # dinding kedap
        dif = (kanan - 2 * C + kiri) / dx**2 + (P[:, 2:] - 2 * C + P[:, :-2]) / dy**2
        C = C + dt * (dif - adv)
        if k % 200 == 0 or k == n:
            waktu.append(k * dt)
            varians.append(np.sum(x**2 * C.mean(axis=1)) * dx / (C.sum() * dx * dy))
    return x, np.array(waktu), np.array(varians), C


if __name__ == '__main__':
    print("=== DISPERSI TAYLOR ===")
    for Pe in (0.0, 10.0, 20.0):
        x, t, s2, C = simulasi(Pe, T=1.5)
        akhir = t > 0.7
        D_eff = np.polyfit(t[akhir], s2[akhir], 1)[0] / 2
        print(f"  Pe = {Pe:4.0f}: D_eff/D simulasi = {D_eff:.3f}, teori Taylor-Aris = {1 + Pe**2 / 210:.3f}")
    plt.imshow(C.T, aspect="auto", origin="lower", extent=(x[0], x[-1], 0, 1), cmap="viridis")
    plt.colorbar(label="C")
    plt.xlabel("x/H (kerangka bergerak)")
    plt.ylabel("y/H")
    plt.title("Zat dalam aliran geser, Pe = 20")
    plt.show()
