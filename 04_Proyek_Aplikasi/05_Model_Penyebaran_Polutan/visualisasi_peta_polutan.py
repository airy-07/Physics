"""
Proyek: Peta konsentrasi polutan dan paparan di beberapa lokasi.

Gambar disimpan ke hasil/peta_polutan.png.
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm

from advection_diffusion_pollutant import HASIL, skenario_kota

LOKASI = {"Sekolah": (9000, 5500), "Pasar": (12_000, 8500), "Perumahan": (16_000, 6000)}      # contoh, dalam meter


def run_project():
    """Menggambar peta pada tiga waktu dan grafik paparan."""
    h = 100.0
    t, C = skenario_kota(h)
    fig, ax = plt.subplots(2, 2, figsize=(11, 7.5), layout="constrained")
    for a, i in zip(ax.flat[:3], (2, 5, 8)):
        p = a.imshow(np.maximum(C[i], 0.1), origin="lower", extent=[0, 20, 0, 14], cmap="YlOrRd", norm=LogNorm(1, 300))
        a.contour(np.linspace(0.05, 19.95, 200), np.linspace(0.05, 13.95, 140), C[i], [15], colors="k", linewidths=0.8)
        for nama, (x, y) in LOKASI.items():
            a.plot(x / 1000, y / 1000, "b^", ms=5)
            a.annotate(nama, (x / 1000, y / 1000), fontsize=8, xytext=(4, 4), textcoords="offset points")
        a.set(xlabel="x (km)", ylabel="y (km)", title=f"t = {t[i] / 60:.0f} menit (garis hitam: 15 µg/m³)")
    fig.colorbar(p, ax=ax[0], label="Konsentrasi (µg/m³)")
    for nama, (x, y) in LOKASI.items():
        c = C[:, int(y / h), int(x / h)]
        ax[1, 1].plot(t / 60, c, "o-", ms=3, label=nama)
        print(f"  {nama:10s}: rata-rata {np.sum((c[1:] + c[:-1]) / 2 * np.diff(t)) / t[-1]:6.1f} ug/m^3, puncak {c.max():6.1f} ug/m^3")
    ax[1, 1].set(xlabel="t (menit)", ylabel="Konsentrasi (µg/m³)", title="Paparan di tiga lokasi")
    ax[1, 1].legend()
    ax[1, 1].grid(alpha=0.3)
    HASIL.mkdir(exist_ok=True)
    fig.savefig(HASIL / "peta_polutan.png", dpi=100)
    print("Tersimpan: hasil/peta_polutan.png")


if __name__ == '__main__':
    print("=== PROYEK: PETA POLUTAN ===")
    run_project()
    plt.show()
