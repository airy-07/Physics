"""
Proyek: Animasi pendulum ganda.

Tiga pendulum dengan keadaan awal berbeda 0,001 rad mula-mula bergerak bersama, lalu
berpisah. Animasi disimpan ke hasil/pendulum_ganda.gif.
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter

from pendulum_ganda import HASIL, posisi, simulasi


def buat_animasi(t, lintasan, fps):
    """Animasi beberapa pendulum; lintasan = daftar hasil posisi()."""
    fig, ax = plt.subplots(figsize=(4.5, 4.5))
    ax.set(xlim=(-2.2, 2.2), ylim=(-2.2, 2.2), aspect="equal")
    ax.set_axis_off()
    batang = [ax.plot([], [], "o-", lw=2, ms=6)[0] for _ in lintasan]
    jejak = [ax.plot([], [], lw=0.8, color=b.get_color(), alpha=0.6)[0] for b in batang]
    tulisan = ax.text(0.02, 0.95, "", transform=ax.transAxes)

    def bingkai(i):
        for b, j, (x1, y1, x2, y2) in zip(batang, jejak, lintasan):
            b.set_data([0, x1[i], x2[i]], [0, y1[i], y2[i]])
            j.set_data(x2[max(0, i - 25):i + 1], y2[max(0, i - 25):i + 1])
        tulisan.set_text(f"t = {t[i]:.1f} s")
        return [*batang, *jejak, tulisan]

    return FuncAnimation(fig, bingkai, frames=len(t), interval=1000 / fps, blit=True)


def run_project(fps=20, T=10.0):
    """Menghitung gerak tiga pendulum dan menyimpan GIF."""
    awal = np.stack([[np.radians(120) + 1e-3 * k, np.radians(-10), 0, 0] for k in range(3)], axis=1)
    t, U = simulasi(awal, T)
    lompat = int(round(1000 / fps))
    t, U = t[::lompat], U[::lompat]
    anim = buat_animasi(t, [posisi(U[:, :, k]) for k in range(3)], fps)
    HASIL.mkdir(exist_ok=True)
    anim.save(HASIL / "pendulum_ganda.gif", writer=PillowWriter(fps=fps), dpi=60)
    print(f"Tersimpan: hasil/pendulum_ganda.gif ({len(t)} bingkai)")
    return anim


if __name__ == '__main__':
    print("=== PROYEK: ANIMASI PENDULUM GANDA ===")
    animasi = run_project()                     # disimpan agar animasi tidak terhapus
    plt.show()
