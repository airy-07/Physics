"""
Metode Newton untuk Optimisasi.

Fungsi didekati dengan deret Taylor orde dua; minimum hampiran itu memberi arah
    H(x_k) p = -grad f(x_k) ,   x_(k+1) = x_k + a p
dengan H matriks Hessian. Konvergensi kuadratik di dekat minimum. Bila H tidak
positif definit, ditambahkan tau I agar arah p tetap menurun (Newton termodifikasi).
"""
import numpy as np


def newton_optimisasi(f, grad, hess, x0, tol=1e-10, maks_iter=200, verbose=False):
    """
    Meminimumkan f dengan metode Newton dan pencarian garis Armijo.

    Parameter:
        grad, hess (callable) : gradien dan Hessian f.
    Kembalian:
        tuple (x minimum, jumlah iterasi).
    """
    x = np.array(x0, dtype=float)
    for k in range(maks_iter):
        g = np.asarray(grad(x), dtype=float)
        if verbose:
            print(f"  {k:2d}  x = {np.array2string(x, precision=8)}  f = {f(x):.3e}  ||g|| = {np.linalg.norm(g):.2e}")
        if np.linalg.norm(g) < tol:
            return x, k
        H = np.asarray(hess(x), dtype=float)
        terkecil = np.linalg.eigvalsh(H)[0]
        if terkecil < 1e-8:                       # paksa positif definit
            H = H + (1e-3 - terkecil) * np.eye(len(x))
        p = np.linalg.solve(H, -g)
        a, fx = 1.0, f(x)
        while f(x + a * p) > fx + 1e-4 * a * (g @ p) and a > 1e-12:
            a /= 2
        x = x + a * p
    raise RuntimeError("Metode Newton belum konvergen.")


if __name__ == '__main__':
    print("=== METODE NEWTON UNTUK OPTIMISASI ===")
    f = lambda x: (1 - x[0])**2 + 100 * (x[1] - x[0]**2)**2
    grad = lambda x: [-2 * (1 - x[0]) - 400 * x[0] * (x[1] - x[0]**2), 200 * (x[1] - x[0]**2)]
    hess = lambda x: [[2 - 400 * x[1] + 1200 * x[0]**2, -400 * x[0]], [-400 * x[0], 200]]
    print("Fungsi Rosenbrock dari (-1.2, 1):")
    x, n = newton_optimisasi(f, grad, hess, [-1.2, 1.0], verbose=True)
    print(f"Minimum {x} dalam {n} iterasi")
    # Jarak setimbang potensial Lennard-Jones V = 4 (r^-12 - r^-6)
    V = lambda r: 4 * (r[0]**-12 - r[0]**-6)
    r, n = newton_optimisasi(V, lambda r: [4 * (-12 * r[0]**-13 + 6 * r[0]**-7)],
                             lambda r: [[4 * (156 * r[0]**-14 - 42 * r[0]**-8)]], [1.3])
    print(f"\nJarak setimbang Lennard-Jones = {r[0]:.10f} sigma (eksak 2^(1/6) = {2**(1 / 6):.10f})")
