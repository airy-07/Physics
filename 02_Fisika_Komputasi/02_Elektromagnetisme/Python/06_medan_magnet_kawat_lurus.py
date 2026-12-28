"""
Medan Magnet Kawat Lurus Berarus.

    kawat tak hingga  : B = mu0 I / (2 pi r)
    kawat panjang L   : B = mu0 I / (4 pi r) * L / sqrt(r^2 + (L/2)^2)   (di garis tengah)
    di dalam kawat    : B = mu0 I r / (2 pi a^2)  untuk r < a
Arah medan mengikuti kaidah tangan kanan. Gaya antara dua kawat sejajar per meter:
    F/L = mu0 I1 I2 / (2 pi d)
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

MU0 = 1.25663706212e-6


def medan_kawat(I, r, a=0.0):
    """Medan (T) kawat panjang berarus I (A) pada jarak r (m); a adalah jari-jari kawat."""
    r = np.asarray(r, dtype=float)
    return MU0 * I / (2 * np.pi) * (np.where(r < a, r / a**2, 1 / np.maximum(r, a)) if a else 1 / r)


def medan_kawat_terbatas(I, r, L):
    """Medan (T) di garis tengah kawat sepanjang L pada jarak r."""
    return MU0 * I / (4 * np.pi * r) * L / np.sqrt(r**2 + L**2 / 4)


def medan_banyak_kawat(kawat, X, Y):
    """Medan (Bx, By) dari kawat tegak lurus bidang; kawat = [(I, x, y), ...]."""
    Bx, By = 0.0, 0.0
    for I, x0, y0 in kawat:
        r2 = (X - x0)**2 + (Y - y0)**2
        Bx = Bx - MU0 * I / (2 * np.pi) * (Y - y0) / r2
        By = By + MU0 * I / (2 * np.pi) * (X - x0) / r2
    return Bx, By


if __name__ == '__main__':
    print("=== MEDAN MAGNET KAWAT LURUS ===")
    I = tanya("Arus (A)", 10.0)
    for r in (0.01, 0.05, 0.1):
        print(f"  r = {100 * r:4.0f} cm: B = {medan_kawat(I, r) * 1e6:7.2f} uT, "
              f"kawat 1 m = {medan_kawat_terbatas(I, r, 1.0) * 1e6:7.2f} uT (medan Bumi ~ 50 uT)")
    print(f"Gaya antara dua kawat {I:g} A berjarak 1 cm = {MU0 * I**2 / (2 * np.pi * 0.01) * 1000:.3f} mN/m")
    # Hukum Ampere: sirkulasi B pada lintasan persegi harus mu0 I
    s = (np.arange(4000) + 0.5) / 2000 - 1
    Bx1, By1 = medan_banyak_kawat([(I, 0.3, 0.2)], 1.0, s)
    Bx2, By2 = medan_banyak_kawat([(I, 0.3, 0.2)], -1.0, s)
    Bx3, _ = medan_banyak_kawat([(I, 0.3, 0.2)], s, 1.0)
    Bx4, _ = medan_banyak_kawat([(I, 0.3, 0.2)], s, -1.0)
    print(f"Hukum Ampere: sirkulasi / (mu0 I) = {2 * (By1 - By2 - Bx3 + Bx4).mean() / (MU0 * I):.8f}")
    X, Y = np.meshgrid(np.linspace(-0.1, 0.1, 100), np.linspace(-0.1, 0.1, 100))
    Bx, By = medan_banyak_kawat([(I, -0.03, 0), (-I, 0.03, 0)], X, Y)
    plt.streamplot(X, Y, Bx, By, color=np.log10(np.hypot(Bx, By)), cmap="plasma")
    plt.title("Dua kawat dengan arus berlawanan")
    plt.gca().set_aspect("equal")
    plt.xlabel("x (m)")
    plt.ylabel("y (m)")
    plt.show()
