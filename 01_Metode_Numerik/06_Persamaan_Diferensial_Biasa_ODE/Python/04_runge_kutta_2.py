"""
Keluarga Metode Runge-Kutta Orde 2 (RK2).

    k1 = f(t_n, y_n)
    k2 = f(t_n + alpha h, y_n + alpha h k1)
    y_(n+1) = y_n + h [ (1 - 1/(2 alpha)) k1 + 1/(2 alpha) k2 ]
Semua alpha != 0 memberi orde 2:
    alpha = 1/2 : titik tengah
    alpha = 2/3 : Ralston (batas galat pemotongan terkecil)
    alpha = 1   : Heun
"""
import numpy as np


def rk2(f, t0, y0, t_akhir, n, alpha=2 / 3):
    """Menyelesaikan y' = f(t, y) dengan RK2 berparameter alpha; mengembalikan (t, y)."""
    if alpha == 0:
        raise ValueError("alpha tidak boleh nol.")
    t = np.linspace(t0, t_akhir, n + 1)
    h = (t_akhir - t0) / n
    b2 = 1 / (2 * alpha)
    y = np.zeros((n + 1,) + np.shape(y0))
    y[0] = y0
    for i in range(n):
        k1 = np.asarray(f(t[i], y[i]))
        k2 = np.asarray(f(t[i] + alpha * h, y[i] + alpha * h * k1))
        y[i + 1] = y[i] + h * ((1 - b2) * k1 + b2 * k2)
    return t, y


if __name__ == '__main__':
    print("=== RUNGE-KUTTA ORDE 2 ===")
    print("Contoh: y' = y - t^2 + 1, y(0) = 0,5; eksak y = (t+1)^2 - e^t/2, galat di t = 2")
    f = lambda t, y: y - t**2 + 1
    eksak = 9 - 0.5 * np.exp(2)
    print("   n    titik tengah     Ralston          Heun")
    for n in (10, 20, 40, 80):
        galat = [abs(rk2(f, 0, 0.5, 2, n, a)[1][-1] - eksak) for a in (0.5, 2 / 3, 1.0)]
        print(f"{n:4d}   " + "   ".join(f"{g:.4e}   " for g in galat))
