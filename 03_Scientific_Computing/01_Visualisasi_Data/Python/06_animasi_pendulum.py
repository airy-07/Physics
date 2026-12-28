"""
Animasi Pendulum Sederhana dengan FuncAnimation.

    theta'' = -(g/L) sin(theta)
Persamaan diselesaikan lebih dulu dengan RK4, lalu tiap bingkai menampilkan satu langkah.
Isi SIMPAN = True untuk menulis berkas GIF (memerlukan Pillow, ikut terpasang bersama Matplotlib).
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter

SIMPAN = False
G = 9.80665


def simulasi_pendulum(theta0, L, T, dt):
    """
    Gerak pendulum tanpa redaman (RK4).

    Parameter:
        theta0 (rad), L (m), T (s) lama simulasi, dt (s) langkah waktu.
    Kembalian:
        tuple (t, theta).
    """
    f = lambda u: np.array([u[1], -G / L * np.sin(u[0])])
    n = int(round(T / dt))
    u = np.zeros((n + 1, 2))
    u[0, 0] = theta0
    for i in range(n):
        k1 = f(u[i])
        k2 = f(u[i] + dt / 2 * k1)
        k3 = f(u[i] + dt / 2 * k2)
        k4 = f(u[i] + dt * k3)
        u[i + 1] = u[i] + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return np.arange(n + 1) * dt, u[:, 0]


def animasikan(t, theta, L):
    """Membuat objek FuncAnimation. Simpan objeknya di variabel agar animasi tidak berhenti."""
    x, y = L * np.sin(theta), -L * np.cos(theta)
    fig, ax = plt.subplots()
    ax.set(xlim=(-1.2 * L, 1.2 * L), ylim=(-1.2 * L, 0.3 * L), aspect="equal")
    jejak, = ax.plot([], [], "0.7", lw=1)
    batang, = ax.plot([], [], "o-", lw=2, ms=10)
    tulisan = ax.text(0.05, 0.9, "", transform=ax.transAxes)

    def bingkai(i):
        jejak.set_data(x[max(0, i - 30):i + 1], y[max(0, i - 30):i + 1])
        batang.set_data([0, x[i]], [0, y[i]])
        tulisan.set_text(f"t = {t[i]:.2f} s")
        return jejak, batang, tulisan

    return FuncAnimation(fig, bingkai, frames=len(t), interval=1000 * (t[1] - t[0]), blit=True)


if __name__ == '__main__':
    print("=== ANIMASI PENDULUM ===")
    t, theta = simulasi_pendulum(np.radians(60), 1.0, 6.0, 0.03)
    turun = np.flatnonzero((theta[:-1] > 0) & (theta[1:] <= 0))
    lewat = t[turun] + theta[turun] / (theta[turun] - theta[turun + 1]) * t[1]
    print(f"Periode pada simpangan 60 derajat = {np.mean(np.diff(lewat)):.4f} s (sudut kecil {2 * np.pi / np.sqrt(G):.4f} s)")
    anim = animasikan(t, theta, 1.0)
    anim._init_draw()                       # menggambar bingkai pertama
    if SIMPAN:
        anim.save("pendulum.gif", writer=PillowWriter(fps=33))
        print("Tersimpan: pendulum.gif")
    print(f"Animasi {len(t)} bingkai dibuat")
    plt.show()
