"""
FEM 1D: persamaan Poisson dengan elemen linier dan kuadratik.

    -(k u')' = f pada [0, L] ,  u(0) = u0 ,  k u'(L) = q
Bentuk lemah: int k u' v' dx = int f v dx + q v(L). Elemen linier (P1) memberi galat L2
O(h^2), elemen kuadratik (P2) O(h^3). Di titik simpul, solusi 1D untuk k tetap bahkan
tepat (superkonvergen).
"""
import numpy as np
import matplotlib.pyplot as plt

GAUSS_X = np.array([-np.sqrt(0.6), 0.0, np.sqrt(0.6)])
GAUSS_W = np.array([5, 8, 5]) / 9


def fungsi_bentuk(derajat, s):
    """Nilai dan turunan fungsi bentuk pada koordinat acuan s di [-1, 1]."""
    if derajat == 1:
        return np.array([(1 - s) / 2, (1 + s) / 2]), np.array([-0.5, 0.5])
    return np.array([s * (s - 1) / 2, 1 - s**2, s * (s + 1) / 2]), np.array([s - 0.5, -2 * s, s + 0.5])


def fem_poisson(f, k, L, n, u0=0.0, q=0.0, derajat=1):
    """
    Menyelesaikan masalah nilai batas dengan n elemen seragam.

    Parameter:
        f, k (callable) : sumber f(x) dan koefisien k(x).
        u0, q           : nilai u di x = 0 dan fluks k u' di x = L.
        derajat (int)   : 1 atau 2.
    Kembalian:
        tuple (x simpul, u simpul).
    """
    if derajat not in (1, 2):
        raise ValueError("Derajat harus 1 atau 2.")
    N = derajat * n + 1
    x, h = np.linspace(0, L, N), L / n
    K, F = np.zeros((N, N)), np.zeros(N)
    for e in range(n):
        idx = np.arange(derajat * e, derajat * e + derajat + 1)
        for s, w in zip(GAUSS_X, GAUSS_W):
            B, dB = fungsi_bentuk(derajat, s)
            xs = h * (e + (1 + s) / 2)
            K[np.ix_(idx, idx)] += w * h / 2 * k(xs) * np.outer(dB, dB) * (2 / h)**2
            F[idx] += w * h / 2 * f(xs) * B
    F[-1] += q
    F -= K[:, 0] * u0
    u = np.empty(N)
    u[0] = u0
    u[1:] = np.linalg.solve(K[1:, 1:], F[1:])
    return x, u


def galat_l2(x, u, eksak, derajat):
    """Norma L2 galat, diintegralkan dengan kuadratur Gauss pada tiap elemen."""
    total = 0.0
    for e in range((len(x) - 1) // derajat):
        idx = np.arange(derajat * e, derajat * e + derajat + 1)
        a, b = x[idx[0]], x[idx[-1]]
        for s, w in zip(GAUSS_X, GAUSS_W):
            total += w * (b - a) / 2 * (fungsi_bentuk(derajat, s)[0] @ u[idx] - eksak((a + b) / 2 + s * (b - a) / 2))**2
    return np.sqrt(total)


if __name__ == '__main__':
    print("=== FEM: POISSON 1D ===")
    eksak = lambda x: np.sin(1.5 * np.pi * x)
    f = lambda x: (1.5 * np.pi)**2 * np.sin(1.5 * np.pi * x)        # u'(1) = 0
    fig, ax = plt.subplots(1, 2, figsize=(10, 4), layout="constrained")
    ns = [4, 8, 16, 32]
    for d in (1, 2):
        g = [galat_l2(*fem_poisson(f, lambda x: 1.0, 1.0, n, derajat=d), eksak, d) for n in ns]
        print(f"  Elemen P{d}: galat L2 = " + ", ".join(f"{v:.2e}" for v in g) + f", orde = {np.log2(g[-2] / g[-1]):.2f}")
        ax[1].loglog(ns, g, "o-", label=f"P{d}")
    x, u = fem_poisson(f, lambda x: 1.0, 1.0, 4)
    print(f"  Galat P1 (4 elemen) di titik simpul = {np.max(np.abs(u - eksak(x))):.1e}")
    k = lambda x: 1.0 if x < 0.5 else 10.0          # dua bahan, fluks tetap: u' = q/k
    x2, u2 = fem_poisson(lambda x: 0.0, k, 1.0, 10, q=1.0)
    print(f"  Dua bahan (k = 1 dan 10): u(1) = {u2[-1]:.6f} (eksak 0.55)")
    s = np.linspace(0, 1, 200)
    ax[0].plot(s, eksak(s), label="Eksak")
    ax[0].plot(x, u, "o-", label="P1, 4 elemen")
    ax[0].set(xlabel="x", ylabel="u")
    ax[0].legend()
    ax[1].set(xlabel="Jumlah elemen", ylabel="Galat L2")
    ax[1].legend()
    plt.show()
