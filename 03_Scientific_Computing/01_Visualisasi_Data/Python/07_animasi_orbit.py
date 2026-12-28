"""
Animasi Orbit Planet bagian dalam tata surya.

Posisi dihitung langsung dari persamaan Kepler M = E - e sin E, sehingga tidak ada
galat yang menumpuk. Planet bergerak lebih cepat di dekat Matahari (hukum II Kepler).
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter

SIMPAN = False
# sumbu semi-mayor (AU), eksentrisitas, bujur perihelion (derajat)
PLANET = {"Merkurius": (0.3871, 0.2056, 77.46), "Venus": (0.7233, 0.0068, 131.6),
          "Bumi": (1.0000, 0.0167, 102.9), "Mars": (1.5237, 0.0934, 336.1)}


def posisi(t, a, e, bujur):
    """Posisi heliosentrik (x, y) dalam AU pada waktu t (tahun sejak perihelion)."""
    M = 2 * np.pi * np.asarray(t, dtype=float) / a**1.5
    E = M + e * np.sin(M)
    for _ in range(20):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    x, y = a * (np.cos(E) - e), a * np.sqrt(1 - e**2) * np.sin(E)
    c, s = np.cos(np.radians(bujur)), np.sin(np.radians(bujur))
    return c * x - s * y, s * x + c * y


def animasikan(t):
    """Membuat animasi keempat planet untuk array waktu t (tahun)."""
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.plot(0, 0, "o", color="orange", ms=14)
    ax.set(xlim=(-1.8, 1.8), ylim=(-1.8, 1.8), aspect="equal", xlabel="x (AU)", ylabel="y (AU)")
    jalur, titik = {}, {}
    for nama, elemen in PLANET.items():
        ax.plot(*posisi(np.linspace(0, elemen[0]**1.5, 300), *elemen), "0.8", lw=0.8)
        jalur[nama] = posisi(t, *elemen)
        titik[nama], = ax.plot([], [], "o", label=nama)
    ax.legend(loc="upper right", fontsize=8)
    judul = ax.set_title("")

    def bingkai(i):
        for nama, (x, y) in jalur.items():
            titik[nama].set_data([x[i]], [y[i]])
        judul.set_text(f"Hari ke-{365.25 * t[i]:.0f}")
        return [*titik.values(), judul]

    return FuncAnimation(fig, bingkai, frames=len(t), interval=30)


if __name__ == '__main__':
    print("=== ANIMASI ORBIT ===")
    t = np.linspace(0, 1.88, 400)
    for nama, elemen in PLANET.items():
        r = np.hypot(*posisi(np.linspace(0, elemen[0]**1.5, 5001), *elemen))
        print(f"  {nama:9s}: jarak ke Matahari {r.min():.3f} sampai {r.max():.3f} AU, periode {elemen[0]**1.5 * 365.25:.0f} hari")
    anim = animasikan(t)
    anim._init_draw()
    if SIMPAN:
        anim.save("orbit.gif", writer=PillowWriter(fps=30))
        print("Tersimpan: orbit.gif")
    plt.show()
