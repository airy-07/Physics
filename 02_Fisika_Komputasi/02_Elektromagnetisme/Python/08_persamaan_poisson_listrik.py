"""
Persamaan Poisson Elektrostatika: V_xx + V_yy = -rho/eps0.

Diselesaikan pada kisi 2D dengan matriks jarang lima titik dan V = 0 di dinding
(kotak logam ditanahkan). Medan listrik dihitung dari E = -grad V, dan hukum Gauss
dipakai untuk memeriksa muatan total.
"""
import numpy as np
import matplotlib.pyplot as plt
from scipy.sparse import diags, identity, kron
from scipy.sparse.linalg import spsolve

EPS0 = 8.8541878128e-12


def selesaikan_poisson(rho, h):
    """
    Potensial (V) di titik dalam kotak yang ditanahkan.

    Parameter:
        rho (ndarray n x m) : rapat muatan (C/m^3) di titik dalam, sumbu 0 = x.
        h (float)           : jarak kisi (m).
    """
    n, m = rho.shape
    D = lambda k: diags([1.0, -2.0, 1.0], [-1, 0, 1], shape=(k, k))
    A = (kron(D(n), identity(m)) + kron(identity(n), D(m))) / h**2
    return spsolve(A.tocsc(), -rho.ravel() / EPS0).reshape(n, m)


def muatan_total(V, h):
    """Muatan per panjang (C/m) dari fluks medan melalui dinding kotak."""
    # E_normal keluar di dinding = V(titik terdekat)/h karena V = 0 di dinding
    return EPS0 * (V[0].sum() + V[-1].sum() + V[:, 0].sum() + V[:, -1].sum())


if __name__ == '__main__':
    print("=== PERSAMAAN POISSON LISTRIK ===")
    for n in (19, 39, 79):
        h = 1 / (n + 1)
        X, Y = np.meshgrid(np.arange(1, n + 1) * h, np.arange(1, n + 1) * h, indexing="ij")
        eksak = np.sin(np.pi * X) * np.sin(np.pi * Y)
        V = selesaikan_poisson(2 * np.pi**2 * EPS0 * eksak, h)
        print(f"  kisi {n} x {n}: galat maksimum = {np.max(np.abs(V - eksak)):.2e} V")
    rho = 1e-8 * (np.exp(-((X - 0.3)**2 + (Y - 0.5)**2) / 0.003) - np.exp(-((X - 0.7)**2 + (Y - 0.5)**2) / 0.003))
    V = selesaikan_poisson(rho, h)
    satu = np.maximum(rho, 0)
    print(f"  Hukum Gauss: muatan dari fluks = {muatan_total(selesaikan_poisson(satu, h), h):.6e} C/m, "
          f"langsung = {satu.sum() * h**2:.6e} C/m")
    Ex, Ey = np.gradient(-V, h)
    plt.contourf(X, Y, V, 40, cmap="RdBu_r")
    plt.colorbar(label="V (volt)")
    plt.streamplot(X[:, 0], Y[0], Ex.T, Ey.T, color="k", linewidth=0.5)
    plt.gca().set_aspect("equal")
    plt.xlabel("x (m)")
    plt.ylabel("y (m)")
    plt.show()
