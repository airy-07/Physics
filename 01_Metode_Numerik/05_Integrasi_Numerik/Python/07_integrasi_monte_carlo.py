"""
Integrasi Monte Carlo.

Integral dihitung sebagai rata-rata nilai fungsi di titik acak seragam:
    I ~ V * <f> ,   galat baku = V * sigma_f / sqrt(N)
V adalah volume daerah integrasi. Galat turun lambat (1/sqrt(N)), tetapi lajunya
tidak bergantung pada dimensi, sehingga unggul untuk integral berdimensi tinggi.
"""
import numpy as np
from math import gamma


def tanya(teks, bawaan):
    """Meminta masukan pengguna; tekan Enter untuk memakai nilai bawaan."""
    try:
        jawaban = input(f"{teks} [{bawaan}]: ").strip()
    except EOFError:
        print()
        jawaban = ""
    return type(bawaan)(jawaban) if jawaban else bawaan


def monte_carlo(f, batas, N=100_000, rng=None):
    """
    Integral f pada kotak berdimensi d.

    Parameter:
        f (callable) : menerima array (N, d), mengembalikan array (N,).
        batas (list) : [(a1, b1), (a2, b2), ...].
        N (int)      : jumlah sampel.
    Kembalian:
        tuple (perkiraan, galat_baku).
    """
    rng = rng or np.random.default_rng()
    bawah, atas = np.array(batas, dtype=float).T
    nilai = f(rng.uniform(bawah, atas, size=(N, len(bawah))))
    V = np.prod(atas - bawah)
    return V * nilai.mean(), V * nilai.std(ddof=1) / np.sqrt(N)


if __name__ == '__main__':
    print("=== INTEGRASI MONTE CARLO ===")
    rng = np.random.default_rng(tanya("Benih acak (seed)", 42))
    print("\nIntegral sin(x) dari 0 sampai pi (eksak 2):")
    for N in (100, 10_000, 1_000_000):
        I, s = monte_carlo(lambda x: np.sin(x[:, 0]), [(0, np.pi)], N, rng)
        print(f"  N = {N:8d}: {I:.5f} +/- {s:.5f}, galat nyata = {abs(I - 2):.5f}")
    print("\nVolume bola satuan berdimensi d (N = 400.000):")
    for d in (2, 3, 6):
        I, s = monte_carlo(lambda x: (np.sum(x**2, axis=1) <= 1).astype(float), [(-1, 1)] * d, 400_000, rng)
        print(f"  d = {d}: {I:.4f} +/- {s:.4f}, eksak {np.pi**(d / 2) / gamma(d / 2 + 1):.4f}")
