"""
Hukum Gauss: fluks listrik menembus permukaan tertutup.

    Phi = oint E . dA = Q_dalam / eps0
Diuji secara numerik dengan mengintegralkan medan muatan titik pada permukaan bola:
fluks tidak bergantung pada letak muatan selama masih di dalam, dan nol bila di luar.
Akibatnya, untuk bola pejal bermuatan seragam:
    r < R : E = k Q r / R^3 ,   r > R : E = k Q / r^2
"""
import numpy as np
import matplotlib.pyplot as plt

EPS0 = 8.8541878128e-12
K_COULOMB = 1 / (4 * np.pi * EPS0)


def fluks_bola(muatan, R, n=64):
    """
    Fluks listrik (N m^2/C) menembus bola berjari-jari R berpusat di titik asal.

    Parameter:
        muatan (list) : [(q, (x, y, z)), ...].
        n (int)       : jumlah titik kuadratur; cos(theta) memakai Gauss-Legendre.
    """
    u, w = np.polynomial.legendre.leggauss(n)
    phi = np.arange(2 * n) * np.pi / n
    U, P = np.meshgrid(u, phi, indexing="ij")
    s = np.sqrt(1 - U**2)
    normal = np.stack([s * np.cos(P), s * np.sin(P), U], axis=-1)
    total = 0.0
    for q, posisi in muatan:
        d = R * normal - np.asarray(posisi, dtype=float)
        En = K_COULOMB * q * np.sum(d * normal, axis=-1) / np.linalg.norm(d, axis=-1)**3
        total += R**2 * np.sum(w[:, None] * En) * np.pi / n
    return total


def medan_bola_pejal(r, Q, R):
    """Medan radial (N/C) bola pejal bermuatan seragam Q berjari-jari R."""
    r = np.asarray(r, dtype=float)
    return np.where(r < R, K_COULOMB * Q * r / R**3, K_COULOMB * Q / np.maximum(r, R)**2)


if __name__ == '__main__':
    print("=== HUKUM GAUSS ===")
    q = 1e-9
    print(f"Q/eps0 = {q / EPS0:.6f} N m^2/C")
    for nama, posisi in (("di pusat", (0, 0, 0)), ("di dalam, r = 0,5 R", (0.3, 0.4, 0)), ("di luar, r = 1,5 R", (0, 0, 1.5))):
        print(f"  Muatan {nama:20s}: fluks = {fluks_bola([(q, posisi)], 1.0):.6f}")
    r = np.linspace(0, 0.3, 300)
    plt.plot(r, medan_bola_pejal(r, q, 0.1))
    plt.axvline(0.1, color="gray", ls=":")
    plt.xlabel("r (m)")
    plt.ylabel("E (N/C)")
    plt.title("Medan bola pejal bermuatan 1 nC, R = 10 cm")
    plt.grid(alpha=0.3)
    plt.show()
