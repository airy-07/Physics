"""
Random Walk 2D dan Self-Avoiding Walk.

Pada kisi persegi, setiap langkah memilih satu dari empat arah: <r^2> = N.
Self-avoiding walk (SAW) tidak boleh melewati titik yang sama. SAW memodelkan rantai
polimer dan mengembang lebih cepat: <r^2> ~ N^(2 nu) dengan nu = 3/4 di dua dimensi.
"""
import numpy as np
import matplotlib.pyplot as plt

ARAH = np.array([[1, 0], [-1, 0], [0, 1], [0, -1]])


def random_walk_2d(pejalan, langkah, rng):
    """Posisi (pejalan, langkah + 1, 2) langkah acak pada kisi persegi."""
    geser = ARAH[rng.integers(0, 4, size=(pejalan, langkah))]
    return np.concatenate([np.zeros((pejalan, 1, 2), dtype=int), np.cumsum(geser, axis=1)], axis=1)


def r2_saw_eksak(N):
    """<r^2> eksak SAW N langkah dengan menghitung semua lintasan (cocok untuk N <= 10)."""
    jumlah, total = 0, 0

    def telusuri(x, y, n, dilewati):
        nonlocal jumlah, total
        if n == 0:
            jumlah += 1
            total += x * x + y * y
            return
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            p = (x + dx, y + dy)
            if p not in dilewati:
                dilewati.add(p)
                telusuri(*p, n - 1, dilewati)
                dilewati.remove(p)

    telusuri(1, 0, N - 1, {(0, 0), (1, 0)})      # langkah pertama ke kanan (simetri)
    return total / jumlah, 4 * jumlah


if __name__ == '__main__':
    print("=== RANDOM WALK 2D ===")
    X = random_walk_2d(5000, 1000, np.random.default_rng(3))
    r2 = np.mean(np.sum(X.astype(float)**2, axis=2), axis=0)
    for n in (10, 100, 1000):
        print(f"  N = {n:4d}: <r^2> = {r2[n]:8.2f} (teori {n})")
    print("Self-avoiding walk (dihitung lengkap):")
    data = []
    for n in range(2, 11):
        nilai, banyak = r2_saw_eksak(n)
        data.append((n, nilai))
        if n % 2 == 0:
            print(f"  N = {n:2d}: {banyak:6d} lintasan, <r^2> = {nilai:.3f}")
    n, nilai = np.array(data[3:]).T
    print(f"  Taksiran nu = {np.polyfit(np.log(n), np.log(nilai), 1)[0] / 2:.3f} (teori 0,75)")
    for i in range(4):
        plt.plot(X[i, :, 0], X[i, :, 1], lw=0.8)
    plt.plot(0, 0, "ko")
    plt.gca().set_aspect("equal")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.show()
