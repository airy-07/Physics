"""
Proyek: Optimisasi sudut panel surya.

Mencari kemiringan dan arah panel yang memaksimalkan energi setahun. Panel memakai koreksi
suhu sederhana. Indeks kecerahan bulanan di bawah adalah nilai contoh untuk pola musim
hujan dan kemarau; ganti dengan data setempat untuk perancangan nyata.
Gambar: hasil/optimisasi_panel.png.
"""
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import minimize

from model_radiasi_matahari import energi_harian

HASIL = Path(__file__).resolve().parent / "hasil"
HARI = np.arange(1, 366, 4)
KC_BULAN = np.array([0.45, 0.45, 0.50, 0.55, 0.60, 0.65, 0.70, 0.75, 0.70, 0.60, 0.50, 0.45])


def energi_tahunan(miring, arah, lintang, kc=None):
    """Energi setahun (kWh/m^2); arah = azimut panel dalam derajat."""
    k = KC_BULAN[np.minimum((HARI - 1) * 12 // 365, 11)] if kc is None else kc
    return 365 * energi_harian(lintang, HARI, miring, arah, k).mean()


def sudut_terbaik(lintang, kc=None):
    """
    Kemiringan dan azimut terbaik (derajat).

    Peubah optimisasi adalah komponen mendatar normal panel (timur, utara), supaya azimut
    tetap terdefinisi baik saat panel hampir mendatar.
    """
    def ke_sudut(p):
        return np.degrees(np.arcsin(min(np.hypot(*p), 1.0))), np.degrees(np.arctan2(p[0], p[1])) % 360

    awal = [0.0, -np.sin(np.radians(lintang)) * 0.8]
    h = minimize(lambda p: -energi_tahunan(*ke_sudut(p), lintang, kc), awal, method="Nelder-Mead",
                 options={"xatol": 1e-4, "fatol": 1e-4})
    return *ke_sudut(h.x), -h.fun


def run_project(lintang=-6.2):
    """Optimisasi untuk Jakarta dan perbandingan antar-lintang."""
    m, a, E = sudut_terbaik(lintang)
    datar = energi_tahunan(0, 0, lintang)
    print(f"Lintang {lintang}: kemiringan terbaik {m:.1f} derajat, azimut {a:.0f} derajat, {E:.0f} kWh/m^2 per tahun")
    print(f"  Panel mendatar {datar:.0f} kWh/m^2, selisih hanya {100 * (E / datar - 1):.1f} %")
    print(f"  Kemiringan 10 derajat ke utara (hujan membersihkan debu): {100 * energi_tahunan(10, 0, lintang) / E:.1f} % dari optimum")
    for nama, hari, miring, arah in (("21 Juni, 30 derajat ke utara", 172, 30, 0), ("21 Desember, 15 derajat ke selatan", 355, 15, 180)):
        print(f"  Diatur musiman, {nama}: {energi_harian(lintang, [hari], miring, arah)[0]:.2f} kWh/m^2, "
              f"mendatar {energi_harian(lintang, [hari], 0, 0)[0]:.2f} kWh/m^2")
    lintangs = np.array([-60, -45, -30, -15, 0, 15, 30, 45, 60])
    terbaik = np.array([sudut_terbaik(l, 1.0) for l in lintangs])
    print("  Langit cerah, kemiringan terbaik: " + ", ".join(f"{l}: {t:.0f}" for l, t in zip(lintangs, terbaik[:, 0])))
    M, A = np.arange(0, 61, 5), np.arange(0, 361, 20)
    peta = np.array([[energi_tahunan(mm, aa, lintang) for aa in A] for mm in M])
    fig, ax = plt.subplots(1, 2, figsize=(11, 4), layout="constrained")
    p = ax[0].contourf(A, M, peta, 20, cmap="viridis")
    fig.colorbar(p, ax=ax[0], label="kWh/m² per tahun")
    ax[0].plot(a, m, "r*", ms=12)
    ax[0].set(xlabel="Azimut (0 = utara, 90 = timur)", ylabel="Kemiringan (derajat)", title=f"Lintang {lintang}°")
    ax[1].plot(lintangs, terbaik[:, 0], "o-")
    ax[1].plot(lintangs, np.abs(lintangs), "k:", label="kemiringan = |lintang|")
    ax[1].set(xlabel="Lintang (derajat)", ylabel="Kemiringan terbaik (derajat)", title="Langit cerah")
    ax[1].legend()
    HASIL.mkdir(exist_ok=True)
    fig.savefig(HASIL / "optimisasi_panel.png", dpi=100)
    print("Tersimpan: hasil/optimisasi_panel.png")


if __name__ == '__main__':
    print("=== PROYEK: OPTIMISASI SUDUT PANEL ===")
    run_project()
    plt.show()
