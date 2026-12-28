"""
Pendulum Sederhana tanpa pendekatan sudut kecil.

    theta'' = -(g/L) sin(theta)
Sudut kecil : T0 = 2 pi sqrt(L/g)
Umum        : T = 4 sqrt(L/g) K(sin(theta0/2)),
K adalah integral eliptik lengkap jenis pertama, dihitung dengan rata-rata
aritmetika-geometri (AGM): T = T0 / AGM(1, cos(theta0/2)).
"""
import numpy as np
import matplotlib.pyplot as plt


def tanya(teks, bawaan):
    """Meminta masukan pengguna; tekan Enter untuk memakai nilai bawaan."""
    try:
        jawaban = input(f"{teks} [{bawaan}]: ").strip()
    except EOFError:
        print()
        jawaban = ""
    return type(bawaan)(jawaban) if jawaban else bawaan

GRAVITASI_G = 9.80665


def periode_eksak(theta0, L, g=GRAVITASI_G):
    """Periode pendulum (s) dengan simpangan awal theta0 (rad) dan panjang L (m)."""
    a, b = 1.0, np.cos(theta0 / 2)
    while abs(a - b) > 1e-15:
        a, b = (a + b) / 2, np.sqrt(a * b)
    return 2 * np.pi * np.sqrt(L / g) / a


def simulasi(theta0, omega0, L, T, n, g=GRAVITASI_G):
    """Simulasi velocity Verlet; mengembalikan (t, theta, omega)."""
    t, dt = np.linspace(0, T, n + 1), T / n
    th, om = np.zeros(n + 1), np.zeros(n + 1)
    th[0], om[0] = theta0, omega0
    for i in range(n):
        a = -g / L * np.sin(th[i])
        th[i + 1] = th[i] + om[i] * dt + a * dt**2 / 2
        om[i + 1] = om[i] + (a - g / L * np.sin(th[i + 1])) * dt / 2
    return t, th, om


def periode_dari_data(t, th):
    """Periode rata-rata dari saat theta memotong nol ke arah negatif (interpolasi linier)."""
    i = np.where((th[:-1] > 0) & (th[1:] <= 0))[0]
    potong = t[i] + (t[i + 1] - t[i]) * th[i] / (th[i] - th[i + 1])
    return np.mean(np.diff(potong))


if __name__ == '__main__':
    print("=== PENDULUM SEDERHANA ===")
    L = tanya("Panjang tali (m)", 1.0)
    T0 = periode_eksak(0, L)
    print(f"Periode sudut kecil = {T0:.5f} s")
    print("sudut   T eksak (s)   T simulasi (s)   selisih dari sudut kecil")
    for d in (5, 20, 45, 90, 150):
        t, th, om = simulasi(np.radians(d), 0, L, 10 * T0, 20_000)
        T = periode_eksak(np.radians(d), L)
        print(f"{d:4d}°   {T:.5f}       {periode_dari_data(t, th):.5f}          {100 * (T / T0 - 1):6.2f} %")
    TH, OM = np.meshgrid(np.linspace(-2 * np.pi, 2 * np.pi, 300), np.linspace(-8, 8, 200))
    E = OM**2 / 2 - GRAVITASI_G / L * np.cos(TH)
    plt.contour(TH, OM, E, 20, cmap="viridis")
    plt.contour(TH, OM, E, [GRAVITASI_G / L], colors="r")
    plt.title("Ruang fase (merah: batas antara mengayun dan berputar)")
    plt.xlabel("θ (rad)")
    plt.ylabel("ω (rad/s)")
    plt.show()
