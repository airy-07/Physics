"""
Hukum Bernoulli untuk fluida ideal (tak termampatkan, tanpa gesekan, tunak).

    P + rho v^2 / 2 + rho g h = tetap di sepanjang garis arus
Penerapan:
    Torricelli : v = sqrt(2 g h) dari lubang di dinding tangki
    Venturi    : Q = A1 A2 sqrt[ 2 dP / (rho (A1^2 - A2^2)) ]
    Tabung Pitot: v = sqrt(2 dP / rho)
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


def tekanan_kedua(P1, v1, h1, v2, h2, rho=1000.0):
    """Tekanan (Pa) di titik 2 dari keadaan titik 1."""
    return P1 + rho * (v1**2 - v2**2) / 2 + rho * GRAVITASI_G * (h1 - h2)


def debit_venturi(D1, D2, dP, rho=1000.0):
    """Debit (m^3/s) dari beda tekanan dP (Pa) antara penampang berdiameter D1 > D2 (m)."""
    A1, A2 = np.pi * D1**2 / 4, np.pi * D2**2 / 4
    return A1 * A2 * np.sqrt(2 * dP / (rho * (A1**2 - A2**2)))


def pengosongan_tangki(H, D_tangki, D_lubang, n=2000):
    """
    Tinggi air selama tangki silinder dikosongkan lewat lubang di dasar.

    Kembalian:
        tuple (t, h) dari integrasi RK4 dh/dt = -k sqrt(h).
    """
    rasio = (D_lubang / D_tangki)**2
    k = rasio * np.sqrt(2 * GRAVITASI_G / (1 - rasio**2))
    T = 2 * np.sqrt(H) / k
    t = np.linspace(0, T, n + 1)
    dt = T / n
    f = lambda h: -k * np.sqrt(max(h, 0.0))
    h = [H]
    for _ in range(n):
        a = f(h[-1])
        b = f(h[-1] + dt / 2 * a)
        c = f(h[-1] + dt / 2 * b)
        d = f(h[-1] + dt * c)
        h.append(max(h[-1] + dt / 6 * (a + 2 * b + 2 * c + d), 0.0))
    return t, np.array(h)


if __name__ == '__main__':
    print("=== HUKUM BERNOULLI ===")
    H = tanya("Tinggi air dalam tangki (m)", 2.0)
    print(f"Kecepatan keluar lubang (Torricelli) = {np.sqrt(2 * GRAVITASI_G * H):.3f} m/s")
    Q = debit_venturi(0.10, 0.05, 5000)
    v1, v2 = Q / (np.pi * 0.05**2), Q / (np.pi * 0.025**2)
    print(f"Venturi 10 cm -> 5 cm, dP = 5 kPa: Q = {Q * 1000:.3f} L/s")
    print(f"  cek Bernoulli: dP = {200000 - tekanan_kedua(200000, v1, 0, v2, 0):.6f} Pa")
    t, h = pengosongan_tangki(H, 1.0, 0.05)
    eksak = H * (1 - t / t[-1])**2
    print(f"Waktu pengosongan tangki = {t[-1] / 60:.2f} menit, galat numerik maks = {np.max(np.abs(h - eksak)):.1e} m")
    plt.plot(t / 60, h)
    plt.xlabel("t (menit)")
    plt.ylabel("Tinggi air (m)")
    plt.grid(alpha=0.3)
    plt.show()
