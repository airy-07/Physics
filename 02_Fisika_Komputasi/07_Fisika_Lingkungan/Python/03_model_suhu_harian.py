"""
Model Suhu Harian: neraca energi permukaan dan pencocokan data.

    C dT/dt = (1 - albedo) S(t) + eps_a sigma T_udara^4 - eps sigma T^4 - h (T - T_udara)
S(t) radiasi Matahari, C kapasitas kalor per luas. Suhu maksimum terjadi beberapa saat
setelah tengah hari karena permukaan menyimpan panas. Data dari 07_Dataset dipakai untuk
membuat perkiraan suhu per jam dengan gelombang sinus.
"""
import csv
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

SIGMA = 5.670374419e-8
DATA = Path(__file__).resolve().parents[3] / "07_Dataset" / "data_suhu_harian.csv"


def simulasi_permukaan(S_maks=850.0, albedo=0.2, eps=0.95, eps_atm=0.8, h=15.0, C=1.0e5,
                       T_udara=lambda j: 300.15 + 4 * np.cos(2 * np.pi * (j - 14) / 24), hari=5, n=1440):
    """
    Suhu permukaan (K) pada hari terakhir simulasi (RK4, langkah 86400/n detik).

    Parameter:
        S_maks (W/m^2), h (W/m^2/K), C (J/m^2/K).
    Kembalian:
        tuple (jam, suhu).
    """
    def f(jam, T):
        S = S_maks * max(0.0, np.sin(np.pi * (jam % 24 - 6) / 12)) if 6 <= jam % 24 <= 18 else 0.0
        Ta = T_udara(jam % 24)
        return ((1 - albedo) * S + eps_atm * SIGMA * Ta**4 - eps * SIGMA * T**4 - h * (T - Ta)) / C

    dt, T, hasil = 24 / n, 300.0, []
    for k in range(hari * n):
        jam = k * dt
        if k >= (hari - 1) * n:
            hasil.append(T)
        s = dt * 3600
        k1 = f(jam, T)
        k2 = f(jam + dt / 2, T + s / 2 * k1)
        k3 = f(jam + dt / 2, T + s / 2 * k2)
        k4 = f(jam + dt, T + s * k3)
        T += s / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return np.arange(n) * dt, np.array(hasil)


def suhu_sinus(jam, T_min, T_maks, jam_maks=14.0):
    """Perkiraan suhu udara per jam dari suhu minimum dan maksimum harian."""
    return (T_maks + T_min) / 2 + (T_maks - T_min) / 2 * np.cos(2 * np.pi * (jam - jam_maks) / 24)


if __name__ == '__main__':
    print("=== MODEL SUHU HARIAN ===")
    for nama, C, alb in (("aspal", 1.0e5, 0.10), ("rumput", 6.0e4, 0.25), ("beton putih", 1.0e5, 0.60)):
        jam, T = simulasi_permukaan(C=C, albedo=alb)
        print(f"  {nama:12s}: {T.min() - 273.15:.1f} sampai {T.max() - 273.15:.1f} C, maksimum pukul {jam[T.argmax()]:.1f}")
        plt.plot(jam, T - 273.15, label=nama)
    with open(DATA, encoding="utf-8") as berkas:
        data = list(csv.DictReader(berkas))
    tmin = np.array([float(b["suhu_min"]) for b in data])
    tmaks = np.array([float(b["suhu_max"]) for b in data])
    print(f"Data {data[0]['tanggal']} s.d. {data[-1]['tanggal']}: rata-rata min {tmin.mean():.2f} C, maks {tmaks.mean():.2f} C")
    plt.plot(jam, suhu_sinus(jam, tmin.mean(), tmaks.mean()), "k--", label="Udara (dari data)")
    plt.xlabel("Jam")
    plt.ylabel("Suhu (°C)")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()
