"""
Efek Fotolistrik.

    K_maks = h f - W = e V_henti ,   f_ambang = W/h
Elektron hanya keluar bila energi foton melebihi fungsi kerja W. Intensitas cahaya
menentukan jumlah elektron, bukan energinya. Kemiringan grafik V_henti terhadap f
adalah h/e; cara ini dipakai Millikan untuk mengukur tetapan Planck.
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

H = 6.62607015e-34
C = 299792458.0
E_MUATAN = 1.602176634e-19
FUNGSI_KERJA = {"Sesium": 2.14, "Natrium": 2.36, "Seng": 4.3, "Tembaga": 4.65}      # eV


def energi_kinetik_maks(panjang_gelombang, W):
    """K maksimum (eV) untuk panjang gelombang (m) dan fungsi kerja W (eV); 0 bila tidak ada emisi."""
    return max(0.0, H * C / (panjang_gelombang * E_MUATAN) - W)


def arus_jenuh(daya, panjang_gelombang, efisiensi_kuantum):
    """Arus fotolistrik jenuh (A) untuk daya cahaya (W)."""
    return efisiensi_kuantum * daya * panjang_gelombang / (H * C) * E_MUATAN


if __name__ == '__main__':
    print("=== EFEK FOTOLISTRIK ===")
    lam = tanya("Panjang gelombang (nm)", 400.0) * 1e-9
    print(f"Energi foton = {H * C / lam / E_MUATAN:.3f} eV")
    for nama, W in FUNGSI_KERJA.items():
        K = energi_kinetik_maks(lam, W)
        ket = f"K maks = {K:.3f} eV" if K else "tidak ada emisi"
        print(f"  {nama:8s} (W = {W} eV, ambang {H * C / W / E_MUATAN * 1e9:.0f} nm): {ket}")
    print(f"Arus jenuh 1 mW, efisiensi 1 % = {arus_jenuh(1e-3, lam, 0.01) * 1e6:.2f} uA")
    rng = np.random.default_rng(0)                          # percobaan Millikan tiruan
    f = np.linspace(6e14, 1.2e15, 10)
    V = H * f / E_MUATAN - 2.36 + rng.normal(0, 0.02, len(f))
    m, c = np.polyfit(f, V, 1)
    print(f"Dari data tiruan: h = {m * E_MUATAN:.3e} J s (acuan {H:.3e}), W = {-c:.2f} eV")
    plt.plot(f / 1e14, V, "o", label="Data tiruan natrium")
    s = np.linspace(-c / m, f[-1], 10)
    plt.plot(s / 1e14, m * s + c, label="Garis terbaik")
    plt.xlabel("f (10¹⁴ Hz)")
    plt.ylabel("V henti (V)")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()
