"""
Pendulum Ganda: contoh gerak kacau (chaos).

Dengan d = theta1 - theta2 dan D = 2 m1 + m2 - m2 cos(2d):
    th1'' = [-g(2m1+m2) sin th1 - m2 g sin(th1 - 2 th2)
             - 2 sin d m2 (w2^2 L2 + w1^2 L1 cos d)] / (L1 D)
    th2'' = [2 sin d (w1^2 L1 (m1+m2) + g(m1+m2) cos th1 + w2^2 L2 m2 cos d)] / (L2 D)
Energi total harus kekal, sehingga dipakai untuk memeriksa simulasi. Selisih syarat
awal yang sangat kecil tumbuh secara eksponensial.
"""
import numpy as np
import matplotlib.pyplot as plt

GRAVITASI_G = 9.80665


def turunan(u, m1=1.0, m2=1.0, L1=1.0, L2=1.0, g=GRAVITASI_G):
    """Turunan keadaan u = (theta1, theta2, omega1, omega2)."""
    a, b, w1, w2 = u
    d = a - b
    D = 2 * m1 + m2 - m2 * np.cos(2 * d)
    da = (-g * (2 * m1 + m2) * np.sin(a) - m2 * g * np.sin(a - 2 * b)
          - 2 * np.sin(d) * m2 * (w2**2 * L2 + w1**2 * L1 * np.cos(d))) / (L1 * D)
    db = 2 * np.sin(d) * (w1**2 * L1 * (m1 + m2) + g * (m1 + m2) * np.cos(a)
                          + w2**2 * L2 * m2 * np.cos(d)) / (L2 * D)
    return np.array([w1, w2, da, db])


def energi(u, m1=1.0, m2=1.0, L1=1.0, L2=1.0, g=GRAVITASI_G):
    """Energi total (J) untuk satu keadaan atau array keadaan."""
    a, b, w1, w2 = np.asarray(u).T
    kin = (m1 + m2) / 2 * (L1 * w1)**2 + m2 / 2 * (L2 * w2)**2 + m2 * L1 * L2 * w1 * w2 * np.cos(a - b)
    return kin - (m1 + m2) * g * L1 * np.cos(a) - m2 * g * L2 * np.cos(b)


def simulasi(u0, T, n, **param):
    """Simulasi RK4; mengembalikan (t, u) dengan u berukuran (n+1, 4)."""
    t, h = np.linspace(0, T, n + 1), T / n
    u = np.zeros((n + 1, 4))
    u[0] = u0
    for i in range(n):
        k1 = turunan(u[i], **param)
        k2 = turunan(u[i] + h / 2 * k1, **param)
        k3 = turunan(u[i] + h / 2 * k2, **param)
        k4 = turunan(u[i] + h * k3, **param)
        u[i + 1] = u[i] + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return t, u


if __name__ == '__main__':
    print("=== PENDULUM GANDA ===")
    awal = np.array([2.0, 2.5, 0.0, 0.0])
    t, u = simulasi(awal, 20, 20_000)
    E = energi(u)
    print(f"Energi awal {E[0]:.6f} J, penyimpangan maksimum {np.max(np.abs(E - E[0])):.1e} J")
    _, v = simulasi(awal + [1e-6, 0, 0, 0], 20, 20_000)
    selisih = np.linalg.norm(u - v, axis=1)
    for s in (0, 5, 10, 15, 20):
        print(f"  t = {s:2d} s: jarak dua simulasi = {selisih[s * 1000]:.1e}")
    x2 = np.sin(u[:, 0]) + np.sin(u[:, 1])
    y2 = -np.cos(u[:, 0]) - np.cos(u[:, 1])
    fig, ax = plt.subplots(1, 2, figsize=(10, 4))
    ax[0].plot(x2, y2, lw=0.6)
    ax[0].set(xlabel="x (m)", ylabel="y (m)", title="Lintasan massa kedua", aspect="equal")
    ax[1].semilogy(t[1:], selisih[1:])
    ax[1].set(xlabel="t (s)", ylabel="Jarak", title="Selisih awal 1e-6 rad")
    plt.show()
