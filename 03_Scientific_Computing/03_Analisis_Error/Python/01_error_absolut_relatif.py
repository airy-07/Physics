"""
Galat Absolut dan Relatif, serta sumber galat numerik.

    absolut = |x - x_benar| ,   relatif = |x - x_benar| / |x_benar|
Galat pemotongan berasal dari memotong deret; galat pembulatan berasal dari bilangan
komputer yang hanya menyimpan sekitar 16 angka (epsilon mesin 2,2e-16). Mengurangkan
dua bilangan yang hampir sama menghilangkan angka penting (pembatalan).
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


def galat(x, benar):
    """Galat absolut dan relatif (relatif = nan bila nilai benar 0)."""
    a = abs(x - benar)
    return a, a / abs(benar) if benar else float("nan")


def angka_penting(x, benar):
    """Perkiraan banyaknya angka penting yang benar."""
    r = galat(x, benar)[1]
    return 16 if r == 0 else max(0, int(np.floor(-np.log10(2 * r))))


def eksp_deret(x, n):
    """exp(x) dengan n suku deret Taylor."""
    suku = jumlah = 1.0
    for k in range(1, n):
        suku *= x / k
        jumlah += suku
    return jumlah


if __name__ == '__main__':
    print("=== GALAT ABSOLUT DAN RELATIF ===")
    ukur, benar = tanya("Nilai pengukuran", 9.72), tanya("Nilai acuan", 9.81)
    a, r = galat(ukur, benar)
    print(f"Absolut = {a:.4g}, relatif = {100 * r:.3g} %")
    for nama, x in (("22/7", 22 / 7), ("355/113", 355 / 113)):
        a, r = galat(x, np.pi)
        print(f"  pi ~ {nama:7s}: absolut {a:.1e}, relatif {r:.1e}, {angka_penting(x, np.pi)} angka penting benar")
    print(f"exp(-20) dari deret langsung = {eksp_deret(-20.0, 100):.6e}, dari 1/exp(20) = {1 / eksp_deret(20.0, 100):.6e}, "
          f"benar = {np.exp(-20.0):.6e}")
    b = 1e8                                     # akar kecil x^2 - 1e8 x + 1 = 0
    print(f"Akar kecil: rumus abc = {(b - np.sqrt(b * b - 4)) / 2:.6e}, bentuk stabil = {2 / (b + np.sqrt(b * b - 4)):.6e}")
    h = np.logspace(-16, 0, 100)
    plt.loglog(h, np.abs((np.sin(1 + h) - np.sin(1)) / h - np.cos(1)) + 1e-20, label="Beda maju")
    plt.loglog(h, np.abs((np.sin(1 + h) - np.sin(1 - h)) / (2 * h) - np.cos(1)) + 1e-20, label="Beda pusat")
    plt.xlabel("h")
    plt.ylabel("Galat absolut turunan sin(1)")
    plt.title("Kiri: pembulatan, kanan: pemotongan")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()
