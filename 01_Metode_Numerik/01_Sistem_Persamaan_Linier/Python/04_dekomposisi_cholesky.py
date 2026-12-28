"""
Dekomposisi Cholesky: A = L L^T untuk matriks simetris positif definit (SPD).

Rumus elemen:
    l_jj = sqrt(a_jj - sum_{k<j} l_jk^2)
    l_ij = (a_ij - sum_{k<j} l_ik l_jk) / l_jj ,  i > j
Biayanya n^3/3 operasi, setengah dari LU, dan stabil tanpa pivoting. Matriks
SPD sering muncul di fisika: matriks kekakuan pegas, matriks massa, matriks
kovarians, dan diskretisasi persamaan Poisson.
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


def dekomposisi_cholesky(A, verbose=False):
    """
    Menghitung matriks segitiga bawah L sehingga A = L L^T.

    Parameter:
        A (ndarray n x n): matriks simetris positif definit.
    Kembalian:
        ndarray: L segitiga bawah dengan diagonal positif.
    Pengecualian:
        ValueError bila A tidak simetris atau tidak positif definit.
    """
    A = np.array(A, dtype=float)
    if A.ndim != 2 or A.shape[0] != A.shape[1] or not np.allclose(A, A.T):
        raise ValueError("Matriks A harus persegi dan simetris.")
    n = A.shape[0]
    L = np.zeros((n, n))
    for j in range(n):
        d = A[j, j] - L[j, :j] @ L[j, :j]
        if d <= 0:
            raise ValueError("Matriks tidak positif definit.")
        L[j, j] = np.sqrt(d)
        L[j + 1:, j] = (A[j + 1:, j] - L[j + 1:, :j] @ L[j, :j]) / L[j, j]
        if verbose:
            print(f"Kolom {j + 1}: l_jj = sqrt({d:.4f}) = {L[j, j]:.4f}, "
                  f"elemen di bawahnya = {np.round(L[j + 1:, j], 4)}")
    return L


def selesaikan_cholesky(A, b, verbose=False):
    """Menyelesaikan Ax = b: Ly = b (maju), lalu L^T x = y (mundur)."""
    L = dekomposisi_cholesky(A, verbose)
    n = len(b)
    y, x = np.zeros(n), np.zeros(n)
    for i in range(n):
        y[i] = (b[i] - L[i, :i] @ y[:i]) / L[i, i]
    for i in range(n - 1, -1, -1):
        x[i] = (y[i] - L[i + 1:, i] @ x[i + 1:]) / L[i, i]
    return x


if __name__ == '__main__':
    print("=== DEKOMPOSISI CHOLESKY ===")
    print("Contoh: matriks kekakuan tiga massa yang dihubungkan pegas.")
    A, b = baca_spl([[4, -2, 0], [-2, 4, -2], [0, -2, 4]], [2, 0, 6])
    A, b = periksa_spl(A, b)
    langkah = tanya("Tampilkan langkah? (y/n)", "y").lower() == "y"
    x = selesaikan_cholesky(A, b, verbose=langkah)
    L = dekomposisi_cholesky(A)
    print("\nL =\n", L)
    print("Solusi x        :", x)
    print(f"||A - L L^T||   : {np.linalg.norm(A - L @ L.T):.2e}")
    print(f"Selisih NumPy   : {np.linalg.norm(x - np.linalg.solve(A, b)):.2e}")
