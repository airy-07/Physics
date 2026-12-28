"""
Potensial Listrik muatan titik dan hubungannya dengan medan.

    V(r) = sum_i k q_i / |r - r_i| ,   E = -grad V
Energi susunan muatan: U = sum_{i<j} k q_i q_j / r_ij. Kerja untuk memindahkan muatan
q dari A ke B: W = q (V_B - V_A).
"""
import numpy as np
import matplotlib.pyplot as plt

K_COULOMB = 8.9875517923e9


def potensial(muatan, X, Y):
    """Potensial (V) di (X, Y); muatan = [(q dalam C, x, y dalam m), ...]."""
    return sum(K_COULOMB * q / np.hypot(X - x0, Y - y0) for q, x0, y0 in muatan)


def energi_susunan(muatan):
    """Energi potensial (J) untuk menyusun muatan dari jarak tak hingga."""
    return sum(K_COULOMB * a[0] * b[0] / np.hypot(a[1] - b[1], a[2] - b[2])
               for i, a in enumerate(muatan) for b in muatan[i + 1:])


if __name__ == '__main__':
    print("=== POTENSIAL LISTRIK ===")
    muatan = [(2e-9, -0.05, 0.0), (-1e-9, 0.05, 0.0)]
    P = (0.02, 0.06)
    print(f"V di {P} = {potensial(muatan, *P):.3f} V")
    h = 1e-6
    Ex = -(potensial(muatan, P[0] + h, P[1]) - potensial(muatan, P[0] - h, P[1])) / (2 * h)
    langsung = sum(K_COULOMB * q * (P[0] - x) / np.hypot(P[0] - x, P[1] - y)**3 for q, x, y in muatan)
    print(f"E_x dari -dV/dx = {Ex:.4f} N/C, langsung dari hukum Coulomb = {langsung:.4f} N/C")
    print(f"Energi susunan = {energi_susunan(muatan):.3e} J")
    X, Y = np.meshgrid(np.linspace(-0.15, 0.15, 301), np.linspace(-0.12, 0.12, 241))
    with np.errstate(divide="ignore"):
        V = np.clip(np.nan_to_num(potensial(muatan, X, Y), posinf=600, neginf=-600), -600, 600)
    plt.contourf(X, Y, V, 40, cmap="RdBu_r")
    plt.colorbar(label="V (volt)")
    plt.contour(X, Y, V, np.arange(-300, 601, 50), colors="k", linewidths=0.4)
    plt.gca().set_aspect("equal")
    plt.xlabel("x (m)")
    plt.ylabel("y (m)")
    plt.title("Garis ekuipotensial")
    plt.show()
