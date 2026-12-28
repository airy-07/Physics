"""
Difusi Panas dalam Tanah.

    T_t = alpha T_zz ,   T(0, t) = Tm + A cos(w t)
Solusi periodik: T(z, t) = Tm + A exp(-z/d) cos(w t - z/d) ,  d = sqrt(2 alpha/w)
Kedalaman redaman d sekitar 10-15 cm untuk siklus harian dan 2-3 m untuk siklus tahunan.
Makin dalam, perubahan suhu makin kecil dan makin terlambat.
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


def kedalaman_redaman(alpha, periode):
    """Kedalaman redaman (m) untuk difusivitas alpha (m^2/s) dan periode (s)."""
    return np.sqrt(alpha * periode / np.pi)


def suhu_tanah(z, t, Tm, A, alpha, periode):
    """Suhu periodik eksak di kedalaman z (m) pada waktu t (s) sejak suhu permukaan maksimum."""
    d = kedalaman_redaman(alpha, periode)
    return Tm + A * np.exp(-z / d) * np.cos(2 * np.pi * t / periode - z / d)


def simulasi(Tm, A, alpha, periode, L, siklus=12, nz=80, nt=400):
    """
    Simulasi Crank-Nicolson; dasar tanah pada suhu rata-rata.

    Kembalian:
        tuple (z, T) dengan T berukuran (nt + 1, nz + 1) untuk siklus terakhir.
    """
    z = np.linspace(0, L, nz + 1)
    dt = periode / nt
    r = alpha * dt / z[1]**2
    K = r / 2 * (np.eye(nz + 1, k=1) + np.eye(nz + 1, k=-1) - 2 * np.eye(nz + 1))
    K[0] = K[-1] = 0
    maju = np.linalg.solve(np.eye(nz + 1) - K, np.eye(nz + 1))
    B = np.eye(nz + 1) + K
    T, hasil = np.full(nz + 1, float(Tm)), []
    T[0] = Tm + A
    for k in range(siklus * nt + 1):
        if k >= (siklus - 1) * nt:
            hasil.append(T)
        kanan = B @ T
        kanan[0], kanan[-1] = Tm + A * np.cos(2 * np.pi * (k + 1) / nt), Tm
        T = maju @ kanan
    return z, np.array(hasil)


if __name__ == '__main__':
    print("=== DIFUSI PANAS DALAM TANAH ===")
    alpha = tanya("Difusivitas tanah (m^2/s)", 5e-7)
    hari, tahun = 86400.0, 365.25 * 86400
    d = kedalaman_redaman(alpha, hari)
    print(f"Kedalaman redaman: harian {100 * d:.1f} cm, tahunan {kedalaman_redaman(alpha, tahun):.2f} m")
    z, T = simulasi(27, 8, alpha, hari, 8 * d)
    t = np.linspace(0, hari, len(T))
    eksak = suhu_tanah(z[None, :], t[:, None], 27, 8, alpha, hari)
    print(f"Galat maksimum simulasi = {np.max(np.abs(T - eksak)):.2e} C")
    for cm in (0, 5, 10, 20, 50):
        i = np.argmin(np.abs(z - cm / 100))
        print(f"  Kedalaman {100 * z[i]:4.1f} cm: ayunan suhu +/- {np.ptp(T[:, i]) / 2:.2f} C, "
              f"terlambat {z[i] / d * 24 / (2 * np.pi):.1f} jam")
        plt.plot(t / 3600, T[:, i], label=f"{100 * z[i]:.0f} cm")
    plt.xlabel("Jam setelah suhu permukaan maksimum")
    plt.ylabel("Suhu (°C)")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()
