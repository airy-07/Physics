"""
Eliminasi Gauss-Jordan untuk Sistem Persamaan Linier (SPL) Ax = b.

Matriks augmented [A | b] diubah dengan Operasi Baris Elementer (OBE) sampai
menjadi [I | x]. Berbeda dengan eliminasi Gauss, elemen di ATAS pivot juga
dinolkan sehingga tidak perlu substitusi mundur. Biayanya sekitar n^3 operasi,
lebih mahal daripada eliminasi Gauss (2n^3/3), tetapi sekaligus dapat
menghasilkan invers matriks dari [A | I].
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


def gauss_jordan(A, B, verbose=False):
    """
    Mereduksi [A | B] menjadi [I | X] dengan partial pivoting.

    Parameter:
        A (ndarray n x n)      : matriks koefisien.
        B (ndarray n atau n x m): satu atau beberapa ruas kanan.
        verbose (bool)         : tampilkan matriks setelah tiap kolom.
    Kembalian:
        ndarray: solusi X dengan bentuk yang sama seperti B.
    """
    A, B = np.array(A, dtype=float), np.array(B, dtype=float)
    n = A.shape[0]
    if A.shape != (n, n) or B.shape[0] != n:
        raise ValueError("Ukuran A dan B tidak sesuai.")
    M = np.hstack([A, B.reshape(n, -1)])
    for k in range(n):
        # 1. Pilih pivot terbesar pada kolom k agar galat pembulatan kecil
        p = k + np.argmax(np.abs(M[k:, k]))
        if abs(M[p, k]) < 1e-12:
            raise ValueError("Matriks singular: tidak ada solusi unik.")
        M[[k, p]] = M[[p, k]]
        # 2. Normalkan baris pivot sehingga pivot = 1
        M[k] /= M[k, k]
        # 3. Nolkan seluruh elemen lain pada kolom k (atas dan bawah pivot)
        for i in range(n):
            if i != k:
                M[i] -= M[i, k] * M[k]
        if verbose:
            print(f"\nSetelah kolom {k + 1} (pivot dari baris {p + 1}):\n{np.round(M, 4)}")
    return M[:, n:].reshape(B.shape)


def invers_gauss_jordan(A):
    """Menghitung invers A dengan mereduksi [A | I] menjadi [I | A^-1]."""
    return gauss_jordan(A, np.eye(len(A)))


if __name__ == '__main__':
    print("=== ELIMINASI GAUSS-JORDAN ===")
    A, b = baca_spl([[0, 2, 3], [4, 6, 7], [2, -3, 6]], [8, -3, 5])
    A, b = periksa_spl(A, b)
    langkah = tanya("Tampilkan langkah? (y/n)", "y").lower() == "y"
    x = gauss_jordan(A, b, verbose=langkah)
    print("\nSolusi x      :", x)
    print("Invers A      :\n", invers_gauss_jordan(A))
    print(f"Selisih dengan NumPy: {np.linalg.norm(x - np.linalg.solve(A, b)):.2e}")
