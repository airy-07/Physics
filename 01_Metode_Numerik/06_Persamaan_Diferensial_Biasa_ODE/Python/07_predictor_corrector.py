"""
Metode Prediktor-Korektor Adams-Bashforth-Moulton orde 4 (multistep).

    prediktor (AB4): y* = y_n + h/24 (55 f_n - 59 f_(n-1) + 37 f_(n-2) - 9 f_(n-3))
    korektor  (AM4): y_(n+1) = y_n + h/24 (9 f* + 19 f_n - 5 f_(n-1) + f_(n-2))
Hanya dua evaluasi f per langkah (RK4 butuh empat) karena nilai lama dipakai ulang.
Tiga langkah pertama dimulai dengan RK4. Selisih korektor dan prediktor memberi
taksiran galat -19/270 (y - y*).
"""
import numpy as np


def adams_bashforth_moulton(f, t0, y0, t_akhir, n):
    """
    Menyelesaikan y' = f(t, y) dengan n langkah (n >= 4).

    Kembalian:
        tuple (t, y, taksiran galat lokal tiap langkah).
    """
    if n < 4:
        raise ValueError("Metode ini membutuhkan minimal 4 langkah.")
    t = np.linspace(t0, t_akhir, n + 1)
    h = (t_akhir - t0) / n
    y = np.zeros((n + 1,) + np.shape(y0))
    y[0] = y0
    F, galat = np.zeros_like(y), np.zeros_like(y)
    F[0] = f(t[0], y[0])
    for i in range(n):
        if i < 3:                                 # pemula RK4
            k1 = F[i]
            k2 = np.asarray(f(t[i] + h / 2, y[i] + h / 2 * k1))
            k3 = np.asarray(f(t[i] + h / 2, y[i] + h / 2 * k2))
            k4 = np.asarray(f(t[i] + h, y[i] + h * k3))
            y[i + 1] = y[i] + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        else:
            p = y[i] + h / 24 * (55 * F[i] - 59 * F[i - 1] + 37 * F[i - 2] - 9 * F[i - 3])
            fp = np.asarray(f(t[i + 1], p))
            y[i + 1] = y[i] + h / 24 * (9 * fp + 19 * F[i] - 5 * F[i - 1] + F[i - 2])
            galat[i + 1] = -19 / 270 * (y[i + 1] - p)
        F[i + 1] = f(t[i + 1], y[i + 1])
    return t, y, galat


if __name__ == '__main__':
    print("=== PREDIKTOR-KOREKTOR ADAMS-BASHFORTH-MOULTON ===")
    print("Pertumbuhan logistik: P' = P (1 - P), P(0) = 0,1")
    eksak = lambda t: 1 / (1 + 9 * np.exp(-t))
    lama = None
    for n in (20, 40, 80, 160, 320):
        t, P, g = adams_bashforth_moulton(lambda t, P: P * (1 - P), 0, 0.1, 10, n)
        e = np.max(np.abs(P - eksak(t)))
        print(f"  n = {n:3d}: galat = {e:.2e}" + (f", rasio = {lama / e:.1f}" if lama else "")
              + f", taksiran galat lokal maks = {np.max(np.abs(g)):.1e}")
        lama = e
    print("Rasio mendekati 16 menunjukkan orde 4.")
