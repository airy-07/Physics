"""
Gerak Lurus Beraturan (GLB) dan Berubah Beraturan (GLBB).

    v(t) = v0 + a t
    x(t) = x0 + v0 t + a t^2 / 2
    v^2  = v0^2 + 2 a (x - x0)
GLB adalah kasus khusus a = 0. Bila percepatan berubah terhadap waktu, posisi
diperoleh dengan mengintegralkan a(t) secara numerik.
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


def glbb(t, x0=0.0, v0=0.0, a=0.0):
    """Posisi (m) dan kecepatan (m/s) GLBB pada waktu t (s)."""
    return x0 + v0 * t + a * t**2 / 2, v0 + a * t


def gerak_percepatan_berubah(a_fungsi, t, x0=0.0, v0=0.0):
    """
    Posisi dan kecepatan untuk percepatan a(t) sembarang (aturan trapesium).

    Parameter:
        a_fungsi (callable) : a(t) dalam m/s^2.
        t (ndarray)         : deret waktu (s).
    """
    a, dt = a_fungsi(t), np.diff(t)
    v = v0 + np.concatenate([[0], np.cumsum(dt * (a[1:] + a[:-1]) / 2)])
    x = x0 + np.concatenate([[0], np.cumsum(dt * (v[1:] + v[:-1]) / 2)])
    return x, v


def jarak_henti(v0, perlambatan, waktu_reaksi=1.0):
    """Jarak henti kendaraan (m): jarak reaksi ditambah jarak pengereman v0^2/(2a)."""
    return v0 * waktu_reaksi + v0**2 / (2 * perlambatan)


if __name__ == '__main__':
    print("=== GERAK LURUS ===")
    v0, a = tanya("Kecepatan awal (m/s)", 5.0), tanya("Percepatan (m/s^2)", 2.0)
    t = np.linspace(0, 10, 501)
    x, v = glbb(t, 0, v0, a)
    print(f"Setelah 10 s: x = {x[-1]:.2f} m, v = {v[-1]:.2f} m/s")
    print(f"Cek v^2 - v0^2 - 2 a x = {v[-1]**2 - v0**2 - 2 * a * x[-1]:.1e}")
    xn, _ = gerak_percepatan_berubah(lambda s: a * np.ones_like(s), t, 0, v0)
    print(f"Selisih integrasi numerik = {abs(xn[-1] - x[-1]):.1e} m")
    for kmh in (40, 60, 80, 100):
        print(f"Jarak henti dari {kmh:3d} km/jam (perlambatan 7 m/s^2): {jarak_henti(kmh / 3.6, 7):.1f} m")
    fig, ax = plt.subplots(2, 1, sharex=True)
    ax[0].plot(t, x)
    ax[0].set_ylabel("x (m)")
    ax[1].plot(t, v)
    ax[1].set(xlabel="t (s)", ylabel="v (m/s)")
    plt.show()
