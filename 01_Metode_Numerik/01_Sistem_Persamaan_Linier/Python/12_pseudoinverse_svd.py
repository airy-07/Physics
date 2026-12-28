"""
Pseudoinverse Moore-Penrose lewat Singular Value Decomposition (SVD).

SVD: A = U S V^T dengan nilai singular s_1 >= s_2 >= ... >= 0. Pseudoinversnya
    A^+ = V S^+ U^T ,  S^+ = diag(1/s_i) untuk s_i > batas, dan 0 untuk lainnya.
x = A^+ b memberi:
- solusi tepat bila A persegi dan nonsingular,
- solusi kuadrat terkecil bila persamaan lebih banyak daripada variabel,
- solusi bernorma terkecil bila persamaan kurang atau A singular.

Di sini SVD dihitung dari nol dengan metode Jacobi satu sisi: kolom-kolom A
diputar berpasangan sampai semuanya saling tegak lurus.
"""
import numpy as np


def svd_jacobi(A, tol=1e-14, maks_sapuan=60):
    """
    SVD tereduksi dengan rotasi Jacobi satu sisi.

    Parameter:
        A (ndarray m x n).
    Kembalian:
        tuple (U, s, Vt) sehingga A = U @ diag(s) @ Vt, s terurut menurun.
    """
    A = np.array(A, dtype=float)
    if A.shape[0] < A.shape[1]:
        U, s, Vt = svd_jacobi(A.T, tol, maks_sapuan)
        return Vt.T, s, U.T
    n = A.shape[1]
    U, V = A.copy(), np.eye(n)
    # Kolom yang jauh lebih kecil dari ini hanya berisi galat pembulatan
    kecil = (np.finfo(float).eps * np.linalg.norm(A))**2
    for _ in range(maks_sapuan):
        konvergen = True
        for p in range(n - 1):
            for q in range(p + 1, n):
                a, b, c = U[:, p] @ U[:, p], U[:, q] @ U[:, q], U[:, p] @ U[:, q]
                if min(a, b) <= kecil or abs(c) <= tol * np.sqrt(a * b):
                    continue
                konvergen = False
                # Sudut rotasi yang membuat kolom p dan q tegak lurus
                zeta = (b - a) / (2 * c)
                t = (1.0 if zeta >= 0 else -1.0) / (abs(zeta) + np.hypot(1, zeta))
                cs = 1 / np.hypot(1, t)
                rot = np.array([[cs, cs * t], [-cs * t, cs]])
                U[:, [p, q]] = U[:, [p, q]] @ rot
                V[:, [p, q]] = V[:, [p, q]] @ rot
        if konvergen:
            break
    s = np.linalg.norm(U, axis=0)
    urut = np.argsort(s)[::-1]
    s, U, V = s[urut], U[:, urut], V[:, urut]
    nyata = s > np.sqrt(kecil)
    U[:, nyata] /= s[nyata]
    U[:, ~nyata], s[~nyata] = 0.0, 0.0
    return U, s, V.T


def pseudoinverse(A, rcond=1e-12):
    """Pseudoinverse Moore-Penrose; nilai singular < rcond * s_maks dianggap nol."""
    U, s, Vt = svd_jacobi(A)
    s_inv = np.array([1 / v if v > rcond * s[0] else 0.0 for v in s])
    return Vt.T @ (s_inv[:, None] * U.T)


if __name__ == '__main__':
    print("=== PSEUDOINVERSE DENGAN SVD ===")
    kasus = [
        ("Persegi nonsingular", [[2, 1], [1, 3]], [3, 5]),
        ("Persamaan berlebih (kuadrat terkecil)", [[1, 0], [1, 1], [1, 2], [1, 3]], [1.1, 2.9, 5.2, 6.8]),
        ("Persamaan kurang (norma terkecil)", [[1, 2, 3], [4, 5, 6]], [14, 32]),
        ("Matriks singular", [[1, 2], [2, 4]], [5, 10]),
    ]
    for nama, A, b in kasus:
        A, b = np.array(A, dtype=float), np.array(b, dtype=float)
        _, s, _ = svd_jacobi(A)
        x = pseudoinverse(A) @ b
        print(f"\n[{nama}]")
        print(f"  Nilai singular = {np.round(s, 6)}")
        print(f"  x = {x}, ||Ax - b|| = {np.linalg.norm(A @ x - b):.3e}")
        print(f"  Selisih dengan np.linalg.pinv = "
              f"{np.linalg.norm(pseudoinverse(A) - np.linalg.pinv(A)):.2e}")
