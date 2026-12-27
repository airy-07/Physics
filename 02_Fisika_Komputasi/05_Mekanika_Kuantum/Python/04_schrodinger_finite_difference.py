"""
Persamaan Schrodinger 1D tak bergantung waktu dengan beda hingga (hbar = m = 1).

    -1/2 psi'' + V(x) psi = E psi
Diskretisasi menghasilkan matriks tridiagonal simetris:
    H_ii = 1/dx^2 + V_i ,   H_i,i+1 = -1/(2 dx^2)
Nilai eigennya adalah energi dan vektor eigennya adalah fungsi gelombang.
"""
import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import eigh_tridiagonal


def selesaikan(V, x, banyak=5):
    """
    Beberapa tingkat energi terendah.

    Parameter:
        V (callable) : potensial V(x).
        x (ndarray)  : kisi seragam; psi dianggap nol di luar kisi.
    Kembalian:
        tuple (E, psi) dengan psi[:, n] ternormalisasi.
    """
    dx = x[1] - x[0]
    E, psi = eigh_tridiagonal(1 / dx**2 + V(x), np.full(len(x) - 1, -0.5 / dx**2),
                              select="i", select_range=(0, banyak - 1))
    return E, psi / np.sqrt(dx)


if __name__ == '__main__':
    print("=== SCHRODINGER DENGAN BEDA HINGGA ===")
    x = np.linspace(-10, 10, 4001)
    E, _ = selesaikan(lambda x: x**2 / 2, x)
    print("Osilator harmonik :", np.round(E, 5), "(eksak 0.5, 1.5, ...)")
    D, a = 10.0, 1.0        # potensial Morse: E_n = a sqrt(2D)(n+1/2) - a^2 (n+1/2)^2/2
    xm = np.linspace(-2, 15, 6001)
    E, _ = selesaikan(lambda x: D * (1 - np.exp(-a * x))**2, xm, 4)
    n = np.arange(4) + 0.5
    print("Potensial Morse   :", np.round(E, 5), "\n            eksak :", np.round(a * np.sqrt(2 * D) * n - a**2 * n**2 / 2, 5))
    V = lambda x: 0.05 * (x**2 - 9)**2
    E, psi = selesaikan(V, x, 4)
    print("Sumur ganda       :", np.round(E, 6), f"-> pemisahan akibat terobosan = {E[1] - E[0]:.2e}")
    plt.plot(x, V(x), "k")
    for i in range(4):
        plt.plot(x, E[i] + 0.4 * psi[:, i], label=f"E{i} = {E[i]:.3f}")
    plt.ylim(0, 6)
    plt.xlim(-5.5, 5.5)
    plt.xlabel("x")
    plt.legend()
    plt.show()
