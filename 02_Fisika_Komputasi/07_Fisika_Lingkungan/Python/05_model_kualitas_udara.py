"""
Model Kualitas Udara Kotak (Box Model) dan indeks ISPU.

Udara kota dianggap satu kotak yang tercampur rata:
    dC/dt = E/H + (u/L)(C_latar - C) - k C
E emisi per luas (ug/m^2/s), H tinggi lapisan campuran, L panjang kota, u angin, k peluruhan.
    C tunak = (E/H + u C_latar/L) / (u/L + k)
ISPU dihitung dengan interpolasi linier antar-batas konsentrasi. Batas PM2.5 24 jam di
bawah mengikuti Permen LHK No. P.14 Tahun 2020.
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

BATAS_PM25 = [0.0, 15.5, 55.4, 150.4, 250.4, 500.0]      # ug/m^3
BATAS_ISPU = [0, 50, 100, 200, 300, 500]
KATEGORI = ["Baik", "Sedang", "Tidak sehat", "Sangat tidak sehat", "Berbahaya"]


def ispu_pm25(C):
    """Nilai ISPU dan kategorinya untuk konsentrasi PM2.5 rata-rata 24 jam (ug/m^3)."""
    nilai = float(np.interp(C, BATAS_PM25, BATAS_ISPU))
    i = min(int(np.searchsorted(BATAS_ISPU, nilai, side="left")) - 1, 4)
    return nilai, KATEGORI[max(i, 0)]


def simulasi_kotak(E, H, u, L, C_latar=10.0, k=0.0, C0=None, jam=72, dt=60.0):
    """
    Konsentrasi terhadap waktu; E, H, dan u adalah fungsi dari jam.

    Kembalian:
        tuple (jam, C). Setiap langkah memakai solusi eksak untuk koefisien tetap.
    """
    n = int(jam * 3600 / dt)
    t = np.arange(n + 1) * dt / 3600
    C = np.empty(n + 1)
    C[0] = C_latar if C0 is None else C0
    for i in range(n):
        s = t[i] + dt / 7200
        laju = u(s) / L + k
        tunak = (E(s) / H(s) + u(s) / L * C_latar) / laju
        C[i + 1] = tunak + (C[i] - tunak) * np.exp(-laju * dt)
    return t, C


if __name__ == '__main__':
    print("=== MODEL KUALITAS UDARA ===")
    L = tanya("Panjang kota (km)", 20.0) * 1000
    tetap = lambda v: (lambda s: v)
    t, C = simulasi_kotak(tetap(5.0), tetap(500.0), tetap(3.0), L)
    print(f"Kondisi tetap: C akhir = {C[-1]:.3f}, tunak teori = {5 / 500 * L / 3 + 10:.3f} ug/m^3")
    emisi = lambda s: 1.5 + 4 * np.exp(-((s % 24 - 7.5) / 1.5)**2) + 4 * np.exp(-((s % 24 - 18) / 2)**2)
    campur = lambda s: 200 + 1000 * max(0.0, np.sin(np.pi * (s % 24 - 7) / 12))
    angin = lambda s: 1.5 + 1.5 * max(0.0, np.sin(np.pi * (s % 24 - 8) / 12))
    t, C = simulasi_kotak(emisi, campur, angin, L)
    akhir = t >= 48
    rata = C[akhir].mean()
    nilai, kategori = ispu_pm25(rata)
    print(f"Dengan jam sibuk: rata-rata 24 jam = {rata:.1f} ug/m^3, ISPU = {nilai:.0f} ({kategori})")
    print(f"Puncak {C[akhir].max():.0f} ug/m^3 pada pukul {t[akhir][C[akhir].argmax()] % 24:.1f}")
    plt.plot(t[akhir] - 48, C[akhir])
    plt.xlabel("Jam")
    plt.ylabel("PM2.5 (µg/m³)")
    plt.grid(alpha=0.3)
    plt.show()
