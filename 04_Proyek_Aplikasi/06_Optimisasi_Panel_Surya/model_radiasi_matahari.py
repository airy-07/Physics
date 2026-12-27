"""
Proyek: Radiasi Matahari pada panel miring.

    sudut datang : cos(th) = cos z cos b + sin z sin b cos(A - Ap)
    radiasi panel: G = B cos(th) + D (1 + cos b)/2 + rho (B cos z + D)(1 - cos b)/2
z sudut zenit, A azimut Matahari, b kemiringan panel, Ap arah panel (derajat dari utara,
searah jarum jam). B radiasi langsung langit cerah, D radiasi baur, rho pantulan tanah.
Awan dimodelkan dengan indeks kecerahan kc (0 sampai 1) yang mengurangi radiasi langsung
dan menambah bagian baur.
"""
import numpy as np
import matplotlib.pyplot as plt

KONSTANTA_SURYA = 1361.0


def posisi_matahari(lintang, hari, jam):
    """
    Kosinus zenit dan vektor arah Matahari (timur, utara, atas).

    Parameter:
        lintang (derajat, selatan negatif), hari (1-365), jam (waktu Matahari).
    """
    hari, jam = np.broadcast_arrays(np.asarray(hari, dtype=float), np.asarray(jam, dtype=float))
    phi = np.radians(lintang)
    d = np.radians(23.45) * np.sin(2 * np.pi * (284 + hari) / 365)
    w = np.radians(15 * (jam - 12))
    atas = np.sin(phi) * np.sin(d) + np.cos(phi) * np.cos(d) * np.cos(w)
    timur = -np.cos(d) * np.sin(w)
    utara = np.cos(phi) * np.sin(d) - np.sin(phi) * np.cos(d) * np.cos(w)
    return atas, np.stack([timur, utara, atas])


def radiasi_panel(lintang, hari, jam, miring, azimut, kc=1.0, rho=0.2):
    """Radiasi (W/m^2) pada panel dengan kemiringan dan arah azimut (derajat)."""
    cz, arah = posisi_matahari(lintang, hari, jam)
    siang = cz > 0.01
    c = np.where(siang, cz, 1.0)
    z = np.degrees(np.arccos(np.clip(c, 0, 1)))
    AM = 1 / (c + 0.50572 * (96.07995 - z)**-1.6364)
    langsung = np.where(siang, KONSTANTA_SURYA * 0.7**(AM**0.678), 0.0)
    B = langsung * kc
    D = langsung * c * (0.1 + 0.35 * (1 - kc))
    b, a = np.radians(miring), np.radians(azimut)
    normal = np.array([np.sin(b) * np.sin(a), np.sin(b) * np.cos(a), np.cos(b)])
    datang = np.maximum(np.tensordot(normal, arah, axes=1), 0)
    return B * datang + D * (1 + np.cos(b)) / 2 + rho * (B * c + D) * (1 - np.cos(b)) / 2


def energi_harian(lintang, hari, miring, azimut, kc=1.0):
    """Energi harian (kWh/m^2) untuk satu atau banyak hari."""
    jam = np.arange(0.05, 24, 0.1)
    G = radiasi_panel(lintang, np.atleast_1d(hari)[:, None], jam[None], miring, azimut,
                      np.broadcast_to(kc, np.atleast_1d(hari).shape)[:, None])
    return G.sum(axis=1) * 0.1 / 1000


def run_project(lintang=-6.2):
    """Memeriksa model dan membandingkan beberapa posisi panel di Jakarta."""
    cz, _ = posisi_matahari(lintang, 80, 12)
    print(f"Lintang {lintang}: tinggi Matahari tengah hari 21 Maret = {np.degrees(np.arcsin(cz)):.1f} derajat "
          f"(teori {90 - abs(lintang) :.1f} +/- 0.5)")
    hari = np.arange(1, 366)
    for nama, m, a in (("mendatar", 0, 0), ("miring 10 ke utara", 10, 0), ("miring 10 ke selatan", 10, 180),
                       ("miring 30 ke utara", 30, 0), ("tegak ke timur", 90, 90)):
        print(f"  Panel {nama:21s}: {energi_harian(lintang, hari, m, a).mean():.3f} kWh/m^2 per hari (langit cerah)")
    for m, a, nama in ((0, 0, "Mendatar"), (10, 0, "Miring 10° ke utara"), (10, 180, "Miring 10° ke selatan")):
        plt.plot(hari, energi_harian(lintang, hari, m, a), label=nama)
    plt.xlabel("Hari ke-")
    plt.ylabel("Energi harian (kWh/m²)")
    plt.legend()
    plt.grid(alpha=0.3)


if __name__ == '__main__':
    print("=== PROYEK: RADIASI PADA PANEL MIRING ===")
    run_project()
    plt.show()
