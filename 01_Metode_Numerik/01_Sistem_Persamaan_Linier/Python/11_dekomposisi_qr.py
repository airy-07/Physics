"""
Dekomposisi QR: A = QR, Q ortogonal (Q^T Q = I) dan R segitiga atas.

Dua cara diimplementasikan:
1. Gram-Schmidt termodifikasi : ortogonalisasi kolom satu per satu.
2. Refleksi Householder       : H = I - 2 v v^T / (v^T v), lebih stabil.
Untuk SPL atau kuadrat terkecil, Ax = b menjadi Rx = Q^T b. Cara ini lebih
stabil daripada persamaan normal A^T A x = A^T b, karena kappa(A^T A) = kappa(A)^2.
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


def qr_gram_schmidt(A):
    """QR tereduksi dengan Gram-Schmidt termodifikasi. A berukuran m x n, m >= n."""
    V = np.array(A, dtype=float)
    m, n = V.shape
    Q, R = np.zeros((m, n)), np.zeros((n, n))
    batas = 1e-15 * np.linalg.norm(V)
    for j in range(n):
        R[j, j] = np.linalg.norm(V[:, j])
        if R[j, j] <= batas:
            raise ValueError("Kolom matriks bergantung linier.")
        Q[:, j] = V[:, j] / R[j, j]
        for k in range(j + 1, n):
            R[j, k] = Q[:, j] @ V[:, k]
            V[:, k] -= R[j, k] * Q[:, j]
    return Q, R


def qr_householder(A):
    """QR tereduksi dengan refleksi Householder. A berukuran m x n, m >= n."""
    R = np.array(A, dtype=float)
    m, n = R.shape
    Q = np.eye(m)
    for k in range(min(m - 1, n)):
        v = R[k:, k].copy()
        v[0] += np.copysign(np.linalg.norm(v), v[0])  # tanda dipilih agar tidak saling hapus
        if np.linalg.norm(v) == 0:
            continue
        v /= np.linalg.norm(v)
        R[k:, k:] -= 2 * np.outer(v, v @ R[k:, k:])
        Q[:, k:] -= 2 * np.outer(Q[:, k:] @ v, v)
    return Q[:, :n], np.triu(R[:n])


def selesaikan_qr(A, b):
    """Solusi Ax = b (atau kuadrat terkecil bila m > n) dengan QR Householder."""
    Q, R = qr_householder(A)
    if np.min(np.abs(np.diag(R))) <= 1e-12 * np.linalg.norm(R):
        raise ValueError("Kolom matriks bergantung linier.")
    y = Q.T @ np.asarray(b, dtype=float)
    x = np.zeros(len(y))
    for i in range(len(y) - 1, -1, -1):
        x[i] = (y[i] - R[i, i + 1:] @ x[i + 1:]) / R[i, i]
    return x


if __name__ == '__main__':
    print("=== DEKOMPOSISI QR ===")
    A, b = baca_spl([[12, -51, 4], [6, 167, -68], [-4, 24, -41]], [1, 2, 3])
    for nama, metode in (("Gram-Schmidt", qr_gram_schmidt), ("Householder", qr_householder)):
        Q, R = metode(A)
        print(f"\n[{nama}]\nQ =\n{np.round(Q, 4)}\nR =\n{np.round(R, 4)}")
        print(f"||A - QR|| = {np.linalg.norm(A - Q @ R):.2e}, "
              f"||Q^T Q - I|| = {np.linalg.norm(Q.T @ Q - np.eye(len(R))):.2e}")
    x = selesaikan_qr(A, b)
    print(f"\nSolusi x = {x}, ||Ax - b|| = {np.linalg.norm(A @ x - b):.2e}")

    H = np.array([[1 / (i + j + 1) for j in range(10)] for i in range(10)])  # matriks Hilbert
    print("\nUji matriks Hilbert 10x10 (sangat ill-conditioned), ||Q^T Q - I||:")
    for nama, metode in (("Gram-Schmidt", qr_gram_schmidt), ("Householder", qr_householder)):
        try:
            Q, _ = metode(H)
            print(f"  {nama:13s}: {np.linalg.norm(Q.T @ Q - np.eye(10)):.2e}")
        except ValueError as e:
            print(f"  {nama:13s}: gagal ({e})")
