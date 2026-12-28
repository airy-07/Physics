"""
Iterasi Jacobi untuk SPL Ax = b.

Setiap persamaan diselesaikan untuk variabel diagonalnya memakai nilai dari
iterasi SEBELUMNYA:
    x_i^(k+1) = (b_i - sum_{j != i} a_ij x_j^(k)) / a_ii
Metode pasti konvergen bila A dominan diagonal secara ketat. Syarat umumnya
adalah jari-jari spektral matriks iterasi rho(I - D^-1 A) < 1. Karena semua
komponen dihitung terpisah, Jacobi mudah diparalelkan.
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


def dominan_diagonal(A):
    """True bila |a_ii| > jumlah |a_ij| (j != i) pada semua baris."""
    A = np.abs(np.asarray(A, dtype=float))
    return bool(np.all(2 * np.diag(A) > A.sum(axis=1)))


def jari_jari_spektral(A):
    """Jari-jari spektral matriks iterasi Jacobi, rho(I - D^-1 A)."""
    A = np.asarray(A, dtype=float)
    G = np.eye(len(A)) - A / np.diag(A)[:, None]
    return float(np.max(np.abs(np.linalg.eigvals(G))))


def iterasi_jacobi(A, b, x0=None, tol=1e-10, maks_iter=1000, verbose=False):
    """
    Menyelesaikan Ax = b dengan iterasi Jacobi.

    Parameter:
        A, b       : matriks koefisien (n x n) dan ruas kanan (n).
        x0         : tebakan awal (bawaan: nol).
        tol        : berhenti bila perubahan maksimum antar-iterasi < tol.
        maks_iter  : batas iterasi.
    Kembalian:
        tuple (x, riwayat) dengan riwayat = perubahan maksimum tiap iterasi.
    Pengecualian:
        ValueError bila ada diagonal nol; RuntimeError bila tidak konvergen.
    """
    A, b = periksa_spl(A, b)
    D = np.diag(A)
    if np.any(D == 0):
        raise ValueError("Elemen diagonal tidak boleh nol; tukar baris lebih dulu.")
    R = A - np.diag(D)
    x = np.zeros_like(b) if x0 is None else np.array(x0, dtype=float)
    riwayat = []
    for k in range(1, maks_iter + 1):
        x_baru = (b - R @ x) / D
        galat = np.max(np.abs(x_baru - x))
        riwayat.append(galat)
        if verbose:
            print(f"{k:4d}  {np.array2string(x_baru, precision=6)}  galat = {galat:.3e}")
        x = x_baru
        if galat < tol:
            return x, riwayat
        if not np.isfinite(galat) or galat > 1e100:
            break
    raise RuntimeError("Jacobi tidak konvergen. Periksa dominansi diagonal A.")


if __name__ == '__main__':
    print("=== ITERASI JACOBI ===")
    A, b = baca_spl([[10, -1, 2, 0], [-1, 11, -1, 3], [2, -1, 10, -1], [0, 3, -1, 8]],
                    [6, 25, -11, 15])
    print("Dominan diagonal ketat :", dominan_diagonal(A))
    print(f"Jari-jari spektral     : {jari_jari_spektral(A):.4f} (konvergen bila < 1)")
    x, riwayat = iterasi_jacobi(A, b, verbose=True)
    print(f"\nKonvergen dalam {len(riwayat)} iterasi, x = {x}")
    print(f"||Ax - b|| = {np.linalg.norm(A @ x - b):.2e}")
