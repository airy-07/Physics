"""
Kuadratur Gauss-Hermite untuk integral dengan bobot Gauss.

    int_(-inf)^(inf) exp(-x^2) f(x) dx ~ sum_i w_i f(x_i)
Titik x_i adalah akar polinomial Hermite H_n. Dengan Golub-Welsch:
    J_k,k+1 = sqrt((k + 1)/2) ,   w_i = sqrt(pi) (komponen pertama vektor eigen)^2 .
Berguna untuk rata-rata distribusi normal dan nilai harap osilator kuantum.
"""
import numpy as np


def titik_bobot_hermite(n):
    """Titik dan bobot Gauss-Hermite n titik (Golub-Welsch)."""
    b = np.sqrt(np.arange(1, n) / 2)
    x, V = np.linalg.eigh(np.diag(b, 1) + np.diag(b, -1))
    return x, np.sqrt(np.pi) * V[0]**2


def gauss_hermite(f, n=20):
    """Menghitung int exp(-x^2) f(x) dx pada seluruh garis real."""
    x, w = titik_bobot_hermite(n)
    return np.sum(w * f(x))


def rata_rata_normal(f, mu=0.0, sigma=1.0, n=20):
    """Nilai harap f(X) untuk X ~ Normal(mu, sigma), dengan x = mu + sqrt(2) sigma t."""
    return gauss_hermite(lambda t: f(mu + np.sqrt(2) * sigma * t), n) / np.sqrt(np.pi)


if __name__ == '__main__':
    print("=== KUADRATUR GAUSS-HERMITE ===")
    print(f"int exp(-x^2) dx        = {gauss_hermite(np.ones_like):.12f} (eksak {np.sqrt(np.pi):.12f})")
    eksak = np.sqrt(np.pi) * np.exp(-0.25)
    for n in (2, 4, 8, 12):
        print(f"int exp(-x^2) cos x dx, n = {n:2d}: galat = {abs(gauss_hermite(np.cos, n) - eksak):.1e}")
    print(f"<X^2> untuk Normal(1, 2) = {rata_rata_normal(lambda x: x**2, 1, 2):.6f} (eksak 5)")
    # Keadaan dasar osilator kuantum: |psi_0|^2 = exp(-x^2)/sqrt(pi), <x^2> = 1/2
    print(f"<x^2> osilator kuantum   = {gauss_hermite(lambda x: x**2) / np.sqrt(np.pi):.6f} (eksak 0.5)")
