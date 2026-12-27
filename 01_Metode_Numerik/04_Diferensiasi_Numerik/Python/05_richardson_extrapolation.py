"""
Ekstrapolasi Richardson.

Bila aproksimasi D(h) mempunyai galat c h^2 + d h^4 + ..., dua nilai dengan h dan
h/2 dapat digabung untuk menghapus suku galat terbesar:
    D_baru = [4 D(h/2) - D(h)] / 3        , galat O(h^4)
Diulang dalam tabel:
    R[i,j] = R[i,j-1] + (R[i,j-1] - R[i-1,j-1]) / (4^j - 1).
Akurasi tinggi tercapai tanpa memakai h yang sangat kecil.
"""
import numpy as np


def tanya(teks, bawaan):
    """Meminta masukan pengguna; tekan Enter untuk memakai nilai bawaan."""
    try:
        jawaban = input(f"{teks} [{bawaan}]: ").strip()
    except EOFError:
        print()
        jawaban = ""
    return type(bawaan)(jawaban) if jawaban else bawaan


def richardson(f, x, h=0.5, tingkat=6):
    """
    Turunan pertama f di x dari beda pusat yang diekstrapolasi.

    Parameter:
        h (float)     : langkah awal.
        tingkat (int) : jumlah baris tabel.
    Kembalian:
        ndarray segitiga bawah R; hasil terbaik adalah R[-1, -1].
    """
    R = np.full((tingkat, tingkat), np.nan)
    for i in range(tingkat):
        hi = h / 2**i
        R[i, 0] = (f(x + hi) - f(x - hi)) / (2 * hi)
        for j in range(1, i + 1):
            R[i, j] = R[i, j - 1] + (R[i, j - 1] - R[i - 1, j - 1]) / (4**j - 1)
    return R


if __name__ == '__main__':
    print("=== EKSTRAPOLASI RICHARDSON ===")
    f, eksak = lambda x: np.exp(x) * np.sin(x), lambda x: np.exp(x) * (np.sin(x) + np.cos(x))
    x = tanya("Turunan exp(x) sin(x) di x", 1.0)
    R = richardson(f, x)
    print("\nTabel galat |R[i,j] - eksak|:")
    for i, baris in enumerate(R):
        print("  " + "  ".join(f"{abs(v - eksak(x)):.1e}" for v in baris[:i + 1]))
    print(f"\nHasil = {R[-1, -1]:.14f}\nEksak = {eksak(x):.14f}")
