"""
Profil Aliran Poiseuille dalam pipa, tunak dan saat mulai mengalir.

Navier-Stokes untuk aliran laminar dalam pipa menjadi
    rho v_t = G + mu (1/r) d/dr (r dv/dr) ,   v(R) = 0
dengan G penurunan tekanan per panjang. Keadaan tunaknya parabola:
    v(r) = G (R^2 - r^2) / (4 mu) ,   Q = pi R^4 G / (8 mu)   (Hagen-Poiseuille)
Persamaan transien diselesaikan dengan volume hingga radial secara implisit.
"""
import numpy as np
import matplotlib.pyplot as plt


def profil_tunak(r, R, G, mu):
    """Kecepatan (m/s) pada jarak r (m) dari sumbu."""
    return G * (R**2 - np.asarray(r)**2) / (4 * mu)


def profil_transien(R, G, mu, rho, waktu, n=100, langkah=400):
    """
    Aliran yang mulai dari diam, dihitung dengan Euler mundur.

    Parameter:
        waktu (float) : waktu akhir (s).
    Kembalian:
        tuple (r, v) di pusat sel.
    """
    dr = R / n
    muka = np.arange(n + 1) * dr
    r = (muka[1:] + muka[:-1]) / 2
    volume = (muka[1:]**2 - muka[:-1]**2) / 2
    g = mu * muka / dr                      # konduktansi antarsel
    g[-1] = mu * R / (dr / 2)               # dinding berjarak setengah sel
    L = np.diag(-(g[1:] + g[:-1])) + np.diag(g[1:-1], 1) + np.diag(g[1:-1], -1)
    dt = waktu / langkah
    M = np.linalg.inv(np.eye(n) - dt / rho * L / volume[:, None])
    v = np.zeros(n)
    for _ in range(langkah):
        v = M @ (v + dt * G / rho)
    return r, v


if __name__ == '__main__':
    print("=== PROFIL POISEUILLE ===")
    R, G, mu, rho = 0.005, 10.0, 1e-3, 1000.0
    Q = np.pi * R**4 * G / (8 * mu)
    print(f"v maksimum = {profil_tunak(0, R, G, mu):.4f} m/s, debit = {Q * 1e6:.4f} mL/s, "
          f"Re = {rho * Q / (np.pi * R**2) * 2 * R / mu:.0f}")
    tau = rho * R**2 / mu
    for f in (0.02, 0.1, 0.3, 1.0):
        r, v = profil_transien(R, G, mu, rho, f * tau)
        print(f"  t = {f * tau:5.1f} s: v di sumbu = {v[0]:.5f} m/s ({100 * v[0] / profil_tunak(r[0], R, G, mu):.1f} % dari tunak)")
        plt.plot(v, r * 1000, label=f"t = {f * tau:.1f} s")
    plt.plot(profil_tunak(r, R, G, mu), r * 1000, "k--", label="Tunak")
    plt.xlabel("v (m/s)")
    plt.ylabel("r (mm)")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()
