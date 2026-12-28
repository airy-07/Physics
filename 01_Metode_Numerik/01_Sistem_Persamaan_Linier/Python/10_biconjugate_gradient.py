"""
BiConjugate Gradient (BiCG) untuk SPL nonsimetris.

BiCG menjalankan dua barisan residu, satu untuk A dan satu "bayangan" untuk A^T,
yang dibuat saling biortogonal. Tiap iterasi hanya menyimpan beberapa vektor
(berbeda dari GMRES yang menyimpan seluruh basis), tetapi residunya bisa naik
turun dan metode dapat gagal (breakdown) bila r~^T r atau p~^T A p mendekati nol.
Bila A simetris dan r~0 = r0, BiCG identik dengan CG.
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


def bicg(A, b, x0=None, tol=1e-10, maks_iter=None, verbose=False):
    """
    Menyelesaikan Ax = b dengan BiCG.

    Parameter:
        A (ndarray n x n) : matriks nonsingular, boleh nonsimetris.
        b (ndarray n)     : ruas kanan.
    Kembalian:
        tuple (x, riwayat norma residu).
    """
    A, b = periksa_spl(A, b)
    x = np.zeros_like(b) if x0 is None else np.array(x0, dtype=float)
    r = b - A @ x
    r_b = r.copy()                 # residu bayangan
    p, p_b = r.copy(), r_b.copy()
    rho = r_b @ r
    batas = tol * max(np.linalg.norm(b), 1e-300)
    riwayat = [np.linalg.norm(r)]
    for k in range(1, (maks_iter or 20 * len(b)) + 1):
        if riwayat[-1] <= batas:
            return x, riwayat
        Ap = A @ p
        penyebut = p_b @ Ap
        if abs(penyebut) < 1e-300 or abs(rho) < 1e-300:
            raise RuntimeError("BiCG breakdown; coba tebakan awal lain atau GMRES.")
        alpha = rho / penyebut
        x += alpha * p
        r -= alpha * Ap
        r_b -= alpha * (A.T @ p_b)
        rho_baru = r_b @ r
        beta = rho_baru / rho
        p = r + beta * p
        p_b = r_b + beta * p_b
        rho = rho_baru
        riwayat.append(np.linalg.norm(r))
        if verbose:
            print(f"{k:4d}  alpha = {alpha: .6f}  beta = {beta: .3e}  ||r|| = {riwayat[-1]:.3e}")
    if riwayat[-1] <= batas:
        return x, riwayat
    raise RuntimeError("BiCG tidak konvergen.")


if __name__ == '__main__':
    print("=== BICONJUGATE GRADIENT ===")
    A, b = baca_spl([[4, 1, 0, 2], [-1, 5, 1, 0], [0, 2, 6, -1], [1, 0, -2, 7]], [7, 5, 7, 6])
    x, riwayat = bicg(A, b, verbose=True)
    print(f"\nSolusi x = {x}")
    print(f"||Ax - b||    = {np.linalg.norm(A @ x - b):.2e}")
    print(f"Selisih NumPy = {np.linalg.norm(x - np.linalg.solve(A, b)):.2e}")
