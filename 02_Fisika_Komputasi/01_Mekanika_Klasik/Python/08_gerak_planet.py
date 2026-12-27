"""
Gerak Planet mengelilingi Matahari dan Tiga Hukum Kepler.

    r'' = -GM r / |r|^3 ,   GM = 4 pi^2 AU^3/tahun^2
Hukum I   : orbit berbentuk elips.
Hukum II  : kecepatan luas dA/dt = L/(2m) tetap.
Hukum III : T^2 = a^3 (AU dan tahun).
"""
import numpy as np
import matplotlib.pyplot as plt

GM = 4 * np.pi**2
PLANET = {"Merkurius": (0.3871, 0.2056), "Venus": (0.7233, 0.0068), "Bumi": (1.0, 0.0167),
          "Mars": (1.5237, 0.0934)}        # sumbu semi-mayor (AU), eksentrisitas


def simulasi(r0, v0, T, n):
    """Orbit dengan velocity Verlet; mengembalikan (t, r, v), r dan v berukuran (n+1, 2)."""
    t, dt = np.linspace(0, T, n + 1), T / n
    r, v = np.zeros((n + 1, 2)), np.zeros((n + 1, 2))
    r[0], v[0] = r0, v0
    a = -GM * r[0] / np.linalg.norm(r[0])**3
    for i in range(n):
        r[i + 1] = r[i] + v[i] * dt + a * dt**2 / 2
        a_baru = -GM * r[i + 1] / np.linalg.norm(r[i + 1])**3
        v[i + 1] = v[i] + (a + a_baru) * dt / 2
        a = a_baru
    return t, r, v


def syarat_awal_perihelion(a, e):
    """Posisi dan kecepatan di perihelion untuk orbit (a, e)."""
    return [a * (1 - e), 0], [0, np.sqrt(GM / a * (1 + e) / (1 - e))]


def periode_terukur(t, r):
    """Waktu dari perihelion sampai kembali melewati sumbu x positif."""
    y = r[:, 1]
    i = np.where((y[1:-1] < 0) & (y[2:] >= 0))[0][0] + 1
    return t[i] - y[i] * (t[i + 1] - t[i]) / (y[i + 1] - y[i])


if __name__ == '__main__':
    print("=== GERAK PLANET ===")
    print("planet       T simulasi   a^1,5    T^2/a^3   variasi kecepatan luas")
    for nama, (a, e) in PLANET.items():
        t, r, v = simulasi(*syarat_awal_perihelion(a, e), 1.05 * a**1.5, 8000)
        T = periode_terukur(t, r)
        luas = (r[:, 0] * v[:, 1] - r[:, 1] * v[:, 0]) / 2
        print(f"{nama:10s}  {T:9.5f}  {a**1.5:9.5f}  {T**2 / a**3:.6f}  {np.ptp(luas) / luas.mean():.1e}")
        plt.plot(r[:, 0], r[:, 1], label=nama)
    plt.plot(0, 0, "o", color="orange", ms=10)
    plt.gca().set_aspect("equal")
    plt.xlabel("x (AU)")
    plt.ylabel("y (AU)")
    plt.legend()
    plt.show()
