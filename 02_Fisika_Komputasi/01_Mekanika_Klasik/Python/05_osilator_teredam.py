"""
Osilator Teredam dan Terpaksa: m x'' + c x' + k x = F0 cos(w t).

Dengan gamma = c/(2m), w0 = sqrt(k/m), dan rasio redaman zeta = gamma/w0:
    zeta < 1 : kurang teredam, x = e^(-gamma t)(...cos wd t...), wd = sqrt(w0^2 - gamma^2)
    zeta = 1 : redaman kritis, kembali ke setimbang paling cepat tanpa berosilasi
    zeta > 1 : terlalu teredam
Amplitudo tunak akibat gaya paksa (kurva resonansi):
    A(w) = (F0/m) / sqrt[(w0^2 - w^2)^2 + (2 gamma w)^2]
"""
import numpy as np
import matplotlib.pyplot as plt


def solusi_eksak(t, m, c, k, x0, v0):
    """Posisi osilator teredam tanpa gaya luar untuk ketiga rezim redaman."""
    g, w0 = c / (2 * m), np.sqrt(k / m)
    if np.isclose(g, w0):
        return np.exp(-g * t) * (x0 + (v0 + g * x0) * t)
    if g < w0:
        w = np.sqrt(w0**2 - g**2)
        return np.exp(-g * t) * (x0 * np.cos(w * t) + (v0 + g * x0) / w * np.sin(w * t))
    s = np.sqrt(g**2 - w0**2)
    return np.exp(-g * t) * (x0 * np.cosh(s * t) + (v0 + g * x0) / s * np.sinh(s * t))


def simulasi(m, c, k, x0, v0, T, n, gaya=lambda t: 0.0):
    """Simulasi RK4 dengan gaya luar gaya(t) dalam newton; mengembalikan (t, x, v)."""
    f = lambda t, u: np.array([u[1], (gaya(t) - c * u[1] - k * u[0]) / m])
    t, h = np.linspace(0, T, n + 1), T / n
    u = np.zeros((n + 1, 2))
    u[0] = x0, v0
    for i in range(n):
        k1 = f(t[i], u[i])
        k2 = f(t[i] + h / 2, u[i] + h / 2 * k1)
        k3 = f(t[i] + h / 2, u[i] + h / 2 * k2)
        k4 = f(t[i] + h, u[i] + h * k3)
        u[i + 1] = u[i] + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return t, u[:, 0], u[:, 1]


def amplitudo_tunak(w, m, c, k, F0):
    """Amplitudo keadaan tunak (m) untuk frekuensi paksa w (rad/s)."""
    return F0 / m / np.sqrt((k / m - w**2)**2 + (c / m * w)**2)


if __name__ == '__main__':
    print("=== OSILATOR TEREDAM ===")
    m, k = 1.0, 4.0
    fig, ax = plt.subplots(1, 2, figsize=(10, 4))
    for nama, c in (("kurang teredam", 0.6), ("kritis", 4.0), ("terlalu teredam", 10.0)):
        t, x, _ = simulasi(m, c, k, 1.0, 0.0, 10, 2000)
        print(f"{nama:16s} (zeta = {c / (2 * np.sqrt(m * k)):.2f}): galat maks = "
              f"{np.max(np.abs(x - solusi_eksak(t, m, c, k, 1.0, 0.0))):.1e} m")
        ax[0].plot(t, x, label=nama)
    c = 0.4
    t, x, _ = simulasi(m, c, k, 0, 0, 60, 12000, lambda t: np.cos(2 * t))
    print(f"Resonansi: amplitudo simulasi = {np.max(np.abs(x[-2000:])):.5f} m, "
          f"teori = {amplitudo_tunak(2, m, c, k, 1.0):.5f} m")
    w = np.linspace(0.1, 4, 400)
    for c in (0.2, 0.4, 1.0):
        ax[1].plot(w, amplitudo_tunak(w, m, c, k, 1.0), label=f"c = {c} kg/s")
    ax[0].set(xlabel="t (s)", ylabel="x (m)")
    ax[1].set(xlabel="ω (rad/s)", ylabel="Amplitudo (m)", title="Kurva resonansi")
    ax[0].legend()
    ax[1].legend()
    plt.show()
