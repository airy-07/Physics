"""
FDM: persamaan Laplace dan Poisson 2D dengan matriks renggang.

    -(u_xx + u_yy) = f ,   u diketahui di tepi
Matriks 5 titik dibentuk dari hasil kali Kronecker: A = I (x) K + K (x) I, dengan
K = tridiag(-1, 2, -1)/h^2. Sistemnya diselesaikan langsung (LU renggang) atau dengan
conjugate gradient. Galat diskretisasi O(h^2).
"""
import numpy as np
import matplotlib.pyplot as plt
import scipy.sparse as sp
import scipy.sparse.linalg as spla


def matriks_laplacian(M, h):
    """Matriks -Laplacian untuk M x M titik dalam (format CSR)."""
    K = sp.diags([-np.ones(M - 1), 2 * np.ones(M), -np.ones(M - 1)], [-1, 0, 1]) / h**2
    I = sp.identity(M)
    return (sp.kron(I, K) + sp.kron(K, I)).tocsr()


def selesaikan(f, g, N, metode="langsung"):
    """
    Menyelesaikan persamaan Poisson pada persegi satuan.

    Parameter:
        f, g (callable) : sumber f(x, y) dan nilai tepi g(x, y).
        N (int)         : banyaknya selang tiap sisi.
        metode (str)    : 'langsung' atau 'cg'.
    Kembalian:
        tuple (X, Y, u) berukuran (N + 1, N + 1), indeks [iy, ix].
    """
    h = 1 / N
    X, Y = np.meshgrid(np.linspace(0, 1, N + 1), np.linspace(0, 1, N + 1))
    u = np.where((X == 0) | (X == 1) | (Y == 0) | (Y == 1), g(X, Y), 0.0)
    b = np.broadcast_to(f(X, Y), X.shape)[1:-1, 1:-1].astype(float)
    b = b + (u[:-2, 1:-1] + u[2:, 1:-1] + u[1:-1, :-2] + u[1:-1, 2:]) / h**2     # sumbangan tepi
    A = matriks_laplacian(N - 1, h)
    if metode == "langsung":
        v = spla.spsolve(A.tocsc(), b.ravel())
    else:
        v, gagal = spla.cg(A, b.ravel(), rtol=1e-10)
        if gagal:
            raise RuntimeError("Conjugate gradient tidak konvergen.")
    u[1:-1, 1:-1] = v.reshape(N - 1, N - 1)
    return X, Y, u


if __name__ == '__main__':
    print("=== FDM: LAPLACE DAN POISSON 2D ===")
    eksak = lambda x, y: np.exp(x) * np.sin(np.pi * y)
    sumber = lambda x, y: (np.pi**2 - 1) * eksak(x, y)
    lama = None
    for N in (16, 32, 64, 128):
        X, Y, u = selesaikan(sumber, eksak, N)
        g = np.max(np.abs(u - eksak(X, Y)))
        print(f"  N = {N:3d}: galat maksimum = {g:.2e}" + (f", orde = {np.log2(lama / g):.2f}" if lama else ""))
        lama = g
    a, b = (selesaikan(sumber, eksak, 64, m)[2] for m in ("langsung", "cg"))
    print(f"  Beda solusi langsung dan CG = {np.max(np.abs(a - b)):.1e}")
    A = matriks_laplacian(127, 1 / 128)
    print(f"  Matriks {A.shape[0]} x {A.shape[0]} hanya berisi {A.nnz} angka bukan nol ({100 * A.nnz / A.shape[0]**2:.3f} %)")
    X, Y, V = selesaikan(lambda x, y: 0 * x, lambda x, y: np.where(y == 1, 1.0, 0.0), 80)
    print(f"  Laplace, satu sisi bernilai 1: nilai pusat = {V[40, 40]:.5f} (eksak 0.25)")
    plt.contourf(X, Y, V, 20, cmap="viridis")
    plt.colorbar(label="V")
    Ey, Ex = np.gradient(-V, 1 / 80)
    plt.streamplot(X[0], Y[:, 0], Ex, Ey, color="w", linewidth=0.6)
    plt.gca().set_aspect("equal")
    plt.show()
