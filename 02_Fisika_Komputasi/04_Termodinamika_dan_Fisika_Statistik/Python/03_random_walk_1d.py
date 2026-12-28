"""
Random Walk 1D (Langkah Acak).

Setiap langkah bergerak +1 atau -1 dengan peluang p dan q = 1 - p:
    <x> = N (p - q) ,   var(x) = 4 N p q
Untuk p = 1/2, jarak khas dari titik awal tumbuh sebagai sqrt(N), sama seperti difusi
dengan D = 1/2. Untuk N besar, sebaran posisinya mendekati Gauss.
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


def random_walk(pejalan, langkah, p=0.5, rng=None):
    """Posisi (pejalan, langkah + 1) dari sejumlah pejalan acak yang mulai di 0."""
    rng = rng or np.random.default_rng()
    geser = np.where(rng.random((pejalan, langkah)) < p, 1, -1)
    return np.hstack([np.zeros((pejalan, 1), dtype=int), np.cumsum(geser, axis=1)])


if __name__ == '__main__':
    print("=== RANDOM WALK 1D ===")
    N = tanya("Jumlah langkah", 1000)
    rng = np.random.default_rng(1)
    for p in (0.5, 0.6):
        x = random_walk(10_000, N, p, rng)[:, -1]
        print(f"p = {p}: rata-rata = {x.mean():8.2f} (teori {N * (2 * p - 1):.2f}), "
              f"varians = {x.var():8.1f} (teori {4 * N * p * (1 - p):.1f})")
    X = random_walk(5000, N, 0.5, rng)
    msd = np.mean(X.astype(float)**2, axis=0)
    print(f"Pangkat pertumbuhan <x^2> ~ N^s: s = {np.polyfit(np.log(np.arange(1, N + 1)), np.log(msd[1:]), 1)[0]:.3f} (teori 1)")
    fig, ax = plt.subplots(1, 2, figsize=(10, 4))
    ax[0].plot(X[:20].T, lw=0.7)
    n = np.arange(N + 1)
    ax[0].plot(n, np.sqrt(n), "k--")
    ax[0].plot(n, -np.sqrt(n), "k--", label="±√N")
    ax[0].set(xlabel="Langkah", ylabel="x")
    ax[0].legend()
    s = np.linspace(-4, 4, 200) * np.sqrt(N)
    ax[1].hist(X[:, -1], 50, density=True, alpha=0.5)
    ax[1].plot(s, np.exp(-s**2 / (2 * N)) / np.sqrt(2 * np.pi * N))
    ax[1].set(xlabel="Posisi akhir", ylabel="Peluang")
    plt.show()
