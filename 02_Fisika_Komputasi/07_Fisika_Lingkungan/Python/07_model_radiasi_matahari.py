"""
Model Radiasi Matahari pada permukaan horizontal, langit cerah.

    deklinasi (Cooper) : d = 23,45 sin[360 (284 + n)/365]
    sudut zenit        : cos z = sin(phi) sin(d) + cos(phi) cos(d) cos(w)
    sudut jam          : w = 15 (jam Matahari - 12) derajat
    radiasi langsung   : I = 1361 * 0,7^(AM^0,678) , AM = massa udara (Kasten-Young)
Radiasi baur didekati 10 % dari radiasi langsung.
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

KONSTANTA_SURYA = 1361.0


def deklinasi(n):
    """Deklinasi Matahari (rad) pada hari ke-n dalam setahun."""
    return np.radians(23.45) * np.sin(2 * np.pi * (284 + n) / 365)


def cos_zenit(lintang, n, jam):
    """Kosinus sudut zenit; lintang dalam derajat (selatan negatif), jam = waktu Matahari."""
    p, d, w = np.radians(lintang), deklinasi(n), np.radians(15 * (np.asarray(jam) - 12))
    return np.sin(p) * np.sin(d) + np.cos(p) * np.cos(d) * np.cos(w)


def radiasi_cerah(lintang, n, jam):
    """Radiasi global horizontal (W/m^2) langit cerah."""
    cz = np.maximum(cos_zenit(lintang, n, jam), 0)
    z = np.degrees(np.arccos(cz))
    AM = 1 / (cz + 0.50572 * (96.07995 - z)**-1.6364)
    I = KONSTANTA_SURYA * 0.7**(AM**0.678)
    return np.where(cz > 0, I * (cz + 0.1), 0.0)


def panjang_hari(lintang, n):
    """Lama siang (jam) menurut geometri."""
    return 24 / np.pi * np.arccos(np.clip(-np.tan(np.radians(lintang)) * np.tan(deklinasi(n)), -1, 1))


if __name__ == '__main__':
    print("=== RADIASI MATAHARI ===")
    lintang = tanya("Lintang (derajat, selatan negatif)", -6.2)
    jam = np.linspace(0, 24, 1441)
    for nama, n in (("21 Maret", 80), ("21 Juni", 172), ("23 September", 266), ("21 Desember", 355)):
        G = radiasi_cerah(lintang, n, jam)
        print(f"  {nama:13s}: siang {panjang_hari(lintang, n):.2f} jam, puncak {G.max():.0f} W/m^2, "
              f"total {np.sum(G) * jam[1] / 1000:.2f} kWh/m^2")
        plt.plot(jam, G, label=nama)
    print(f"  Pembanding di lintang 50 utara: siang {panjang_hari(50, 172):.1f} jam (Juni), {panjang_hari(50, 355):.1f} jam (Desember)")
    plt.xlabel("Waktu Matahari (jam)")
    plt.ylabel("Radiasi (W/m²)")
    plt.title(f"Langit cerah, lintang {lintang}°")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()
