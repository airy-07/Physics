"""
Dilatasi Waktu.

    relativitas khusus : dt = gamma dt0 ,  gamma = 1/sqrt(1 - v^2/c^2)
    gravitasi          : dtau = dt sqrt(1 - 2GM/(r c^2))
Contoh: muon sinar kosmik, paradoks kembar, dan koreksi jam satelit GPS.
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

C = 299792458.0
GM_BUMI = 3.986004418e14


def gamma(v):
    """Faktor Lorentz untuk laju v (m/s)."""
    if np.any(np.abs(v) >= C):
        raise ValueError("Laju harus lebih kecil dari kecepatan cahaya.")
    return 1 / np.sqrt(1 - (np.asarray(v) / C)**2)


def koreksi_gps(r=2.6562e7, R=6.371e6):
    """Selisih jam satelit GPS terhadap jam di Bumi: (gerak, gravitasi) dalam mikrodetik per hari."""
    gerak = -GM_BUMI / r / (2 * C**2)
    gravitasi = GM_BUMI / C**2 * (1 / R - 1 / r)
    return gerak * 86400e6, gravitasi * 86400e6


if __name__ == '__main__':
    print("=== DILATASI WAKTU ===")
    b = tanya("Laju (v/c)", 0.8)
    g = float(gamma(b * C))
    print(f"gamma = {g:.5f}: perjalanan 10 tahun di Bumi = {10 / g:.3f} tahun di pesawat")
    h, v, tau = 10_000.0, 0.995 * C, 2.197e-6
    t = h / v
    print(f"Muon dari ketinggian 10 km (v = 0,995c): peluang sampai tanpa relativitas = {np.exp(-t / tau):.1e}, "
          f"dengan relativitas = {np.exp(-t / (gamma(v) * tau)):.3f}")
    a, k = koreksi_gps()
    print(f"GPS: gerak {a:.1f} + gravitasi {k:.1f} = {a + k:.1f} us/hari, "
          f"setara galat posisi {(a + k) * 1e-6 * C / 1000:.1f} km/hari")
    b = np.linspace(0, 0.995, 500)
    plt.plot(b, gamma(b * C))
    plt.xlabel("v/c")
    plt.ylabel("γ")
    plt.grid(alpha=0.3)
    plt.show()
