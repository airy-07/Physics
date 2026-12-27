"""
Metode Euler untuk masalah nilai awal y' = f(t, y), y(t0) = y0.

    Euler maju   : y_(n+1) = y_n + h f(t_n, y_n)            (eksplisit)
    Euler mundur : y_(n+1) = y_n + h f(t_(n+1), y_(n+1))    (implisit)
Galat globalnya O(h). Untuk y' = -k y, Euler maju hanya stabil bila h < 2/k,
sedangkan Euler mundur selalu stabil sehingga cocok untuk persamaan kaku (stiff).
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


def euler(f, t0, y0, t_akhir, n):
    """
    Euler maju dengan n langkah.

    Parameter:
        f (callable)      : f(t, y), mengembalikan dy/dt.
        t0, t_akhir       : waktu awal dan akhir.
        y0 (float/ndarray): nilai awal.
    Kembalian:
        tuple (t, y).
    """
    t = np.linspace(t0, t_akhir, n + 1)
    h = (t_akhir - t0) / n
    y = np.zeros((n + 1,) + np.shape(y0))
    y[0] = y0
    for i in range(n):
        y[i + 1] = y[i] + h * np.asarray(f(t[i], y[i]))
    return t, y


def euler_mundur(f, t0, y0, t_akhir, n, tol=1e-12):
    """Euler mundur untuk y skalar; persamaan implisitnya diselesaikan dengan Newton."""
    t = np.linspace(t0, t_akhir, n + 1)
    h = (t_akhir - t0) / n
    y = np.zeros(n + 1)
    y[0] = y0
    for i in range(n):
        z = y[i]
        for _ in range(50):
            d = 1e-7 * max(1.0, abs(z))
            dfdy = (f(t[i + 1], z + d) - f(t[i + 1], z - d)) / (2 * d)
            dz = -(z - y[i] - h * f(t[i + 1], z)) / (1 - h * dfdy)
            z += dz
            if abs(dz) < tol * (1 + abs(z)):
                break
        y[i + 1] = z
    return t, y


if __name__ == '__main__':
    print("=== METODE EULER ===")
    k = tanya("Konstanta peluruhan k (1/s)", 1.0)
    f = lambda t, y: -k * y
    T = 5 / k
    print(f"\nPeluruhan radioaktif N' = -k N, N(0) = 1, sampai t = {T:g} s")
    print("   n    galat Euler maju   galat Euler mundur")
    for n in (10, 20, 40, 80, 160):
        t, y = euler(f, 0, 1.0, T, n)
        _, z = euler_mundur(f, 0, 1.0, T, n)
        eksak = np.exp(-k * t)
        print(f"{n:4d}   {np.max(np.abs(y - eksak)):.4e}         {np.max(np.abs(z - eksak)):.4e}")
    t, y = euler(f, 0, 1.0, T, 2)
    print(f"\nLangkah terlalu besar (h k = 2,5 > 2), Euler maju: {y} -> tidak stabil")
    t, y = euler(f, 0, 1.0, T, 15)
    plt.plot(t, y, "o--", label="Euler maju")
    plt.plot(t, euler_mundur(f, 0, 1.0, T, 15)[1], "s--", label="Euler mundur")
    halus = np.linspace(0, T, 200)
    plt.plot(halus, np.exp(-k * halus), "k", label="Eksak")
    plt.xlabel("t (s)")
    plt.ylabel("N/N₀")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()
