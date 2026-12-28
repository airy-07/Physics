"""
Dekomposisi LU dengan partial pivoting: PA = LU.

L adalah segitiga bawah berdiagonal 1, U segitiga atas, P matriks permutasi.
Setelah faktorisasi (sekitar 2n^3/3 operasi), setiap ruas kanan baru cukup
diselesaikan dengan dua substitusi (2n^2 operasi):
    Ly = Pb   (substitusi maju)
    Ux = y    (substitusi mundur)
Karena itu LU cocok bila A tetap tetapi b berubah-ubah, misalnya respons
rangkaian listrik yang sama terhadap berbagai sumber tegangan.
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


def dekomposisi_lu(A, verbose=False):
    """
    Memfaktorkan A menjadi P, L, U (Doolittle dengan partial pivoting).

    Parameter:
        A (ndarray n x n): matriks koefisien nonsingular.
    Kembalian:
        tuple (P, L, U) sehingga P @ A = L @ U.
    """
    U = np.array(A, dtype=float)
    n = U.shape[0]
    if U.shape != (n, n):
        raise ValueError("Matriks A harus persegi.")
    L, P = np.eye(n), np.eye(n)
    for k in range(n):
        p = k + np.argmax(np.abs(U[k:, k]))
        if abs(U[p, k]) < 1e-12:
            raise ValueError("Matriks singular.")
        if p != k:
            U[[k, p]] = U[[p, k]]
            P[[k, p]] = P[[p, k]]
            L[[k, p], :k] = L[[p, k], :k]  # hanya pengali yang sudah dihitung
        for i in range(k + 1, n):
            L[i, k] = U[i, k] / U[k, k]
            U[i, k:] -= L[i, k] * U[k, k:]
            U[i, k] = 0.0
        if verbose:
            print(f"\nKolom {k + 1}:\nL =\n{np.round(L, 4)}\nU =\n{np.round(U, 4)}")
    return P, L, U


def substitusi_maju(L, b):
    """Menyelesaikan Ly = b untuk L segitiga bawah."""
    y = np.zeros(len(b))
    for i in range(len(b)):
        y[i] = (b[i] - L[i, :i] @ y[:i]) / L[i, i]
    return y


def substitusi_mundur(U, y):
    """Menyelesaikan Ux = y untuk U segitiga atas."""
    x = np.zeros(len(y))
    for i in range(len(y) - 1, -1, -1):
        x[i] = (y[i] - U[i, i + 1:] @ x[i + 1:]) / U[i, i]
    return x


def selesaikan_lu(A, b, verbose=False):
    """Menyelesaikan Ax = b lewat dekomposisi LU."""
    P, L, U = dekomposisi_lu(A, verbose)
    return substitusi_mundur(U, substitusi_maju(L, P @ np.asarray(b, dtype=float)))


def determinan_lu(A):
    """Determinan A = tanda permutasi dikali hasil kali diagonal U."""
    P, _, U = dekomposisi_lu(A)
    return round(np.linalg.det(P)) * np.prod(np.diag(U))


if __name__ == '__main__':
    print("=== DEKOMPOSISI LU ===")
    A, b = baca_spl([[2, 1, 1], [4, -6, 0], [-2, 7, 2]], [5, -2, 9])
    A, b = periksa_spl(A, b)
    langkah = tanya("Tampilkan langkah? (y/n)", "y").lower() == "y"
    P, L, U = dekomposisi_lu(A, verbose=langkah)
    x = selesaikan_lu(A, b)
    print("\nSolusi x     :", x)
    print(f"Determinan   : {determinan_lu(A):.6f}")
    print(f"||PA - LU||  : {np.linalg.norm(P @ A - L @ U):.2e}")
    print(f"||Ax - b||   : {np.linalg.norm(A @ x - b):.2e}")
