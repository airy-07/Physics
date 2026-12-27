"""
Metode Runge-Kutta Orde 4 (RK4) klasik untuk y' = f(t, y).

    k1 = f(t, y)
    k2 = f(t + h/2, y + h/2 k1)
    k3 = f(t + h/2, y + h/2 k2)
    k4 = f(t + h, y + h k3)
    y_baru = y + h/6 (k1 + 2 k2 + 2 k3 + k4)
Galat globalnya O(h^4) dengan empat evaluasi per langkah. RK4 menjadi pilihan umum
untuk masalah tidak kaku karena akurat dan mudah ditulis.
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


def rk4(f, t0, y0, t_akhir, n, verbose=False):
    """
    Menyelesaikan y' = f(t, y) dengan n langkah RK4.

    Parameter:
        f (callable)       : f(t, y); y boleh skalar atau vektor.
        y0 (float/ndarray) : nilai awal.
    Kembalian:
        tuple (t, y).
    """
    t = np.linspace(t0, t_akhir, n + 1)
    h = (t_akhir - t0) / n
    y = np.zeros((n + 1,) + np.shape(y0))
    y[0] = y0
    for i in range(n):
        k1 = np.asarray(f(t[i], y[i]))
        k2 = np.asarray(f(t[i] + h / 2, y[i] + h / 2 * k1))
        k3 = np.asarray(f(t[i] + h / 2, y[i] + h / 2 * k2))
        k4 = np.asarray(f(t[i] + h, y[i] + h * k3))
        y[i + 1] = y[i] + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        if verbose:
            print(f"  t = {t[i]:.3f}: k1 = {k1:.6f}, k2 = {k2:.6f}, k3 = {k3:.6f}, "
                  f"k4 = {k4:.6f} -> y = {y[i + 1]:.8f}")
    return t, y


if __name__ == '__main__':
    print("=== RUNGE-KUTTA ORDE 4 ===")
    print("Rangkaian RC: V' = (V_s - V)/(RC), V_s = 10 V, RC = 1 s, V(0) = 0")
    f = lambda t, V: 10.0 - V
    rk4(f, 0, 0.0, 2, tanya("Jumlah langkah yang ditampilkan", 4), verbose=True)
    ns = np.array([5, 10, 20, 40, 80, 160])
    galat = []
    for n in ns:
        t, V = rk4(f, 0, 0.0, 5, n)
        galat.append(np.max(np.abs(V - 10 * (1 - np.exp(-t)))))
        print(f"n = {n:3d}: galat = {galat[-1]:.3e} V")
    print(f"Orde terukur = {np.log2(galat[-2] / galat[-1]):.2f}")
    plt.loglog(5 / ns, galat, "o-", label="RK4")
    plt.loglog(5 / ns, galat[0] * (5 / ns)**4, "k--", label="Kemiringan 4")
    plt.xlabel("h (s)")
    plt.ylabel("Galat maksimum (V)")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()
