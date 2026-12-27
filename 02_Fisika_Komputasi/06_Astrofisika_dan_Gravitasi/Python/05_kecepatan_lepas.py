"""
Kecepatan Lepas (Escape Velocity).

Energi total nol: v_lepas = sqrt(2 G M / R) = sqrt(2) v_orbit rendah.
Bila v < v_lepas, benda jatuh kembali dari jarak maksimum r = R / (1 - v^2/v_lepas^2).
Bila v_lepas = c, jari-jarinya adalah jari-jari Schwarzschild R_s = 2GM/c^2.
"""
import numpy as np
import matplotlib.pyplot as plt

G = 6.67430e-11
C = 299792458.0
BENDA = {"Bulan": (7.342e22, 1.7374e6), "Mars": (6.4171e23, 3.3895e6), "Bumi": (5.9722e24, 6.371e6),
         "Jupiter": (1.8982e27, 6.9911e7), "Matahari": (1.98847e30, 6.957e8)}


def kecepatan_lepas(M, R):
    """Kecepatan lepas (m/s) dari permukaan benda bermassa M (kg) dan berjari-jari R (m)."""
    return np.sqrt(2 * G * M / R)


def jari_jari_schwarzschild(M):
    """Jari-jari Schwarzschild (m)."""
    return 2 * G * M / C**2


def peluncuran(v0, M, R, T, n=20_000):
    """Gerak radial RK4 tanpa atmosfer; berhenti saat kembali ke permukaan. Kembalian (t, r)."""
    f = lambda u: np.array([u[1], -G * M / u[0]**2])
    dt, u = T / n, np.array([R, v0], dtype=float)
    r = [R]
    for _ in range(n):
        k1 = f(u)
        k2 = f(u + dt / 2 * k1)
        k3 = f(u + dt / 2 * k2)
        k4 = f(u + dt * k3)
        u = u + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        if u[0] < R:
            break
        r.append(u[0])
    return np.arange(len(r)) * dt, np.array(r)


if __name__ == '__main__':
    print("=== KECEPATAN LEPAS ===")
    for nama, (M, R) in BENDA.items():
        print(f"  {nama:9s}: v lepas = {kecepatan_lepas(M, R) / 1000:7.2f} km/s, "
              f"jari-jari Schwarzschild = {jari_jari_schwarzschild(M):.3g} m")
    M, R = BENDA["Bumi"]
    ve = kecepatan_lepas(M, R)
    for f in (0.7, 0.9, 1.0, 1.1):
        t, r = peluncuran(f * ve, M, R, 6e4)
        plt.plot(t / 3600, r / R, label=f"v = {f} v lepas")
        if f < 1:
            print(f"  v = {f} v lepas: jarak maksimum = {r.max() / R:.4f} R (teori {1 / (1 - f**2):.4f} R)")
    plt.xlabel("t (jam)")
    plt.ylabel("r / R Bumi")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()
