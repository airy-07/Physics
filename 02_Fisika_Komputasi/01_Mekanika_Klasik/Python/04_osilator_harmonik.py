"""
Osilator Harmonik Sederhana: m x'' = -k x.

Solusi: x(t) = A cos(w t + phi), w = sqrt(k/m), energi E = k A^2 / 2 tetap.
Dibandingkan dua integrator: Euler (energi terus naik) dan velocity Verlet
(simplektik, energi hanya berosilasi kecil):
    x' = x + v dt + a dt^2 / 2 ,   v' = v + (a + a') dt / 2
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


def simulasi(m, k, x0, v0, T, n, metode="verlet"):
    """
    Simulasi osilator harmonik.

    Parameter:
        m, k   : massa (kg) dan konstanta pegas (N/m).
        x0, v0 : posisi (m) dan kecepatan (m/s) awal.
        T, n   : lama simulasi (s) dan jumlah langkah.
        metode : 'verlet' atau 'euler'.
    Kembalian:
        tuple (t, x, v).
    """
    t, dt = np.linspace(0, T, n + 1), T / n
    x, v = np.zeros(n + 1), np.zeros(n + 1)
    x[0], v[0] = x0, v0
    for i in range(n):
        a = -k / m * x[i]
        if metode == "euler":
            x[i + 1], v[i + 1] = x[i] + v[i] * dt, v[i] + a * dt
        else:
            x[i + 1] = x[i] + v[i] * dt + a * dt**2 / 2
            v[i + 1] = v[i] + (a - k / m * x[i + 1]) * dt / 2
    return t, x, v


if __name__ == '__main__':
    print("=== OSILATOR HARMONIK ===")
    m, k, A = tanya("Massa (kg)", 1.0), tanya("Konstanta pegas (N/m)", 4.0), 0.1
    w = np.sqrt(k / m)
    T = 10 * 2 * np.pi / w
    print(f"Periode = {2 * np.pi / w:.4f} s, energi = {k * A**2 / 2:.4f} J")
    fig, ax = plt.subplots(1, 2, figsize=(10, 4))
    for metode in ("euler", "verlet"):
        t, x, v = simulasi(m, k, A, 0, T, 2000, metode)
        E = m * v**2 / 2 + k * x**2 / 2
        print(f"{metode:7s}: galat posisi maks = {np.max(np.abs(x - A * np.cos(w * t))):.2e} m, "
              f"perubahan energi maks = {100 * np.max(np.abs(E / E[0] - 1)):.3f} %")
        ax[0].plot(t, x, label=metode)
        ax[1].plot(x, v, label=metode)
    ax[0].set(xlabel="t (s)", ylabel="x (m)")
    ax[1].set(xlabel="x (m)", ylabel="v (m/s)", title="Ruang fase")
    ax[0].legend()
    plt.show()
