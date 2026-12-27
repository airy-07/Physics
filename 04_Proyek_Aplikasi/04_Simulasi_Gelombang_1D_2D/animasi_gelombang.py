"""
Proyek: Animasi gelombang air dari dua celah.

Menyimpan animasi ke hasil/gelombang_2d.gif dan menampilkannya di layar.
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter

from gelombang_2d import HASIL, simulasi_2d, sumber_bidang, susunan_dua_celah


def buat_animasi(bingkai, dinding, fps=20):
    """Animasi dari array bingkai (n, ny, nx); dinding digambar hitam."""
    fig, ax = plt.subplots(figsize=(4.5, 4.5))
    m = 0.6 * np.abs(bingkai[-1]).max()
    gambar = ax.imshow(bingkai[0], origin="lower", cmap="RdBu_r", vmin=-m, vmax=m)
    ax.imshow(np.where(dinding, 1.0, np.nan), origin="lower", cmap="gray_r", vmin=0, vmax=1)
    ax.set_axis_off()
    ax.set_title("Difraksi dua celah")

    def perbarui(i):
        gambar.set_data(bingkai[i])
        return gambar,

    return FuncAnimation(fig, perbarui, frames=len(bingkai), interval=1000 / fps, blit=True)


def run_project():
    """Menghitung bingkai dan menyimpan GIF."""
    nx = ny = 240
    dinding = susunan_dua_celah(nx, ny, 70, 40, 8)
    h = simulasi_2d(nx, ny, 480, dinding, sumber_bidang(12.0), simpan_tiap=12)
    anim = buat_animasi(h["bingkai"], dinding)
    HASIL.mkdir(exist_ok=True)
    anim.save(HASIL / "gelombang_2d.gif", writer=PillowWriter(fps=20), dpi=50)
    print(f"Tersimpan: hasil/gelombang_2d.gif ({len(h['bingkai'])} bingkai)")
    return anim


if __name__ == '__main__':
    print("=== PROYEK: ANIMASI GELOMBANG ===")
    animasi = run_project()                     # disimpan agar animasi tidak terhapus
    plt.show()
