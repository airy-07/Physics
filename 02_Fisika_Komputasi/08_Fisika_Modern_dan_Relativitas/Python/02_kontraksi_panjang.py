"""
Kontraksi Panjang dan Transformasi Lorentz.

    L = L0 / gamma     (hanya pada arah gerak)
    x' = gamma (x - v t) ,   t' = gamma (t - v x/c^2)
Interval s^2 = (ct)^2 - x^2 sama bagi semua pengamat inersia. Dua kejadian yang
serentak bagi satu pengamat umumnya tidak serentak bagi pengamat lain.
Penjumlahan kecepatan: w = (u + v)/(1 + u v/c^2).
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


def lorentz(ct, x, beta):
    """Transformasi Lorentz (ct, x) ke kerangka berkecepatan beta = v/c."""
    g = 1 / np.sqrt(1 - beta**2)
    return g * (ct - beta * x), g * (x - beta * ct)


def panjang_teramati(L0, beta):
    """Panjang benda bergerak bila panjang diamnya L0."""
    return L0 * np.sqrt(1 - beta**2)


def jumlah_kecepatan(u, v):
    """Penjumlahan kecepatan relativistik, dalam satuan c."""
    return (u + v) / (1 + u * v)


if __name__ == '__main__':
    print("=== KONTRAKSI PANJANG ===")
    beta, L0 = tanya("Laju (v/c)", 0.6), tanya("Panjang diam (m)", 100.0)
    print(f"Panjang teramati = {panjang_teramati(L0, beta):.3f} m")
    # Kedua ujung diukur serentak (ct = 0) di kerangka pengamat, lalu dibawa ke kerangka benda
    _, x1 = lorentz(0, 0, beta)
    ct2, x2 = lorentz(0, panjang_teramati(L0, beta), beta)
    print(f"Dari transformasi Lorentz: panjang diam = {x2 - x1:.3f} m; di kerangka benda kedua "
          f"pengukuran berselisih {abs(ct2) / 299792458 * 1e9:.1f} ns")
    ct, x = 5.0, 3.0
    a, b = lorentz(ct, x, beta)
    print(f"Interval s^2: {ct**2 - x**2:.6f} -> {a**2 - b**2:.6f} (tetap)")
    print(f"0,8c + 0,8c = {jumlah_kecepatan(0.8, 0.8):.5f}c")
    s = np.linspace(-4, 4, 2)
    plt.plot(s, s, "y--", label="Cahaya")
    plt.plot(s, -s, "y--")
    plt.plot(beta * s, s, "r", label="Sumbu ct'")
    plt.plot(s, beta * s, "b", label="Sumbu x'")
    plt.axhline(0, color="k", lw=0.8)
    plt.axvline(0, color="k", lw=0.8)
    plt.gca().set_aspect("equal")
    plt.xlabel("x")
    plt.ylabel("ct")
    plt.title("Diagram Minkowski")
    plt.legend()
    plt.show()
