"""
Metode Kuadrat Terkecil (Least Squares) linier.

Untuk model y = sum_j c_j phi_j(x), koefisien dipilih agar jumlah kuadrat residu
    S = sum_i [ y_i - sum_j c_j phi_j(x_i) ]^2
minimum. Syarat dS/dc = 0 menghasilkan persamaan normal
    (Phi^T Phi) c = Phi^T y ,   Phi_ij = phi_j(x_i).
Untuk garis lurus y = a + b x, solusinya
    b = (n Sxy - Sx Sy) / (n Sxx - Sx^2),  a = (Sy - b Sx) / n.
"""
import numpy as np
import matplotlib.pyplot as plt


def garis_lurus(x, y):
    """Kuadrat terkecil y = a + b x; mengembalikan (a, b)."""
    x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    n = len(x)
    penyebut = n * np.sum(x**2) - np.sum(x)**2
    if n < 2 or penyebut == 0:
        raise ValueError("Butuh minimal dua nilai x yang berbeda.")
    b = (n * np.sum(x * y) - np.sum(x) * np.sum(y)) / penyebut
    return (np.sum(y) - b * np.sum(x)) / n, b


def least_square(x, y, basis):
    """
    Kuadrat terkecil untuk sembarang fungsi basis.

    Parameter:
        basis (list of callable): phi_j(x), misalnya [np.ones_like, np.sin].
    Kembalian:
        tuple (koefisien, R^2).
    """
    x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    Phi = np.column_stack([phi(x) for phi in basis])
    c = np.linalg.solve(Phi.T @ Phi, Phi.T @ y)
    residu = y - Phi @ c
    return c, 1 - residu @ residu / np.sum((y - y.mean())**2)


if __name__ == '__main__':
    print("=== KUADRAT TERKECIL ===")
    print("Data: gaya pegas F (N) terhadap pertambahan panjang x (m), F = k x.")
    x = np.array([0.00, 0.02, 0.04, 0.06, 0.08, 0.10])
    F = np.array([0.02, 0.51, 0.98, 1.52, 2.01, 2.47])
    a, k = garis_lurus(x, F)
    print(f"Konstanta pegas k = {k:.3f} N/m, titik potong = {a:.4f} N")
    c, r2 = least_square(x, F, [np.ones_like, lambda v: v])
    print(f"Lewat persamaan normal : k = {c[1]:.3f} N/m, R^2 = {r2:.6f}")
    print(f"Pembanding np.polyfit  : k = {np.polyfit(x, F, 1)[0]:.3f} N/m")
    plt.plot(x, F, "o", label="Data")
    plt.plot(x, a + k * x, label=f"F = {a:.3f} + {k:.2f} x")
    plt.xlabel("x (m)")
    plt.ylabel("F (N)")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()
