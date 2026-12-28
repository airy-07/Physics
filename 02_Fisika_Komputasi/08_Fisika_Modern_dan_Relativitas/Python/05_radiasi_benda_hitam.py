"""
Radiasi Benda Hitam: hukum Planck, Rayleigh-Jeans, Wien, dan Stefan-Boltzmann.

    Planck         : B(lam, T) = 2 h c^2/lam^5 / [exp(hc/(lam k T)) - 1]
    Rayleigh-Jeans : B = 2 c k T/lam^4   (gagal di ultraungu, "bencana ultraungu")
    Wien           : lam_maks T = 2,898e-3 m K
    Stefan-Boltzmann: M = sigma T^4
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

H, C, KB = 6.62607015e-34, 299792458.0, 1.380649e-23
SIGMA = 5.670374419e-8
WIEN_B = 2.897771955e-3


def planck(lam, T):
    """Radiansi spektral (W/m^2/sr/m) pada panjang gelombang lam (m) dan suhu T (K)."""
    with np.errstate(over="ignore"):
        return 2 * H * C**2 / lam**5 / np.expm1(H * C / (lam * KB * T))


def rayleigh_jeans(lam, T):
    """Pendekatan klasik untuk panjang gelombang besar."""
    return 2 * C * KB * T / lam**4


def bagian_pita(lam1, lam2, T, n=20_000):
    """Bagian energi yang dipancarkan antara lam1 dan lam2 (m)."""
    u = np.linspace(np.log(lam1), np.log(lam2), n)
    y = planck(np.exp(u), T) * np.exp(u)
    return np.pi * np.sum((y[1:] + y[:-1]) / 2) * (u[1] - u[0]) / (SIGMA * T**4)


if __name__ == '__main__':
    print("=== RADIASI BENDA HITAM ===")
    T = tanya("Suhu (K)", 5778.0)
    lam = np.logspace(-8, -3, 200_000)
    print(f"Puncak = {lam[np.argmax(planck(lam, T))] * 1e9:.2f} nm, hukum Wien = {WIEN_B / T * 1e9:.2f} nm")
    print(f"Integral Planck / sigma T^4 = {bagian_pita(1e-9, 1e-1, T, 200_000):.8f}")
    for nama, t in (("Matahari", 5778), ("Lampu pijar", 2800), ("Tubuh manusia", 310)):
        print(f"  {nama:13s} {t:4d} K: puncak {WIEN_B / t * 1e6:6.2f} um, cahaya tampak {100 * bagian_pita(380e-9, 750e-9, t):.3g} %")
    s = np.linspace(100e-9, 3000e-9, 1000)
    for t in (4000, 5000, 5778):
        plt.plot(s * 1e9, planck(s, t) * 1e-13, label=f"{t} K")
    plt.plot(s * 1e9, rayleigh_jeans(s, 5778) * 1e-13, "k--", label="Rayleigh-Jeans 5778 K")
    plt.ylim(0, 3)
    plt.xlabel("λ (nm)")
    plt.ylabel("B (10¹³ W/m²/sr/m)")
    plt.legend()
    plt.show()
