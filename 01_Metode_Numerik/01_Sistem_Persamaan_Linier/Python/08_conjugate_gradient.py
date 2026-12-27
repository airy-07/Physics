"""
Conjugate Gradient (CG) untuk SPL dengan A simetris positif definit.

Menyelesaikan Ax = b setara dengan meminimumkan energi kuadratik
    phi(x) = 1/2 x^T A x - b^T x .
CG bergerak sepanjang arah-arah yang saling A-konjugat (p_i^T A p_j = 0),
sehingga dalam aritmetika eksak selesai paling banyak n langkah. Laju
konvergensinya bergantung pada sqrt(kappa(A)), dan cukup membutuhkan hasil kali
matriks-vektor sehingga cocok untuk matriks jarang berukuran besar.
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


def conjugate_gradient(A, b, x0=None, tol=1e-10, maks_iter=None, verbose=False):
    """
    Menyelesaikan Ax = b dengan CG.

    Parameter:
        A (ndarray n x n) : simetris positif definit.
        b (ndarray n)     : ruas kanan.
        tol (float)       : berhenti bila ||r|| <= tol * ||b||.
    Kembalian:
        tuple (x, riwayat norma residu).
    """
    A, b = periksa_spl(A, b)
    if not np.allclose(A, A.T):
        raise ValueError("CG membutuhkan matriks simetris. Gunakan GMRES atau BiCG.")
    x = np.zeros_like(b) if x0 is None else np.array(x0, dtype=float)
    r = b - A @ x
    p = r.copy()
    rr = r @ r
    batas = tol * max(np.linalg.norm(b), 1e-300)
    riwayat = [np.sqrt(rr)]
    for k in range(1, (maks_iter or 10 * len(b)) + 1):
        if riwayat[-1] <= batas:
            break
        Ap = A @ p
        pAp = p @ Ap
        if pAp <= 0:
            raise ValueError("Matriks tidak positif definit.")
        alpha = rr / pAp            # panjang langkah optimum
        x += alpha * p
        r -= alpha * Ap
        rr_baru = r @ r
        p = r + (rr_baru / rr) * p  # arah baru, A-konjugat terhadap arah lama
        rr = rr_baru
        riwayat.append(np.sqrt(rr))
        if verbose:
            print(f"{k:4d}  alpha = {alpha:.6f}  ||r|| = {riwayat[-1]:.3e}")
    if riwayat[-1] > batas:
        raise RuntimeError("CG tidak konvergen dalam batas iterasi.")
    return x, riwayat


if __name__ == '__main__':
    print("=== CONJUGATE GRADIENT ===")
    A, b = baca_spl([[4, 1, 0], [1, 3, 1], [0, 1, 2]], [1, 2, 3])
    x, riwayat = conjugate_gradient(A, b, verbose=True)
    print(f"\nSolusi x = {x} dalam {len(riwayat) - 1} iterasi")
    print(f"Selisih NumPy: {np.linalg.norm(x - np.linalg.solve(A, b)):.2e}")

    n = 200
    A = 2 * np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1) + 0.01 * np.eye(n)
    x, riwayat = conjugate_gradient(A, np.ones(n))
    print(f"\nMatriks tridiagonal {n}x{n}: kappa = {np.linalg.cond(A):.0f}, "
          f"selesai dalam {len(riwayat) - 1} iterasi")
