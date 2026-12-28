"""
Spline Kubik Natural.

Antara dua titik data dipasang polinomial derajat 3 sehingga fungsi, turunan
pertama, dan turunan kedua sambung mulus. Dengan M_i = S''(x_i) dan h_i jarak
antartitik, kemulusan menghasilkan SPL tridiagonal
    h_(i-1) M_(i-1) + 2 (h_(i-1) + h_i) M_i + h_i M_(i+1)
        = 6 [ (y_(i+1) - y_i)/h_i - (y_i - y_(i-1))/h_(i-1) ],
dengan syarat batas natural M_0 = M_n = 0. Sistem ini diselesaikan O(n) dengan
algoritma Thomas.
"""
import numpy as np
import matplotlib.pyplot as plt


def thomas(a, b, c, d):
    """Menyelesaikan SPL tridiagonal: a diagonal bawah, b utama, c atas, d ruas kanan."""
    b, d = np.array(b, dtype=float), np.array(d, dtype=float)
    n = len(b)
    for i in range(1, n):
        m = a[i - 1] / b[i - 1]
        b[i] -= m * c[i - 1]
        d[i] -= m * d[i - 1]
    x = np.zeros(n)
    x[-1] = d[-1] / b[-1]
    for i in range(n - 2, -1, -1):
        x[i] = (d[i] - c[i] * x[i + 1]) / b[i]
    return x


def spline_kubik(x_data, y_data):
    """
    Membuat fungsi spline kubik natural S(x) dari minimal 3 titik (x naik ketat).

    Kembalian:
        callable S(x) yang menerima skalar atau array di dalam rentang data.
    """
    xd, yd = np.asarray(x_data, dtype=float), np.asarray(y_data, dtype=float)
    h = np.diff(xd)
    if len(xd) < 3 or np.any(h <= 0):
        raise ValueError("Butuh minimal 3 titik dengan x naik ketat.")
    M = np.zeros(len(xd))
    kemiringan = np.diff(yd) / h
    M[1:-1] = thomas(h[1:-1], 2 * (h[:-1] + h[1:]), h[1:-1], 6 * np.diff(kemiringan))

    def S(x):
        x = np.asarray(x, dtype=float)
        if np.any(x < xd[0]) or np.any(x > xd[-1]):
            raise ValueError("x di luar rentang data.")
        i = np.clip(np.searchsorted(xd, x, side="right") - 1, 0, len(h) - 1)
        kiri, kanan = x - xd[i], xd[i + 1] - x
        return ((M[i] * kanan**3 + M[i + 1] * kiri**3) / (6 * h[i])
                + (yd[i] / h[i] - M[i] * h[i] / 6) * kanan
                + (yd[i + 1] / h[i] - M[i + 1] * h[i] / 6) * kiri)
    return S


if __name__ == '__main__':
    print("=== SPLINE KUBIK NATURAL ===")
    f = lambda x: 1 / (1 + 25 * x**2)
    xs = np.linspace(-1, 1, 1000)
    print("Galat maksimum untuk fungsi Runge 1/(1+25x^2):")
    for n in (6, 11, 21, 41):
        xd = np.linspace(-1, 1, n)
        print(f"  {n:3d} titik: {np.max(np.abs(spline_kubik(xd, f(xd))(xs) - f(xs))):.3e}")
    xd = np.linspace(-1, 1, 11)
    plt.plot(xs, f(xs), "k", label="Fungsi asli")
    plt.plot(xs, spline_kubik(xd, f(xd))(xs), "--", label="Spline kubik")
    plt.plot(xd, f(xd), "o", label="Data")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()
