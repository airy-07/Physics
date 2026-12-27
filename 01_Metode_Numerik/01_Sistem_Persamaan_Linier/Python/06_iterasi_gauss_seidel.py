"""
Iterasi Gauss-Seidel untuk SPL Ax = b.

Seperti Jacobi, tetapi nilai yang baru dihitung LANGSUNG dipakai:
    x_i^(k+1) = (b_i - sum_{j<i} a_ij x_j^(k+1) - sum_{j>i} a_ij x_j^(k)) / a_ii
Konvergen bila A dominan diagonal ketat atau simetris positif definit. Untuk
banyak masalah (misalnya persamaan Laplace) jumlah iterasinya sekitar separuh
Jacobi.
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


def iterasi_gauss_seidel(A, b, x0=None, tol=1e-10, maks_iter=1000, verbose=False):
    """
    Menyelesaikan Ax = b dengan iterasi Gauss-Seidel.

    Parameter:
        A, b      : matriks koefisien (n x n) dan ruas kanan (n).
        x0        : tebakan awal (bawaan: nol).
        tol       : toleransi perubahan maksimum antar-iterasi.
        maks_iter : batas iterasi.
    Kembalian:
        tuple (x, riwayat perubahan maksimum tiap iterasi).
    """
    A, b = periksa_spl(A, b)
    n = len(b)
    if np.any(np.diag(A) == 0):
        raise ValueError("Elemen diagonal tidak boleh nol; tukar baris lebih dulu.")
    x = np.zeros(n) if x0 is None else np.array(x0, dtype=float)
    riwayat = []
    for k in range(1, maks_iter + 1):
        x_lama = x.copy()
        for i in range(n):
            # x[:i] sudah bernilai iterasi baru, x[i+1:] masih nilai lama
            x[i] = (b[i] - A[i, :i] @ x[:i] - A[i, i + 1:] @ x[i + 1:]) / A[i, i]
        galat = np.max(np.abs(x - x_lama))
        riwayat.append(galat)
        if verbose:
            print(f"{k:4d}  {np.array2string(x, precision=6)}  galat = {galat:.3e}")
        if galat < tol:
            return x, riwayat
        if not np.isfinite(galat) or galat > 1e100:
            break
    raise RuntimeError("Gauss-Seidel tidak konvergen untuk matriks ini.")


if __name__ == '__main__':
    print("=== ITERASI GAUSS-SEIDEL ===")
    A, b = baca_spl([[10, -1, 2, 0], [-1, 11, -1, 3], [2, -1, 10, -1], [0, 3, -1, 8]],
                    [6, 25, -11, 15])
    x, riwayat = iterasi_gauss_seidel(A, b, verbose=True)
    print(f"\nKonvergen dalam {len(riwayat)} iterasi, x = {x}")
    print(f"||Ax - b|| = {np.linalg.norm(A @ x - b):.2e}")
