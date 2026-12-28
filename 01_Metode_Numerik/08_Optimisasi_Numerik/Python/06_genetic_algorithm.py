"""
Algoritma Genetika (kode bilangan real).

Sekumpulan calon solusi (populasi) berevolusi melalui:
1. Seleksi turnamen : pemenang dari k individu acak menjadi induk.
2. Persilangan      : anak = campuran acak dua induk (BLX-alpha).
3. Mutasi           : gangguan Gauss yang mengecil seiring generasi.
4. Elitisme         : individu terbaik selalu dipertahankan.
Tidak memerlukan turunan dan cocok untuk fungsi dengan banyak minimum lokal.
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


def algoritma_genetika(f, batas, populasi=100, generasi=200, p_mutasi=0.2, k_turnamen=3,
                       elit=2, rng=None):
    """
    Mencari minimum f di dalam kotak.

    Parameter:
        f (callable)     : fungsi skalar dari vektor.
        batas (list)     : [(min, maks), ...].
        populasi (int)   : jumlah individu.
        p_mutasi (float) : peluang mutasi setiap gen.
    Kembalian:
        tuple (x terbaik, riwayat f terbaik tiap generasi).
    """
    rng = rng or np.random.default_rng()
    bawah, atas = np.array(batas, dtype=float).T
    P = rng.uniform(bawah, atas, size=(populasi, len(bawah)))
    nilai = np.array([f(x) for x in P])
    riwayat = []
    for g in range(generasi):
        urut = np.argsort(nilai)
        P, nilai = P[urut], nilai[urut]
        riwayat.append(nilai[0])
        # Seleksi: P sudah terurut, jadi indeks terkecil adalah pemenang turnamen
        induk = rng.integers(0, populasi, size=(populasi - elit, 2, k_turnamen)).min(axis=2)
        A, B = P[induk[:, 0]], P[induk[:, 1]]
        w = rng.uniform(-0.25, 1.25, size=A.shape)
        anak = w * A + (1 - w) * B
        skala = 0.2 * (atas - bawah) * (1 - g / generasi)**3
        anak += (rng.random(A.shape) < p_mutasi) * rng.normal(0, 1, A.shape) * skala
        P = np.vstack([P[:elit], np.clip(anak, bawah, atas)])
        nilai = np.array([f(x) for x in P])
    i = np.argmin(nilai)
    riwayat.append(nilai[i])
    return P[i], riwayat


if __name__ == '__main__':
    print("=== ALGORITMA GENETIKA ===")
    rng = np.random.default_rng(tanya("Benih acak (seed)", 0))
    rastrigin = lambda x: 10 * len(x) + np.sum(x**2 - 10 * np.cos(2 * np.pi * x))
    x, riwayat = algoritma_genetika(rastrigin, [(-5.12, 5.12)] * 5, rng=rng)
    print("Fungsi Rastrigin 5 dimensi (minimum global 0 di titik asal):")
    for g in (0, 10, 50, 100, 200):
        print(f"  generasi {g:3d}: f terbaik = {riwayat[g]:.3e}")
    print("  x =", np.round(x, 6))
    plt.semilogy(riwayat)
    plt.xlabel("Generasi")
    plt.ylabel("f terbaik")
    plt.grid(alpha=0.3)
    plt.show()
