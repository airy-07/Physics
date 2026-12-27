"""
Galat Baku Rata-rata (Standard Error).

    SE = s / sqrt(N)
Simpangan baku s menyatakan sebaran satu pengukuran dan tidak mengecil bila data ditambah.
SE menyatakan ketidakpastian rata-ratanya dan mengecil sebagai 1/sqrt(N). Selang
kepercayaan untuk data sedikit memakai distribusi t: x_r +/- t SE.
Bootstrap menaksir galat statistik apa pun, misalnya median, tanpa rumus khusus.
"""
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import t as sebaran_t


def tanya(teks, bawaan):
    """Meminta masukan pengguna; tekan Enter untuk memakai nilai bawaan."""
    try:
        jawaban = input(f"{teks} [{bawaan}]: ").strip()
    except EOFError:
        print()
        jawaban = ""
    return type(bawaan)(jawaban) if jawaban else bawaan


def galat_baku(x):
    """Galat baku rata-rata."""
    return np.std(x, ddof=1) / np.sqrt(len(x))


def selang_kepercayaan(x, tingkat=0.95):
    """Selang kepercayaan rata-rata dengan distribusi t."""
    d = sebaran_t.ppf((1 + tingkat) / 2, len(x) - 1) * galat_baku(x)
    return np.mean(x) - d, np.mean(x) + d


def bootstrap(x, statistik, ulang=5000, seed=0):
    """Galat baku statistik apa pun dengan mengambil ulang data (statistik menerima axis=1)."""
    x = np.asarray(x)
    i = np.random.default_rng(seed).integers(0, len(x), (ulang, len(x)))
    return statistik(x[i], axis=1).std(ddof=1)


if __name__ == '__main__':
    print("=== GALAT BAKU ===")
    data = np.array([float(v) for v in tanya("Data", "9.78 9.82 9.80 9.85 9.79 9.81 9.83 9.77").split()])
    a, b = selang_kepercayaan(data)
    print(f"Hasil = {data.mean():.4f} +/- {galat_baku(data):.4f}, selang 95 % = [{a:.4f}, {b:.4f}]")
    print(f"Bootstrap: galat rata-rata = {bootstrap(data, np.mean):.4f}, galat median = {bootstrap(data, np.median):.4f}")
    rng = np.random.default_rng(1)
    Ns = np.array([4, 16, 64, 256, 1024])
    nyata = [rng.normal(0, 1, (4000, n)).mean(axis=1).std() for n in Ns]
    for n, s in zip(Ns, nyata):
        print(f"  N = {n:4d}: sebaran rata-rata = {s:.4f} (teori 1/sqrt(N) = {1 / np.sqrt(n):.4f})")
    sampel = rng.normal(0, 1, (20_000, 5))
    se = sampel.std(axis=1, ddof=1) / np.sqrt(5)
    for nama, k in (("1,96 SE", 1.96), ("t SE", sebaran_t.ppf(0.975, 4))):
        print(f"  Selang {nama:7s} untuk N = 5 memuat nilai benar {100 * np.mean(np.abs(sampel.mean(axis=1)) < k * se):.1f} % dari waktu")
    plt.loglog(Ns, nyata, "o", label="Simulasi")
    plt.loglog(Ns, 1 / np.sqrt(Ns), label="1/√N")
    plt.xlabel("N")
    plt.ylabel("Galat baku rata-rata")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()
