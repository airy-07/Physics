"""
Partikel dalam Kotak 1D (sumur potensial tak hingga).

    psi_n(x) = sqrt(2/L) sin(n pi x/L) ,   E_n = n^2 pi^2 hbar^2 / (2 m L^2)
    <x> = L/2 ,   <p> = 0 ,   dx dp = hbar/2 sqrt(n^2 pi^2/3 - 2) >= hbar/2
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

HBAR = 1.054571817e-34
H = 6.62607015e-34
C = 299792458.0
M_E = 9.1093837015e-31
EV = 1.602176634e-19


def energi(n, L, m=M_E):
    """Energi tingkat ke-n (J) untuk kotak selebar L (m)."""
    return (n * np.pi * HBAR / L)**2 / (2 * m)


def psi(n, x, L):
    """Fungsi gelombang ternormalisasi (m^-1/2)."""
    return np.sqrt(2 / L) * np.sin(n * np.pi * x / L)


def ketidakpastian(n, L):
    """Ketidakpastian posisi (m) dan momentum (kg m/s) keadaan ke-n."""
    return L * np.sqrt(1 / 12 - 1 / (2 * n**2 * np.pi**2)), n * np.pi * HBAR / L


if __name__ == '__main__':
    print("=== PARTIKEL DALAM KOTAK 1D ===")
    L = tanya("Lebar kotak (nm)", 1.0) * 1e-9
    x = np.linspace(0, L, 2001)
    dx = x[1]
    for n in range(1, 5):
        sx, sp = ketidakpastian(n, L)
        p2 = psi(n, x, L)**2
        x_num = np.sqrt(np.sum(x**2 * p2) * dx - (np.sum(x * p2) * dx)**2)
        print(f"  n = {n}: E = {energi(n, L) / EV:.4f} eV, dx dp = {sx * sp / HBAR:.4f} hbar, "
              f"dx numerik/teori = {x_num / sx:.6f}")
    dE = energi(2, L) - energi(1, L)
    print(f"Foton transisi 2 -> 1: {H * C / dE * 1e9:.1f} nm")
    print("Peluang di sepertiga tengah: " + ", ".join(
        f"n={n}: {np.sum(psi(n, x, L)[(x > L / 3) & (x < 2 * L / 3)]**2) * dx:.3f}" for n in (1, 2, 3, 20)) + " (klasik 0.333)")
    for n in range(1, 5):
        E = energi(n, L) / EV
        plt.axhline(E, color="gray", lw=0.5)
        plt.plot(x * 1e9, E + 0.6 * psi(n, x, L) / np.sqrt(2 / L) * energi(1, L) / EV, label=f"n = {n}")
    plt.xlabel("x (nm)")
    plt.ylabel("Energi (eV)")
    plt.legend()
    plt.show()
