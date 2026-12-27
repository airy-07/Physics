"""
Simulated Annealing (Pendinginan Tersimulasi) untuk optimisasi global.

Meniru pendinginan logam. Langkah acak yang menaikkan f tetap diterima dengan peluang
    P = exp(-df / T) ,
sehingga pencarian dapat keluar dari minimum lokal. Suhu T diturunkan perlahan,
T <- alpha T, sampai pencarian "membeku" di dasar lembah terdalam yang ditemukan.
Langkah acak memakai sebaran Cauchy: kebanyakan pendek, tetapi sesekali sangat jauh
sehingga lembah lain masih dapat dicapai saat suhu sudah rendah.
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


def simulated_annealing(f, batas, T0=10.0, T_akhir=1e-6, alpha=0.96, langkah_per_suhu=200, rng=None):
    """
    Mencari minimum global f di dalam kotak.

    Parameter:
        f (callable)     : fungsi skalar dari vektor.
        batas (list)     : [(min, maks), ...] untuk setiap variabel.
        T0, T_akhir      : suhu awal dan akhir.
        alpha (float)    : faktor pendinginan (0 < alpha < 1).
    Kembalian:
        tuple (x terbaik, f terbaik).
    """
    rng = rng or np.random.default_rng()
    bawah, atas = np.array(batas, dtype=float).T
    x = rng.uniform(bawah, atas)
    fx = f(x)
    terbaik, f_terbaik = x, fx
    langkah, T = (atas - bawah) / 4, T0
    while T > T_akhir:
        diterima = 0
        for _ in range(langkah_per_suhu):
            y = np.clip(x + langkah * rng.standard_cauchy(len(x)), bawah, atas)
            fy = f(y)
            if fy <= fx or rng.random() < np.exp(-(fy - fx) / T):
                x, fx = y, fy
                diterima += 1
                if fx < f_terbaik:
                    terbaik, f_terbaik = x, fx
        # Jaga laju penerimaan sekitar 40% dengan menyesuaikan ukuran langkah
        rasio = diterima / langkah_per_suhu
        langkah = np.minimum(langkah * (1.2 if rasio > 0.4 else 0.8), atas - bawah)
        T *= alpha
    return terbaik, f_terbaik


def rastrigin(x):
    """Fungsi uji dengan banyak minimum lokal; minimum global 0 di titik asal."""
    x = np.asarray(x)
    return 10 * len(x) + np.sum(x**2 - 10 * np.cos(2 * np.pi * x))


if __name__ == '__main__':
    print("=== SIMULATED ANNEALING ===")
    seed = tanya("Benih acak (seed)", 0)
    print("Fungsi Rastrigin 2D (minimum global 0 di [0, 0]):")
    for s in range(seed, seed + 5):
        x, fx = simulated_annealing(rastrigin, [(-5.12, 5.12)] * 2, rng=np.random.default_rng(s))
        print(f"  seed {s}: x = [{x[0]: .5f}, {x[1]: .5f}], f = {fx:.2e}")
