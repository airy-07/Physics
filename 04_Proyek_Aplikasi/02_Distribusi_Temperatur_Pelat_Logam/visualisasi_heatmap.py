"""
Proyek: Peta suhu pelat logam pada beberapa waktu, isoterm, dan suhu pusat.

Gambar disimpan ke hasil/peta_suhu.png.
"""
import numpy as np
import matplotlib.pyplot as plt

from heat_equation_2d import HASIL, LOGAM, simulasi_pelat


def run_project():
    """Menggambar perkembangan suhu pelat aluminium dan perbandingan tiga logam."""
    t, T = simulasi_pelat("aluminium", waktu=200.0, dt=1.0, simpan_tiap=2)
    fig, ax = plt.subplots(2, 2, figsize=(10, 8), layout="constrained")
    for a, detik in zip(ax.flat[:3], (4, 20, 200)):
        i = np.argmin(np.abs(t - detik))
        p = a.imshow(T[i], origin="lower", extent=[0, 20, 0, 20], cmap="inferno", vmin=20, vmax=100)
        c = a.contour(np.linspace(0, 20, 61), np.linspace(0, 20, 61), T[i], [30, 40, 60, 80], colors="w", linewidths=0.8)
        a.clabel(c, fmt="%.0f °C", fontsize=8)
        a.set(xlabel="x (cm)", ylabel="y (cm)", title=f"Aluminium, t = {t[i]:.0f} s")
    fig.colorbar(p, ax=ax[0], label="Suhu (°C)")
    for logam in LOGAM:
        t, T = simulasi_pelat(logam, waktu=400.0, dt=2.0, simpan_tiap=1)
        ax[1, 1].plot(t, T[:, 30, 30], label=logam)
    ax[1, 1].axhline(40, color="gray", ls=":")
    ax[1, 1].set(xlabel="t (s)", ylabel="Suhu pusat (°C)", title="Perbandingan logam")
    ax[1, 1].legend()
    ax[1, 1].grid(alpha=0.3)
    HASIL.mkdir(exist_ok=True)
    fig.savefig(HASIL / "peta_suhu.png", dpi=100)
    print("Tersimpan: hasil/peta_suhu.png")


if __name__ == '__main__':
    print("=== PROYEK: PETA SUHU PELAT ===")
    run_project()
    plt.show()
