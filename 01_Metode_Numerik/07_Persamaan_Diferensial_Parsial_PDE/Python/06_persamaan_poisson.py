"""
Persamaan Poisson 2D: u_xx + u_yy = f(x, y) dengan u = 0 di tepi.

Dua cara:
1. Matriks jarang (sparse) lima titik, diselesaikan langsung dengan SciPy.
2. Metode spektral sinus (DST): fungsi eigen Laplacian diskret adalah
   sin(k pi x) sin(l pi y) dengan nilai eigen
   lambda_kl = [2 cos(k pi h) + 2 cos(l pi h) - 4] / h^2 ,
   sehingga solusinya cukup dibagi nilai eigen di ruang Fourier, O(n^2 log n).
"""
import numpy as np
import matplotlib.pyplot as plt
from scipy.fft import dstn, idstn
from scipy.sparse import diags, identity, kron
from scipy.sparse.linalg import spsolve


def poisson_sparse(f, h):
    """
    Menyelesaikan Poisson dengan matriks jarang.

    Parameter:
        f (ndarray n x n) : ruas kanan di titik DALAM.
        h (float)         : jarak kisi.
    Kembalian:
        ndarray n x n: solusi di titik dalam.
    """
    n = f.shape[0]
    T = diags([1.0, -2.0, 1.0], [-1, 0, 1], shape=(n, n))
    A = (kron(T, identity(n)) + kron(identity(n), T)) / h**2
    return spsolve(A.tocsc(), f.ravel()).reshape(n, n)


def poisson_dst(f, h):
    """Solusi yang sama dengan transformasi sinus diskret."""
    n = f.shape[0]
    lam = (2 * np.cos(np.arange(1, n + 1) * np.pi / (n + 1)) - 2) / h**2
    return idstn(dstn(f, type=1) / (lam[:, None] + lam[None, :]), type=1)


if __name__ == '__main__':
    print("=== PERSAMAAN POISSON 2D ===")
    print("Uji solusi buatan u = sin(pi x) sin(2 pi y):")
    for n in (15, 31, 63):
        h = 1 / (n + 1)
        x = np.arange(1, n + 1) * h
        X, Y = np.meshgrid(x, x, indexing="ij")
        u = np.sin(np.pi * X) * np.sin(2 * np.pi * Y)
        f = -5 * np.pi**2 * u
        a, b = poisson_sparse(f, h), poisson_dst(f, h)
        print(f"  n = {n:2d}: galat = {np.max(np.abs(a - u)):.3e}, selisih kedua metode = {np.max(np.abs(a - b)):.1e}")
    f = np.zeros((n, n))
    f[n // 3, n // 2], f[2 * n // 3, n // 2] = -1 / h**2, 1 / h**2   # muatan + dan -
    plt.contourf(X, Y, poisson_dst(f, h), 40, cmap="RdBu")
    plt.colorbar(label="Potensial")
    plt.title("Potensial dua muatan berlawanan dalam kotak ditanahkan")
    plt.gca().set_aspect("equal")
    plt.show()
