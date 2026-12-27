"""
Menaksir Pi dengan Monte Carlo.

Titik acak disebar seragam di persegi satuan. Peluang jatuh di seperempat lingkaran
satuan adalah pi/4, sehingga pi ~ 4 * (jumlah di dalam)/N. Galat bakunya
    4 sqrt(f (1 - f)/N) ~ 1,64 / sqrt(N) .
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


def taksir_pi(N, rng):
    """Taksiran pi dan galat bakunya dari N titik acak."""
    f = np.mean(rng.random(N)**2 + rng.random(N)**2 <= 1)
    return 4 * f, 4 * np.sqrt(f * (1 - f) / N)


if __name__ == '__main__':
    print("=== MONTE CARLO PI ===")
    rng = np.random.default_rng(tanya("Benih acak (seed)", 42))
    for N in (100, 1000, 10_000, 100_000, 1_000_000):
        p, s = taksir_pi(N, rng)
        print(f"  N = {N:8d}: pi = {p:.5f} +/- {s:.5f}, selisih = {abs(p - np.pi) / s:.2f} galat baku")
    ulang = np.array([taksir_pi(1000, rng) for _ in range(1000)])
    print(f"1000 ulangan N = 1000: simpangan nyata = {ulang[:, 0].std():.4f}, taksiran = {ulang[:, 1].mean():.4f}")
    x, y = rng.random((2, 3000))
    d = x**2 + y**2 <= 1
    plt.plot(x[d], y[d], ".", ms=2)
    plt.plot(x[~d], y[~d], ".", ms=2)
    plt.gca().set_aspect("equal")
    plt.title(f"π ≈ {4 * d.mean():.3f}")
    plt.show()
