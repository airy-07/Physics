"""
Beda Mundur (Backward Difference) untuk turunan pertama.

    f'(x) = [f(x) - f(x-h)] / h + (h/2) f''(xi)            , galat O(h)
    f'(x) = [3 f(x) - 4 f(x-h) + f(x-2h)] / (2h)           , galat O(h^2)
Dipakai di tepi kanan data, pada data real-time (hanya nilai lampau yang ada),
dan menjadi dasar metode implisit seperti Euler mundur.
"""
import numpy as np


def beda_mundur(f, x, h=1e-8):
    """Turunan pertama f di x dengan beda mundur dua titik, galat O(h)."""
    return (f(x) - f(x - h)) / h


def beda_mundur_3titik(f, x, h=1e-5):
    """Turunan pertama f di x dengan beda mundur tiga titik, galat O(h^2)."""
    return (3 * f(x) - 4 * f(x - h) + f(x - 2 * h)) / (2 * h)


def kecepatan_dari_posisi(t, s):
    """
    Kecepatan terkini dari data posisi berjarak waktu sama, hanya memakai data lampau.

    Kembalian: array kecepatan dengan dua elemen pertama memakai rumus orde lebih rendah.
    """
    t, s = np.asarray(t, dtype=float), np.asarray(s, dtype=float)
    h = t[1] - t[0]
    if len(t) < 3 or not np.allclose(np.diff(t), h):
        raise ValueError("Butuh minimal 3 data dengan selang waktu sama.")
    v = np.empty_like(s)
    v[2:] = (3 * s[2:] - 4 * s[1:-1] + s[:-2]) / (2 * h)
    v[1] = (s[1] - s[0]) / h
    v[0] = np.nan  # belum ada data lampau
    return v


if __name__ == '__main__':
    print("=== BEDA MUNDUR ===")
    print("Turunan sin(x) di x = 1, nilai eksak cos(1) =", np.cos(1.0))
    for h in (1e-1, 1e-2, 1e-3):
        print(f"  h = {h:.0e}: galat 2 titik = {abs(beda_mundur(np.sin, 1.0, h) - np.cos(1)):.3e}, "
              f"3 titik = {abs(beda_mundur_3titik(np.sin, 1.0, h) - np.cos(1)):.3e}")
    print("\nKecepatan jatuh bebas dari sensor posisi (s = 1/2 g t^2, g = 9,8):")
    t = np.arange(0, 0.6, 0.1)
    for ti, vi in zip(t, kecepatan_dari_posisi(t, 0.5 * 9.8 * t**2)):
        print(f"  t = {ti:.1f} s: v = {vi:.3f} m/s (eksak {9.8 * ti:.3f})")
