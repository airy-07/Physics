"""
FDM: persamaan panas 1D dengan skema theta.

    (u^{n+1} - u^n)/dt = alpha [theta L u^{n+1} + (1 - theta) L u^n]
theta = 0 eksplisit (FTCS), 1 implisit (BTCS), 1/2 Crank-Nicolson.
Analisis von Neumann, faktor penguatan ragam k dengan s = 4 r sin^2(k dx/2):
    G = [1 - (1 - theta) s] / (1 + theta s)
Stabil bila |G| <= 1: FTCS hanya untuk r = alpha dt/dx^2 <= 1/2, lainnya selalu.
"""
import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import solve_banded


def faktor_penguatan(r, theta, kdx):
    """Faktor penguatan von Neumann."""
    s = 4 * r * np.sin(kdx / 2)**2
    return (1 - (1 - theta) * s) / (1 + theta * s)


def skema_theta(u0, r, theta, langkah):
    """
    Memajukan u0 (ujung tetap) sebanyak `langkah` langkah.

    Parameter:
        r (float) : alpha dt/dx^2.
    """
    u, M = np.array(u0, dtype=float), len(u0) - 2
    pita = np.zeros((3, M))
    pita[0, 1:] = pita[2, :-1] = -theta * r
    pita[1] = 1 + 2 * theta * r
    for _ in range(langkah):
        b = u[1:-1] + (1 - theta) * r * np.diff(u, 2)
        b[0] += theta * r * u[0]
        b[-1] += theta * r * u[-1]
        u[1:-1] = solve_banded((1, 1), pita, b)
    return u


if __name__ == '__main__':
    print("=== FDM: PERSAMAAN PANAS 1D ===")
    awal = lambda x: np.sin(np.pi * x) + 0.5 * np.sin(3 * np.pi * x)
    eksak = lambda x, t: np.exp(-np.pi**2 * t) * np.sin(np.pi * x) + 0.5 * np.exp(-9 * np.pi**2 * t) * np.sin(3 * np.pi * x)
    T = 0.05
    print("Galat maksimum (kiri: kisi N = 20, 40, 80; kanan: orde terhadap dx dengan r tetap atau dt = dx)")
    for nama, theta, aturan in (("FTCS, r = 0,4", 0.0, "r"), ("BTCS, dt = dx/4", 1.0, "dt"), ("Crank-Nicolson, dt = dx/4", 0.5, "dt")):
        g = []
        for N in (20, 40, 80):
            x, dx = np.linspace(0, 1, N + 1), 1 / N
            n = int(np.ceil(T / (0.4 * dx**2))) if aturan == "r" else int(np.ceil(T / (dx / 4)))
            g.append(np.max(np.abs(skema_theta(awal(x), T / n / dx**2, theta, n) - eksak(x, T))))
        print(f"  {nama:26s}: " + ", ".join(f"{v:.2e}" for v in g) + f"   orde {np.log2(g[1] / g[2]):.2f}")
    x = np.linspace(0, 1, 41)
    print(f"FTCS dengan r = 0,55: max|u| = {np.max(np.abs(skema_theta(awal(x), 0.55, 0, 400))):.1e} -> tidak stabil "
          f"(|G| terbesar = {abs(faktor_penguatan(0.55, 0, np.pi)):.2f})")
    k = np.linspace(0, np.pi, 200)
    for nama, theta in (("FTCS", 0), ("BTCS", 1), ("Crank-Nicolson", 0.5)):
        for r, gaya in ((0.4, "-"), (2.0, "--")):
            plt.plot(k, faktor_penguatan(r, theta, k), gaya, label=f"{nama}, r = {r}")
    plt.axhspan(-1, 1, alpha=0.1, color="g")
    plt.ylim(-2, 1.2)
    plt.xlabel("k Δx")
    plt.ylabel("Faktor penguatan G")
    plt.legend(fontsize=8)
    plt.show()
