"""
Sistem ODE dan ODE Orde Tinggi.

ODE orde dua x'' = F(t, x, x') diubah menjadi sistem orde satu dengan u = (x, v):
    x' = v ,   v' = F(t, x, v)
lalu diselesaikan dengan RK4 bentuk vektor. Dua contoh:
1. Pegas teredam  m x'' + c x' + k x = 0.
2. Sistem Lorenz, sistem kacau yang sangat peka terhadap syarat awal.
"""
import numpy as np
import matplotlib.pyplot as plt


def rk4_sistem(f, t0, u0, t_akhir, n):
    """
    RK4 untuk sistem u' = f(t, u).

    Parameter:
        f (callable) : f(t, u) mengembalikan vektor turunan seukuran u.
        u0 (list)    : keadaan awal.
    Kembalian:
        tuple (t, u) dengan u berukuran (n+1, len(u0)).
    """
    t = np.linspace(t0, t_akhir, n + 1)
    h = (t_akhir - t0) / n
    u = np.zeros((n + 1, len(u0)))
    u[0] = u0
    for i in range(n):
        k1 = np.array(f(t[i], u[i]))
        k2 = np.array(f(t[i] + h / 2, u[i] + h / 2 * k1))
        k3 = np.array(f(t[i] + h / 2, u[i] + h / 2 * k2))
        k4 = np.array(f(t[i] + h, u[i] + h * k3))
        u[i + 1] = u[i] + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return t, u


def pegas_teredam(m, c, k):
    """Ruas kanan sistem pegas teredam untuk u = (x, v)."""
    return lambda t, u: [u[1], -(c * u[1] + k * u[0]) / m]


def lorenz(sigma=10.0, rho=28.0, beta=8 / 3):
    """Ruas kanan sistem Lorenz untuk u = (x, y, z)."""
    return lambda t, u: [sigma * (u[1] - u[0]), u[0] * (rho - u[2]) - u[1], u[0] * u[1] - beta * u[2]]


if __name__ == '__main__':
    print("=== SISTEM ODE ===")
    m, c, k = 1.0, 0.4, 4.0
    t, u = rk4_sistem(pegas_teredam(m, c, k), 0, [1.0, 0.0], 15, 1500)
    g = c / (2 * m)
    w = np.sqrt(k / m - g**2)
    eksak = np.exp(-g * t) * (np.cos(w * t) + g / w * np.sin(w * t))
    print(f"Pegas teredam: galat maksimum = {np.max(np.abs(u[:, 0] - eksak)):.2e} m")
    tL, a = rk4_sistem(lorenz(), 0, [1, 1, 1], 40, 8000)
    _, b = rk4_sistem(lorenz(), 0, [1 + 1e-8, 1, 1], 40, 8000)
    jarak = np.linalg.norm(a - b, axis=1)
    print("Lorenz: selisih awal 1e-8 menjadi "
          + ", ".join(f"{jarak[int(s * 200)]:.1e} (t={s})" for s in (10, 20, 30)))
    fig, ax = plt.subplots(1, 2, figsize=(10, 4))
    ax[0].plot(t, u[:, 0])
    ax[0].set(xlabel="t (s)", ylabel="x (m)", title="Pegas teredam")
    ax[1].plot(a[:, 0], a[:, 2], lw=0.5)
    ax[1].set(xlabel="x", ylabel="z", title="Atraktor Lorenz")
    plt.tight_layout()
    plt.show()
