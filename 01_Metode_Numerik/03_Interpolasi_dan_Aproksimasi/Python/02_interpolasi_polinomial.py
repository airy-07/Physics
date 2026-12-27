"""
Interpolasi Polinomial dengan matriks Vandermonde, dan fenomena Runge.

Melalui n titik dengan x berbeda terdapat tepat satu polinomial berderajat paling
tinggi n-1. Koefisiennya memenuhi SPL
    sum_j c_j x_i^j = y_i .
Dengan titik berjarak sama, polinomial derajat tinggi berosilasi liar di tepi
interval (fenomena Runge). Titik Chebyshev x_k = cos((2k+1) pi / 2n) mengatasinya.
"""
import numpy as np
import matplotlib.pyplot as plt


def tanya(teks, bawaan):
    """Meminta masukan pengguna; tekan Enter untuk memakai nilai bawaan."""
    try:
        jawaban = input(f"{teks} [{bawaan}]: ").strip()
    except EOFError:
        print()
        jawaban = ""
    return type(bawaan)(jawaban) if jawaban else bawaan


def koefisien_polinomial(x_data, y_data):
    """Koefisien c_0, c_1, ... (pangkat menaik) dari polinomial interpolasi."""
    x_data = np.asarray(x_data, dtype=float)
    if len(np.unique(x_data)) != len(x_data):
        raise ValueError("Nilai x_data tidak boleh ada yang sama.")
    return np.linalg.solve(np.vander(x_data, increasing=True), np.asarray(y_data, dtype=float))


def evaluasi(koef, x):
    """Mengevaluasi polinomial (koefisien menaik) dengan skema Horner."""
    hasil = np.zeros_like(np.asarray(x, dtype=float))
    for c in koef[::-1]:
        hasil = hasil * x + c
    return hasil


def titik_chebyshev(n, a=-1.0, b=1.0):
    """n titik Chebyshev pada [a, b]."""
    return (a + b) / 2 + (b - a) / 2 * np.cos((2 * np.arange(n) + 1) * np.pi / (2 * n))


if __name__ == '__main__':
    print("=== INTERPOLASI POLINOMIAL ===")
    c = koefisien_polinomial([0, 1, 2, 3], [1, 2, 9, 28])
    print("Data dari y = x^3 + 1, koefisien c_0..c_3 =", np.round(c, 10))

    n = tanya("Jumlah titik untuk uji Runge", 11)
    f = lambda x: 1 / (1 + 25 * x**2)
    xs = np.linspace(-1, 1, 1000)
    plt.plot(xs, f(xs), "k", label="1/(1+25x²)")
    for nama, xd in (("berjarak sama", np.linspace(-1, 1, n)), ("Chebyshev", titik_chebyshev(n))):
        p = evaluasi(koefisien_polinomial(xd, f(xd)), xs)
        print(f"Galat maksimum titik {nama:14s}: {np.max(np.abs(p - f(xs))):.4f}")
        plt.plot(xs, p, "--", label=f"Titik {nama}")
    plt.title("Fenomena Runge")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()
