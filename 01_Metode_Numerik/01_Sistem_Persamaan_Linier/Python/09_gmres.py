"""
GMRES (Generalized Minimal Residual) untuk SPL umum, termasuk nonsimetris.

Pada langkah ke-m, GMRES mencari x di x0 + K_m, dengan ruang Krylov
    K_m = span{r0, A r0, ..., A^(m-1) r0},
yang meminimumkan ||b - Ax||. Basis ortonormal Q dibangun dengan proses Arnoldi:
    A Q_m = Q_(m+1) H_m ,
sehingga masalahnya menyusut menjadi kuadrat terkecil kecil
    min_y || beta e1 - H_m y || .
Residu tidak pernah naik. Agar hemat memori, proses diulang (restart) tiap m langkah.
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


def gmres(A, b, x0=None, tol=1e-10, restart=30, maks_siklus=100, verbose=False):
    """
    Menyelesaikan Ax = b dengan GMRES(restart).

    Parameter:
        A (ndarray n x n) : matriks nonsingular, boleh nonsimetris.
        b (ndarray n)     : ruas kanan.
        restart (int)     : dimensi maksimum ruang Krylov sebelum diulang.
    Kembalian:
        tuple (x, riwayat norma residu).
    """
    A, b = periksa_spl(A, b)
    n = len(b)
    x = np.zeros(n) if x0 is None else np.array(x0, dtype=float)
    batas = tol * max(np.linalg.norm(b), 1e-300)
    riwayat = [np.linalg.norm(b - A @ x)]
    m = min(restart, n)
    for _ in range(maks_siklus):
        r = b - A @ x
        beta = np.linalg.norm(r)
        if beta <= batas:
            return x, riwayat
        Q, H = np.zeros((n, m + 1)), np.zeros((m + 1, m))
        Q[:, 0] = r / beta
        for j in range(m):
            # Arnoldi: ortogonalkan A q_j terhadap basis yang sudah ada
            w = A @ Q[:, j]
            for i in range(j + 1):
                H[i, j] = Q[:, i] @ w
                w -= H[i, j] * Q[:, i]
            H[j + 1, j] = np.linalg.norm(w)
            e1 = np.zeros(j + 2)
            e1[0] = beta
            y = np.linalg.lstsq(H[:j + 2, :j + 1], e1, rcond=None)[0]
            residu = np.linalg.norm(e1 - H[:j + 2, :j + 1] @ y)
            riwayat.append(residu)
            if verbose:
                print(f"  langkah {len(riwayat) - 1:3d}  ||r|| = {residu:.3e}")
            if residu <= batas or H[j + 1, j] < 1e-14:
                break
            Q[:, j + 1] = w / H[j + 1, j]
        x = x + Q[:, :j + 1] @ y
    if np.linalg.norm(b - A @ x) <= 10 * batas:
        return x, riwayat
    raise RuntimeError("GMRES tidak konvergen.")


if __name__ == '__main__':
    print("=== GMRES ===")
    A, b = baca_spl([[4, 1, 0, 2], [-1, 5, 1, 0], [0, 2, 6, -1], [1, 0, -2, 7]], [7, 5, 7, 6])
    x, riwayat = gmres(A, b, verbose=True)
    print(f"\nSolusi x = {x}")
    print(f"||Ax - b||    = {np.linalg.norm(A @ x - b):.2e}")
    print(f"Selisih NumPy = {np.linalg.norm(x - np.linalg.solve(A, b)):.2e}")
