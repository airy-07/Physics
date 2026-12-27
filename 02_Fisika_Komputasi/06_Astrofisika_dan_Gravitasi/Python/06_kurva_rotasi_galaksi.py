"""
Kurva Rotasi Galaksi dan Materi Gelap.

    v(r) = sqrt(G M(<r)/r)
Komponen model:
    tonjolan (Plummer)       : v^2 = G M r^2/(r^2 + b^2)^(3/2)
    piringan eksponensial    : v^2 = 4 pi G S0 Rd y^2 [I0 K0 - I1 K1](y) ,  y = r/(2 Rd)
    halo pseudo-isotermal    : v^2 = 4 pi G rho0 rc^2 [1 - (rc/r) arctan(r/rc)]
Bintang saja memberi v ~ 1/sqrt(r) di tepi, padahal pengamatan menunjukkan kurva datar.
Selisihnya dijelaskan dengan halo materi gelap. Satuan: kpc, km/s, massa Matahari.
"""
import numpy as np
import matplotlib.pyplot as plt
from scipy.special import iv, kv

G = 4.30091e-6              # kpc (km/s)^2 / massa Matahari


def v2_tonjolan(r, M, b):
    """Kuadrat kecepatan (km/s)^2 dari tonjolan bermassa M dengan skala b (kpc)."""
    return G * M * r**2 / (r**2 + b**2)**1.5


def v2_piringan(r, M, Rd):
    """Kuadrat kecepatan dari piringan eksponensial bermassa total M dengan skala Rd (kpc)."""
    y = r / (2 * Rd)
    return 2 * G * M / Rd * y**2 * (iv(0, y) * kv(0, y) - iv(1, y) * kv(1, y))


def v2_halo(r, rho0, rc):
    """Kuadrat kecepatan dari halo pseudo-isotermal, rho0 dalam massa Matahari/kpc^3."""
    return 4 * np.pi * G * rho0 * rc**2 * (1 - rc / r * np.arctan(r / rc))


if __name__ == '__main__':
    print("=== KURVA ROTASI GALAKSI ===")
    print("Model mirip Bima Sakti: tonjolan 1e10, piringan 5e10 massa Matahari (Rd = 3 kpc), halo")
    r = np.linspace(0.1, 30, 300)
    b, p, h = v2_tonjolan(r, 1e10, 0.5), v2_piringan(r, 5e10, 3.0), v2_halo(r, 1.6e7, 5.0)
    total, bintang = np.sqrt(b + p + h), np.sqrt(b + p)
    print("  r (kpc)   v bintang   v total   bagian materi gelap di dalam r")
    for s in (3, 8, 15, 30):
        i = np.argmin(np.abs(r - s))
        print(f"  {s:5d}     {bintang[i]:7.1f}    {total[i]:7.1f}    {100 * h[i] / total[i]**2:.0f} %")
    print(f"Kepler di tepi: v bintang(30)/v bintang(20) = {bintang[-1] / np.interp(20, r, bintang):.3f}, "
          f"1/sqrt(r) murni = {np.sqrt(20 / 30):.3f}")
    for nama, v2 in (("Tonjolan", b), ("Piringan", p), ("Halo", h)):
        plt.plot(r, np.sqrt(v2), "--", label=nama)
    plt.plot(r, total, "k", lw=2, label="Total")
    plt.xlabel("r (kpc)")
    plt.ylabel("v (km/s)")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()
