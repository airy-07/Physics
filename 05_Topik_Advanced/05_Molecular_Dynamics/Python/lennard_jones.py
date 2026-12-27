"""
Potensial Lennard-Jones.

    V(r) = 4 eps [(sig/r)^12 - (sig/r)^6]
Minimum di r = 2^(1/6) sig dengan V = -eps. Koefisien virial kedua:
    B2(T) = -2 pi int_0^inf (exp(-V/kT) - 1) r^2 dr
menghubungkan potensial dengan penyimpangan gas nyata: P/(rho kT) = 1 + B2 rho + ...
B2 = 0 pada suhu Boyle, T* ~ 3,418.
"""
import numpy as np
import matplotlib.pyplot as plt

ARGON = {"eps_K": 119.8, "sig_nm": 0.3405, "massa_u": 39.948}      # eps/k (K), sigma (nm)


def potensial(r, eps=1.0, sig=1.0):
    """Energi potensial pasangan."""
    s6 = (sig / r)**6
    return 4 * eps * (s6**2 - s6)


def gaya(r, eps=1.0, sig=1.0):
    """Gaya radial -dV/dr; positif berarti tolak-menolak."""
    s6 = (sig / r)**6
    return 24 * eps / r * (2 * s6**2 - s6)


def virial_kedua(T):
    """B2 dalam satuan sig^3 pada suhu tereduksi T* = kT/eps."""
    r = np.linspace(1e-3, 60, 600_001)
    y = np.expm1(-potensial(r) / T) * r**2
    # Ekor r > 60 didekati dengan -V/T = 4/(T r^6), integralnya 4/(3 T 60^3)
    return -2 * np.pi * (np.sum((y[1:] + y[:-1]) / 2) * (r[1] - r[0]) + 4 / (3 * T * 60**3))


def suhu_boyle():
    """Suhu tereduksi tempat B2 = 0 (bagi dua)."""
    a, b = 2.0, 6.0
    for _ in range(40):
        c = (a + b) / 2
        a, b = (c, b) if virial_kedua(c) < 0 else (a, c)
    return (a + b) / 2


if __name__ == '__main__':
    print("=== POTENSIAL LENNARD-JONES ===")
    r0 = 2**(1 / 6)
    print(f"Minimum: r = {r0:.6f} sig, V = {potensial(r0):.6f} eps, gaya = {gaya(r0):.1e}")
    h = 1e-6
    print(f"Cek gaya di r = 1,3: {gaya(1.3):.8f}, beda pusat {-(potensial(1.3 + h) - potensial(1.3 - h)) / (2 * h):.8f}")
    print(f"Argon: jarak kesetimbangan = {r0 * ARGON['sig_nm']:.4f} nm, kedalaman = {ARGON['eps_K'] * 8.617333e-5 * 1000:.2f} meV")
    TB = suhu_boyle()
    print(f"Suhu Boyle = {TB:.3f} eps/k (acuan 3.418), untuk argon {TB * ARGON['eps_K']:.0f} K (percobaan sekitar 411 K)")
    for T in (150, 300, 600):
        B = virial_kedua(T / ARGON["eps_K"]) * ARGON["sig_nm"]**3 * 602.214
        print(f"  B2 argon pada {T} K = {B:7.1f} cm^3/mol")
    r = np.linspace(0.95, 3, 400)
    plt.plot(r, potensial(r), label="V/ε")
    plt.plot(r, gaya(r), "--", label="F σ/ε")
    plt.axhline(0, color="k", lw=0.8)
    plt.ylim(-3, 3)
    plt.xlabel("r/σ")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()
