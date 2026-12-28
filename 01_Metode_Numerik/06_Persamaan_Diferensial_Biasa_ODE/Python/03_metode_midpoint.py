"""
Metode Titik Tengah (Midpoint) untuk y' = f(t, y).

    k1 = f(t_n, y_n)
    y_(n+1) = y_n + h f(t_n + h/2, y_n + h/2 k1)
Kemiringan di tengah langkah mewakili seluruh langkah. Galat globalnya O(h^2)
dengan dua evaluasi fungsi per langkah.
"""
import numpy as np


def midpoint(f, t0, y0, t_akhir, n):
    """Menyelesaikan y' = f(t, y) dengan n langkah; mengembalikan (t, y)."""
    t = np.linspace(t0, t_akhir, n + 1)
    h = (t_akhir - t0) / n
    y = np.zeros((n + 1,) + np.shape(y0))
    y[0] = y0
    for i in range(n):
        k1 = np.asarray(f(t[i], y[i]))
        y[i + 1] = y[i] + h * np.asarray(f(t[i] + h / 2, y[i] + h / 2 * k1))
    return t, y


if __name__ == '__main__':
    print("=== METODE TITIK TENGAH ===")
    print("Jatuh dengan hambatan udara kuadratik: v' = g - (c/m) v^2")
    g, c_m = 9.81, 0.004
    vt = np.sqrt(g / c_m)
    eksak = lambda t: vt * np.tanh(np.sqrt(g * c_m) * t)
    lama = None
    for n in (10, 20, 40, 80, 160):
        t, v = midpoint(lambda t, v: g - c_m * v**2, 0, 0.0, 20, n)
        e = np.max(np.abs(v - eksak(t)))
        print(f"  n = {n:3d}: galat = {e:.3e} m/s" + (f", rasio = {lama / e:.2f}" if lama else ""))
        lama = e
    print(f"Kecepatan terminal = {vt:.2f} m/s, v(20 s) = {v[-1]:.2f} m/s")
