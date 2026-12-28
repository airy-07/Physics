"""
Proyek: Pendulum Ganda dan Kekacauan (Chaos).

Persamaan geraknya diturunkan dari Lagrangian L = K - U. Untuk energi besar geraknya kacau:
selisih awal yang sangat kecil tumbuh secara eksponensial, d(t) ~ d0 exp(lambda t), dengan
eksponen Lyapunov lambda > 0. Gerak tetap deterministik tetapi tidak dapat diramalkan lama.
Gambar: hasil/kekacauan.png.
"""
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

HASIL = Path(__file__).resolve().parent / "hasil"
G = 9.80665


def turunan(u, m1=1.0, m2=1.0, l1=1.0, l2=1.0):
    """Turunan (th1, th2, w1, w2); u boleh berukuran (4, n) untuk banyak pendulum sekaligus."""
    a, b, w1, w2 = u
    d = a - b
    c, s = np.cos(d), np.sin(d)
    M = m1 + m2
    bagi = m1 + m2 * s**2
    g1 = (-m2 * c * (l1 * w1**2 * s - G * np.sin(b)) - m2 * l2 * w2**2 * s - M * G * np.sin(a)) / (l1 * bagi)
    g2 = (M * (l1 * w1**2 * s - G * np.sin(b) + G * np.sin(a) * c) + m2 * l2 * w2**2 * s * c) / (l2 * bagi)
    return np.array([w1, w2, g1, g2])


def simulasi(u0, T, dt=0.001, **par):
    """Simulasi RK4. Kembalian (t, U) dengan U berukuran (n + 1, 4, ...)."""
    n = int(round(T / dt))
    U = np.empty((n + 1, *np.shape(u0)))
    U[0] = u0
    for i in range(n):
        k1 = turunan(U[i], **par)
        k2 = turunan(U[i] + dt / 2 * k1, **par)
        k3 = turunan(U[i] + dt / 2 * k2, **par)
        k4 = turunan(U[i] + dt * k3, **par)
        U[i + 1] = U[i] + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return np.arange(n + 1) * dt, U


def energi(U, m1=1.0, m2=1.0, l1=1.0, l2=1.0):
    """Energi mekanik untuk array keadaan (n, 4)."""
    a, b, w1, w2 = np.moveaxis(U, 1, 0)
    K = (m1 + m2) * (l1 * w1)**2 / 2 + m2 * (l2 * w2)**2 / 2 + m2 * l1 * l2 * w1 * w2 * np.cos(a - b)
    return K - (m1 + m2) * G * l1 * np.cos(a) - m2 * G * l2 * np.cos(b)


def posisi(U, l1=1.0, l2=1.0):
    """Koordinat (x1, y1, x2, y2) kedua beban."""
    x1, y1 = l1 * np.sin(U[:, 0]), -l1 * np.cos(U[:, 0])
    return x1, y1, x1 + l2 * np.sin(U[:, 1]), y1 - l2 * np.cos(U[:, 1])


def eksponen_lyapunov(u0, T=100.0, dt=0.002, tiap=50, d0=1e-8):
    """Eksponen Lyapunov terbesar (1/s) dengan menormalkan ulang selisih dua lintasan (Benettin)."""
    u = np.stack([u0, np.array(u0) + [d0, 0, 0, 0]], axis=1)
    jumlah, putaran = 0.0, int(T / (tiap * dt))
    for _ in range(putaran):
        u = simulasi(u, tiap * dt, dt)[1][-1]
        d = np.linalg.norm(u[:, 1] - u[:, 0])
        jumlah += np.log(d / d0)
        u[:, 1] = u[:, 0] + (u[:, 1] - u[:, 0]) * d0 / d
    return jumlah / (putaran * tiap * dt)


def run_project():
    """Pemeriksaan ragam normal, energi, dan kekacauan."""
    # Ragam normal sudut kecil: w^2 = (2 -+ sqrt 2) g/l, dengan th2 = +- sqrt 2 th1
    for tanda in (1, -1):
        t, U = simulasi([0.001, tanda * 0.001 * np.sqrt(2), 0, 0], 20)
        nol = np.flatnonzero(U[:-1, 0] * U[1:, 0] < 0)
        w = np.pi * (len(nol) - 1) / (t[nol[-1]] - t[nol[0]])
        print(f"  Ragam {'searah' if tanda > 0 else 'berlawanan'}: w = {w:.4f} rad/s (teori {np.sqrt((2 - tanda * np.sqrt(2)) * G):.4f})")
    awal = np.radians([120.0, -10.0, 0, 0])
    t, U = simulasi(np.stack([awal, awal + [1e-6, 0, 0, 0]], axis=1), 20)
    E = energi(U[:, :, 0])
    print(f"  Perubahan energi relatif maks dalam 20 s = {np.max(np.abs(E / E[0] - 1)):.1e}")
    beda = np.linalg.norm(U[:, :, 1] - U[:, :, 0], axis=1)
    print(f"  Selisih awal 1e-6 rad menjadi {beda[5000]:.1e} pada t = 5 s dan {beda[-1]:.1e} pada t = 20 s")
    for nama, u0 in (("kecil (5 derajat)", np.radians([5.0, 5.0, 0, 0])), ("besar (120 derajat)", awal)):
        print(f"  Eksponen Lyapunov simpangan {nama:19s} = {eksponen_lyapunov(u0):.2f} per detik")
    fig, ax = plt.subplots(1, 3, figsize=(14, 4), layout="constrained")
    for k, warna in ((0, "tab:blue"), (1, "tab:orange")):
        x = posisi(U[:, :, k])
        ax[0].plot(x[2], x[3], lw=0.6, color=warna)
        ax[1].plot(t, U[:, 1, k], color=warna, label=("Awal", "Awal + 10⁻⁶ rad")[k])
    ax[0].set(aspect="equal", xlabel="x (m)", ylabel="y (m)", title="Lintasan beban kedua")
    ax[1].set(xlabel="t (s)", ylabel="θ₂ (rad)", title="Dua lintasan hampir sama")
    ax[1].legend()
    ax[2].semilogy(t, beda)
    ax[2].set(xlabel="t (s)", ylabel="Selisih", title="Pertumbuhan eksponensial")
    HASIL.mkdir(exist_ok=True)
    fig.savefig(HASIL / "kekacauan.png", dpi=100)
    print("Tersimpan: hasil/kekacauan.png")


if __name__ == '__main__':
    print("=== PROYEK: PENDULUM GANDA ===")
    run_project()
    plt.show()
