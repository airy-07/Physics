"""
Turunan Kedua dengan beda pusat.

    f''(x) = [f(x+h) - 2 f(x) + f(x-h)] / h^2 - (h^2/12) f''''(xi)
Rumus ini adalah inti diskretisasi persamaan panas, gelombang, Laplace, dan
Schrodinger. Karena dibagi h^2, galat pembulatannya ~ eps/h^2, sehingga h tidak
boleh terlalu kecil; pilihan optimum sekitar eps^(1/4) ~ 1e-4.
"""
import numpy as np


def turunan_kedua(f, x, h=1e-4):
    """Turunan kedua f di x dengan beda pusat, galat O(h^2)."""
    return (f(x + h) - 2 * f(x) + f(x - h)) / h**2


def turunan_kedua_data(y, h):
    """
    Turunan kedua dari data berjarak sama h (minimal 4 titik).
    Titik tepi memakai rumus satu sisi O(h^2).
    """
    y = np.asarray(y, dtype=float)
    d2 = np.empty_like(y)
    d2[1:-1] = (y[2:] - 2 * y[1:-1] + y[:-2]) / h**2
    d2[0] = (2 * y[0] - 5 * y[1] + 4 * y[2] - y[3]) / h**2
    d2[-1] = (2 * y[-1] - 5 * y[-2] + 4 * y[-3] - y[-4]) / h**2
    return d2


if __name__ == '__main__':
    print("=== TURUNAN KEDUA ===")
    print("f = sin(x) di x = 1, eksak -sin(1) =", -np.sin(1.0))
    for h in (1e-1, 1e-2, 1e-3, 1e-4, 1e-5, 1e-6, 1e-7):
        print(f"  h = {h:.0e}: {turunan_kedua(np.sin, 1.0, h): .10f}  "
              f"galat = {abs(turunan_kedua(np.sin, 1.0, h) + np.sin(1)):.2e}")
    print("\nPercepatan dari data posisi gerak harmonik x = cos(2t), a = -4 cos(2t):")
    t = np.linspace(0, 1, 11)
    a = turunan_kedua_data(np.cos(2 * t), t[1] - t[0])
    print("  galat maksimum =", f"{np.max(np.abs(a + 4 * np.cos(2 * t))):.3f} m/s^2")
