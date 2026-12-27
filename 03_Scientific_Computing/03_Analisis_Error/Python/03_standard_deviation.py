"""
Simpangan Baku (Standard Deviation).

    populasi : sigma^2 = sum (x - mu)^2 / N
    sampel   : s^2 = sum (x - x_r)^2 / (N - 1)     (koreksi Bessel)
Pembagi N - 1 diperlukan karena rata-rata dihitung dari data yang sama. Algoritma Welford
menghitungnya sekali jalan tanpa menyimpan data dan tahan terhadap galat pembulatan.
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


def simpangan_baku(x, ddof=1):
    """Simpangan baku; ddof=1 untuk sampel, ddof=0 untuk populasi."""
    x = np.asarray(x, dtype=float)
    if len(x) <= ddof:
        raise ValueError("Data terlalu sedikit.")
    return np.sqrt(np.sum((x - x.mean())**2) / (len(x) - ddof))


def welford(aliran):
    """Rata-rata dan simpangan baku sampel dari aliran data (algoritma Welford)."""
    n = rata = m2 = 0
    for x in aliran:
        n += 1
        d = x - rata
        rata += d / n
        m2 += d * (x - rata)
    return rata, np.sqrt(m2 / (n - 1))


if __name__ == '__main__':
    print("=== SIMPANGAN BAKU ===")
    data = [float(v) for v in tanya("Data", "9.78 9.82 9.80 9.85 9.79 9.81 9.83 9.77").split()]
    print(f"Rata-rata = {np.mean(data):.4f}, s = {simpangan_baku(data):.5f} "
          f"(NumPy {np.std(data, ddof=1):.5f}, Welford {welford(data)[1]:.5f})")
    rng = np.random.default_rng(0)
    kecil = rng.normal(0, 1, (200_000, 5))
    print(f"Varians rata-rata dari 5 data: dibagi N = {kecil.var(axis=1).mean():.4f}, "
          f"dibagi N-1 = {kecil.var(axis=1, ddof=1).mean():.4f} (sebenarnya 1)")
    besar = 1e9 + np.array([4.0, 7.0, 13.0, 16.0])
    langsung = (np.sum(besar**2) - np.sum(besar)**2 / 4) / 3
    print(f"Varians data di sekitar 1e9: rumus sum x^2 = {langsung:.1f}, Welford = {welford(besar)[1]**2:.1f} (benar 30)")
    x = rng.normal(10, 2, 10_000)
    m, s = x.mean(), simpangan_baku(x)
    print("Dalam 1, 2, 3 simpangan baku: " + ", ".join(f"{100 * np.mean(np.abs(x - m) < k * s):.1f} %" for k in (1, 2, 3)) +
          " (teori 68.3, 95.4, 99.7)")
    plt.hist(x, 60, density=True, alpha=0.5)
    for k in (1, 2, 3):
        plt.axvspan(m - k * s, m + k * s, alpha=0.1, color="tab:orange")
    plt.xlabel("x")
    plt.ylabel("Rapat peluang")
    plt.show()
