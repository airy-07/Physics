"""
Kuadratur Gauss-Laguerre untuk integral setengah tak hingga.

    int_0^inf exp(-x) f(x) dx ~ sum_i w_i f(x_i)
Titik x_i adalah akar polinomial Laguerre L_n. Dengan algoritma Golub-Welsch, titik
dan bobot diperoleh dari nilai dan vektor eigen matriks tridiagonal simetris:
    J_kk = 2k + 1 ,  J_k,k+1 = k + 1 ,   w_i = (komponen pertama vektor eigen)^2 .
Eksak bila f polinomial derajat <= 2n - 1.
"""
import numpy as np


def titik_bobot_laguerre(n):
    """Titik dan bobot Gauss-Laguerre n titik (Golub-Welsch)."""
    k = np.arange(n)
    J = np.diag(2.0 * k + 1) + np.diag(k[1:].astype(float), 1) + np.diag(k[1:].astype(float), -1)
    x, V = np.linalg.eigh(J)
    return x, V[0]**2


def gauss_laguerre(f, n=20):
    """Menghitung int_0^inf exp(-x) f(x) dx dengan n titik."""
    x, w = titik_bobot_laguerre(n)
    return np.sum(w * f(x))


if __name__ == '__main__':
    print("=== KUADRATUR GAUSS-LAGUERRE ===")
    print("int exp(-x) x^4 dx = 4! :", gauss_laguerre(lambda x: x**4, 3))
    print("\nIntegral hukum Stefan-Boltzmann: int x^3/(e^x - 1) dx = pi^4/15")
    eksak = np.pi**4 / 15
    for n in (2, 5, 10, 20):
        # x^3/(e^x - 1) = e^-x * x^3/(1 - e^-x)
        I = gauss_laguerre(lambda x: x**3 / (1 - np.exp(-x)), n)
        print(f"  n = {n:2d}: {I:.12f}, galat = {abs(I - eksak):.1e}")
    x, w = titik_bobot_laguerre(10)
    x0, w0 = np.polynomial.laguerre.laggauss(10)
    print(f"\nSelisih dengan NumPy (n = 10): {np.max(np.abs(x - x0)):.1e} dan {np.max(np.abs(w - w0)):.1e}")
