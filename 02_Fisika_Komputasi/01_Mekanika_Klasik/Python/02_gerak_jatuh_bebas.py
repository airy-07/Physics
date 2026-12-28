"""
Gerak Jatuh Bebas, tanpa dan dengan hambatan udara.

Tanpa hambatan : y = h - g t^2 / 2 ,  t_jatuh = sqrt(2h/g)
Dengan hambatan kuadratik F = k v^2, k = rho C_d A / 2:
    m v' = m g - k v^2 ,   v_terminal = sqrt(m g / k)
    v(t) = v_t tanh(g t / v_t) ,   y(t) = h - (v_t^2 / g) ln cosh(g t / v_t)
"""
import numpy as np
import matplotlib.pyplot as plt


def tanya(teks, bawaan):
    """Meminta masukan pengguna; tekan Enter untuk memakai nilai bawaan."""
    try:
        jawaban = input(f"{teks} [{bawaan}]: ").strip()
    except EOFError:
        print()
        jawaban = ""
    return type(bawaan)(jawaban) if jawaban else bawaan

GRAVITASI_G = 9.80665
RHO_UDARA = 1.225


def kecepatan_terminal(m, Cd, A, rho=RHO_UDARA):
    """Kecepatan terminal (m/s) benda bermassa m (kg), koefisien hambat Cd, luas A (m^2)."""
    return np.sqrt(2 * m * GRAVITASI_G / (rho * Cd * A))


def jatuh_dengan_hambatan(m, Cd, A, h, dt=1e-3):
    """
    Simulasi RK4 jatuh dari ketinggian h (m) sampai menyentuh tanah.

    Kembalian:
        tuple (t, y, v): waktu, ketinggian, dan laju jatuh.
    """
    k = RHO_UDARA * Cd * A / 2
    a = lambda v: GRAVITASI_G - k / m * v * abs(v)
    t, y, v = [0.0], [h], [0.0]
    while y[-1] > 0:
        v0 = v[-1]
        k1 = a(v0)
        k2 = a(v0 + dt / 2 * k1)
        k3 = a(v0 + dt / 2 * k2)
        k4 = a(v0 + dt * k3)
        v1 = v0 + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        y1 = y[-1] - dt * (v0 + v1) / 2 - dt**2 / 12 * (k1 - a(v1))
        if y1 < 0:                      # interpolasi saat menyentuh tanah
            s = y[-1] / (y[-1] - y1)
            t.append(t[-1] + s * dt)
            v.append(v0 + s * (v1 - v0))
            y.append(0.0)
            break
        t.append(t[-1] + dt)
        y.append(y1)
        v.append(v1)
    return np.array(t), np.array(y), np.array(v)


if __name__ == '__main__':
    print("=== GERAK JATUH BEBAS ===")
    h = tanya("Ketinggian (m)", 100.0)
    print(f"Tanpa hambatan: t = {np.sqrt(2 * h / GRAVITASI_G):.3f} s, v = {np.sqrt(2 * GRAVITASI_G * h):.2f} m/s")
    benda = {"Bola besi 1 kg": (1.0, 0.47, np.pi * 0.031**2),
             "Bola tenis": (0.058, 0.55, np.pi * 0.0335**2),
             "Bola pingpong": (0.0027, 0.47, np.pi * 0.02**2)}
    for nama, (m, Cd, A) in benda.items():
        t, y, v = jatuh_dengan_hambatan(m, Cd, A, h)
        vt = kecepatan_terminal(m, Cd, A)
        eksak = vt / GRAVITASI_G * np.arccosh(np.exp(GRAVITASI_G * h / vt**2))
        print(f"{nama:15s}: t = {t[-1]:.3f} s (eksak {eksak:.3f}), v akhir = {v[-1]:.2f} m/s, v terminal = {vt:.2f} m/s")
        plt.plot(t, y, label=nama)
    s = np.linspace(0, np.sqrt(2 * h / GRAVITASI_G), 100)
    plt.plot(s, h - GRAVITASI_G * s**2 / 2, "k--", label="Tanpa hambatan")
    plt.xlabel("t (s)")
    plt.ylabel("Ketinggian (m)")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()
