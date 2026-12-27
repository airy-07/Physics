"""
Conjugate Gradient Nonlinier (Polak-Ribiere+).

    p_0 = -g_0 ,   p_(k+1) = -g_(k+1) + beta p_k
    beta = max(0, g_(k+1)^T (g_(k+1) - g_k) / (g_k^T g_k))
Arah baru "mengingat" arah lama sehingga zig-zag pada gradient descent berkurang,
tanpa perlu menyimpan matriks Hessian. Panjang langkah dicari agar memenuhi syarat
Wolfe kuat (penurunan cukup dan kemiringan mengecil).
"""
import numpy as np


def cari_garis_wolfe(phi, dphi, c1=1e-4, c2=0.1, a=1.0, maks=60):
    """Mencari langkah a yang memenuhi syarat Wolfe kuat dengan bagi dua dan perluasan."""
    phi0, d0 = phi(0.0), dphi(0.0)
    bawah, atas = 0.0, np.inf
    eps = 1e-14 * (1 + abs(phi0))       # kelonggaran untuk galat pembulatan
    for _ in range(maks):
        if phi(a) > phi0 + c1 * a * d0 + eps or (bawah > 0 and phi(a) > phi(bawah) + eps):
            atas = a
        else:
            d = dphi(a)
            if abs(d) <= -c2 * d0:
                return a
            if d > 0:
                atas = a
            else:
                bawah = a
        a = 2 * a if np.isinf(atas) else (bawah + atas) / 2
    return a


def cg_nonlinier(f, grad, x0, tol=1e-8, maks_iter=10_000):
    """
    Meminimumkan f dengan CG Polak-Ribiere+.

    Kembalian:
        tuple (x minimum, jumlah iterasi).
    """
    x = np.array(x0, dtype=float)
    g = np.asarray(grad(x), dtype=float)
    p = -g
    for k in range(maks_iter):
        if np.linalg.norm(g) < tol:
            return x, k
        if g @ p >= 0:                  # bukan arah turun: mulai ulang
            p = -g
        a = cari_garis_wolfe(lambda s: f(x + s * p), lambda s: np.asarray(grad(x + s * p)) @ p)
        x = x + a * p
        g_baru = np.asarray(grad(x), dtype=float)
        beta = max(0.0, g_baru @ (g_baru - g) / (g @ g))
        p, g = -g_baru + beta * p, g_baru
    raise RuntimeError("CG nonlinier belum konvergen.")


if __name__ == '__main__':
    print("=== CONJUGATE GRADIENT NONLINIER ===")
    f = lambda x: (1 - x[0])**2 + 100 * (x[1] - x[0]**2)**2
    grad = lambda x: np.array([-2 * (1 - x[0]) - 400 * x[0] * (x[1] - x[0]**2), 200 * (x[1] - x[0]**2)])
    x, n = cg_nonlinier(f, grad, [-1.2, 1.0])
    print(f"Rosenbrock: minimum {x} dalam {n} iterasi (gradient descent butuh ribuan)")
    d = np.arange(1.0, 51.0)            # kuadratik 50 dimensi, kappa = 50
    x, n = cg_nonlinier(lambda x: 0.5 * np.sum(d * x**2) - x.sum(), lambda x: d * x - 1, np.zeros(50))
    print(f"Kuadratik 50 dimensi: {n} iterasi, galat = {np.max(np.abs(x - 1 / d)):.1e}")
