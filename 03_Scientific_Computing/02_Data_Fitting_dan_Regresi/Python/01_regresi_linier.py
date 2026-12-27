"""
Regresi Linier y = m x + c beserta ketidakpastiannya.

    m = sum (x - x_r)(y - y_r) / Sxx ,   c = y_r - m x_r ,   Sxx = sum (x - x_r)^2
    s^2 = sum r_i^2/(n - 2) ,  s_m = s/sqrt(Sxx) ,  s_c = s sqrt(1/n + x_r^2/Sxx)
R^2 dekat 1 tidak membuktikan model linier benar; selalu periksa plot sisa (residual).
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


def regresi_linier(x, y):
    """
    Regresi kuadrat terkecil tanpa bobot.

    Kembalian:
        dict berisi m, c, galat baku sm dan sc, serta R2.
    """
    x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    n = len(x)
    if n < 3 or len(y) != n:
        raise ValueError("Dibutuhkan minimal 3 pasang data.")
    Sxx = np.sum((x - x.mean())**2)
    m = np.sum((x - x.mean()) * (y - y.mean())) / Sxx
    c = y.mean() - m * x.mean()
    sisa = y - m * x - c
    s2 = np.sum(sisa**2) / (n - 2)
    return {"m": m, "c": c, "sm": np.sqrt(s2 / Sxx), "sc": np.sqrt(s2 * (1 / n + x.mean()**2 / Sxx)),
            "R2": 1 - np.sum(sisa**2) / np.sum((y - y.mean())**2)}


if __name__ == '__main__':
    print("=== REGRESI LINIER: HUKUM OHM ===")
    bawaan_x, bawaan_y = "0.1 0.2 0.3 0.4 0.5 0.6", "1.02 1.98 3.05 3.96 5.03 5.97"
    I = np.array([float(v) for v in tanya("Arus (A)", bawaan_x).split()])
    V = np.array([float(v) for v in tanya("Tegangan (V)", bawaan_y).split()])
    h = regresi_linier(I, V)
    print(f"R = {h['m']:.4f} +/- {h['sm']:.4f} ohm, c = {h['c']:.4f} +/- {h['sc']:.4f} V, R^2 = {h['R2']:.6f}")
    p, kov = np.polyfit(I, V, 1, cov=True)
    print(f"NumPy polyfit: m = {p[0]:.4f} +/- {np.sqrt(kov[0, 0]):.4f}, c = {p[1]:.4f} +/- {np.sqrt(kov[1, 1]):.4f}")
    fig, ax = plt.subplots(2, 1, sharex=True, height_ratios=[3, 1], layout="constrained")
    ax[0].plot(I, V, "o", label="Data")
    ax[0].plot(I, h["m"] * I + h["c"], label=f"V = {h['m']:.2f} I + {h['c']:.2f}")
    ax[0].set_ylabel("V (V)")
    ax[0].legend()
    ax[1].stem(I, V - h["m"] * I - h["c"])
    ax[1].set(xlabel="I (A)", ylabel="Sisa (V)")
    plt.show()
