"""
Successive Over-Relaxation (SOR) untuk SPL Ax = b.

SOR mempercepat Gauss-Seidel dengan faktor relaksasi omega:
    x_i <- (1 - omega) x_i + omega * x_i(Gauss-Seidel)
omega = 1 kembali menjadi Gauss-Seidel. Metode hanya mungkin konvergen untuk
0 < omega < 2, dan pasti konvergen pada rentang itu bila A simetris positif
definit. Untuk matriks tridiagonal/Poisson, nilai optimumnya
    omega_opt = 2 / (1 + sqrt(1 - rho_J^2)),  rho_J = jari-jari spektral Jacobi.
"""
import numpy as np


def tanya(teks, bawaan):
    """Meminta masukan pengguna; tekan Enter untuk memakai nilai bawaan."""
    try:
        jawaban = input(f"{teks} [{bawaan}]: ").strip()
    except EOFError:
        print()
        jawaban = ""
    return type(bawaan)(jawaban) if jawaban else bawaan


def baca_spl(A_contoh, b_contoh):
    """Membaca matriks A dan vektor b dari pengguna, atau memakai contoh bawaan."""
    n = tanya("Jumlah baris matriks (0 = pakai contoh bawaan)", 0)
    if n <= 0:
        return np.array(A_contoh, dtype=float), np.array(b_contoh, dtype=float)
    print("Masukkan matriks A baris demi baris (pisahkan angka dengan spasi):")
    A = np.array([[float(v) for v in input(f"  Baris {i + 1}: ").split()] for i in range(n)])
    b = np.array([float(v) for v in input("  Vektor b: ").split()])
    return A, b


def periksa_spl(A, b):
    """Memastikan A persegi dan panjang b sesuai; mengembalikan salinan bertipe float."""
    A, b = np.array(A, dtype=float), np.array(b, dtype=float)
    if A.ndim != 2 or A.shape[0] != A.shape[1]:
        raise ValueError("Matriks A harus persegi (N x N).")
    if b.shape != (A.shape[0],):
        raise ValueError("Vektor b harus berupa vektor 1D dengan panjang N.")
    return A, b


def omega_optimum(A):
    """Omega optimum (berlaku untuk matriks 'consistently ordered', mis. tridiagonal)."""
    A = np.asarray(A, dtype=float)
    rho = np.max(np.abs(np.linalg.eigvals(np.eye(len(A)) - A / np.diag(A)[:, None])))
    if rho >= 1:
        raise ValueError("Iterasi Jacobi divergen; rumus omega optimum tidak berlaku.")
    return float(2 / (1 + np.sqrt(1 - rho**2)))


def sor(A, b, omega=1.25, x0=None, tol=1e-10, maks_iter=10000, verbose=False):
    """
    Menyelesaikan Ax = b dengan SOR.

    Parameter:
        omega (float): faktor relaksasi, 0 < omega < 2.
        lainnya sama seperti iterasi Gauss-Seidel.
    Kembalian:
        tuple (x, jumlah_iterasi).
    """
    A, b = periksa_spl(A, b)
    if not 0 < omega < 2:
        raise ValueError("Omega harus di antara 0 dan 2.")
    if np.any(np.diag(A) == 0):
        raise ValueError("Elemen diagonal tidak boleh nol.")
    x = np.zeros(len(b)) if x0 is None else np.array(x0, dtype=float)
    for k in range(1, maks_iter + 1):
        galat = 0.0
        for i in range(len(b)):
            koreksi = omega * (b[i] - A[i] @ x) / A[i, i]  # residu baris ke-i
            x[i] += koreksi
            galat = max(galat, abs(koreksi))
        if verbose:
            print(f"{k:4d}  galat = {galat:.3e}")
        if galat < tol:
            return x, k
        if not np.isfinite(galat) or galat > 1e100:
            break
    raise RuntimeError("SOR tidak konvergen.")


if __name__ == '__main__':
    print("=== SUCCESSIVE OVER-RELAXATION (SOR) ===")
    print("Contoh: persamaan Poisson 1D -u'' = 1 pada 20 titik.")
    n = 20
    A0 = 2 * np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1)
    A, b = baca_spl(A0, np.ones(n) / (n + 1)**2)
    w_opt = omega_optimum(A)
    print(f"Omega optimum teoretis: {w_opt:.4f}\n")
    print(" omega   iterasi")
    for w in (1.0, 1.2, 1.5, w_opt, 1.9):
        x, k = sor(A, b, omega=w)
        print(f"{w:6.3f}  {k:7d}")
    print(f"\n||Ax - b|| = {np.linalg.norm(A @ x - b):.2e}")
