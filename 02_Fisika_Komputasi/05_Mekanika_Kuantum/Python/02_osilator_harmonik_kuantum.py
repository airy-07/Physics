"""
Osilator Harmonik Kuantum (satuan hbar = m = w = 1).

    E_n = n + 1/2
    psi_n(x) = H_n(x) exp(-x^2/2) / sqrt(2^n n! sqrt(pi))
Fungsi ternormalisasi dihitung dengan rekursi yang stabil untuk n besar:
    psi_(n+1) = sqrt(2/(n+1)) x psi_n - sqrt(n/(n+1)) psi_(n-1)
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


def psi(n, x):
    """Fungsi gelombang ternormalisasi keadaan ke-n."""
    x = np.asarray(x, dtype=float)
    lama, kini = np.zeros_like(x), np.pi**-0.25 * np.exp(-x**2 / 2)
    for k in range(n):
        lama, kini = kini, np.sqrt(2 / (k + 1)) * x * kini - np.sqrt(k / (k + 1)) * lama
    return kini


def peluang_terlarang(n, x):
    """Peluang menemukan partikel di luar batas klasik |x| > sqrt(2n + 1)."""
    p = psi(n, x)**2
    return np.sum(p[np.abs(x) > np.sqrt(2 * n + 1)]) * (x[1] - x[0])


if __name__ == '__main__':
    print("=== OSILATOR HARMONIK KUANTUM ===")
    n_plot = tanya("Tingkat tertinggi yang digambar", 4)
    x = np.linspace(-15, 15, 30_001)
    dx = x[1] - x[0]
    P = np.array([psi(n, x) for n in range(6)])
    print(f"Ortonormalitas: galat maksimum = {np.max(np.abs(P @ P.T * dx - np.eye(6))):.1e}")
    for n in (0, 1, 2, 30):
        p = psi(n, x)
        d = np.gradient(p, dx)
        E = np.sum(d**2 + x**2 * p**2) * dx / 2
        print(f"  n = {n:2d}: <H> = {E:.6f} (eksak {n + 0.5}), dx dp = {np.sqrt(np.sum(x**2 * p**2) * dx * np.sum(d**2) * dx):.4f}, "
              f"peluang di daerah terlarang = {peluang_terlarang(n, x):.4f}")
    s = np.linspace(-5, 5, 500)
    plt.plot(s, s**2 / 2, "k")
    for n in range(n_plot + 1):
        plt.plot(s, n + 0.5 + 0.7 * psi(n, s), label=f"n = {n}")
    plt.ylim(0, n_plot + 2)
    plt.xlabel("x")
    plt.ylabel("Energi")
    plt.legend()
    plt.show()
