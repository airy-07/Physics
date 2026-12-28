"""
Hukum Biot-Savart untuk kawat berbentuk sembarang.

    dB = mu0 I / (4 pi) * dl x R / |R|^3
Kawat dipecah menjadi segmen lurus pendek dan kontribusinya dijumlahkan. Pembanding:
    pusat dan sumbu lingkaran : B = mu0 I R^2 / [2 (R^2 + z^2)^(3/2)]
    kumparan Helmholtz        : B = (4/5)^(3/2) mu0 N I / R  di tengah
"""
import numpy as np
import matplotlib.pyplot as plt

MU0 = 1.25663706212e-6


def biot_savart(jalur, I, titik):
    """
    Medan magnet (T) dari kawat berarus.

    Parameter:
        jalur (ndarray N x 3) : titik-titik berurutan di sepanjang kawat (m).
        I (float)             : arus (A).
        titik (ndarray M x 3) : titik pengamatan (m).
    Kembalian:
        ndarray M x 3.
    """
    jalur, titik = np.asarray(jalur, dtype=float), np.atleast_2d(np.asarray(titik, dtype=float))
    dl = np.diff(jalur, axis=0)
    tengah = (jalur[1:] + jalur[:-1]) / 2
    R = titik[:, None, :] - tengah[None, :, :]
    return MU0 * I / (4 * np.pi) * np.sum(
        np.cross(dl[None, :, :], R) / np.linalg.norm(R, axis=2)[:, :, None]**3, axis=1)


def lingkaran(R, z=0.0, n=400):
    """Titik-titik lingkaran berjari-jari R pada ketinggian z."""
    s = np.linspace(0, 2 * np.pi, n + 1)
    return np.column_stack([R * np.cos(s), R * np.sin(s), np.full_like(s, z)])


def solenoida(R, L, N, n_per_lilitan=60):
    """Kawat heliks: jari-jari R, panjang L, dan N lilitan, berpusat di titik asal."""
    s = np.linspace(0, 2 * np.pi * N, N * n_per_lilitan + 1)
    return np.column_stack([R * np.cos(s), R * np.sin(s), L * (s / s[-1] - 0.5)])


if __name__ == '__main__':
    print("=== HUKUM BIOT-SAVART ===")
    I, R = 1.0, 0.1
    z = np.array([0, 0.05, 0.1, 0.2])
    B = biot_savart(lingkaran(R), I, np.column_stack([0 * z, 0 * z, z]))[:, 2]
    eksak = MU0 * I * R**2 / (2 * (R**2 + z**2)**1.5)
    for zi, b, e in zip(z, B, eksak):
        print(f"  Lingkaran, z = {zi:.2f} m: B = {b * 1e6:.5f} uT (eksak {e * 1e6:.5f})")
    helm = sum(biot_savart(lingkaran(R, s * R / 2), I, [0, 0, 0])[0, 2] for s in (-1, 1))
    print(f"  Helmholtz di tengah: {helm * 1e6:.5f} uT (eksak {0.8**1.5 * MU0 * I / R * 1e6:.5f})")
    L, N = 0.5, 100
    b = biot_savart(solenoida(0.02, L, N), I, [0, 0, 0])[0, 2]
    print(f"  Solenoida di tengah: {b * 1e6:.3f} uT "
          f"(rumus panjang terbatas {MU0 * N * I / np.sqrt(L**2 + 4 * 0.02**2) * 1e6:.3f})")
    zz = np.linspace(-0.2, 0.2, 201)
    sumbu = np.column_stack([0 * zz, 0 * zz, zz])
    satu = [biot_savart(lingkaran(R, s * R / 2), I, sumbu)[:, 2] * 1e6 for s in (-1, 1)]
    plt.plot(zz, satu[0], "--", label="Kumparan 1")
    plt.plot(zz, satu[1], "--", label="Kumparan 2")
    plt.plot(zz, satu[0] + satu[1], "k", label="Helmholtz (jumlah)")
    plt.xlabel("z (m)")
    plt.ylabel("B (µT)")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()
