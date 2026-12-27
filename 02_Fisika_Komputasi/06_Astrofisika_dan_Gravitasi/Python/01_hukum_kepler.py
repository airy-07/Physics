"""
Hukum Kepler dan Persamaan Kepler.

    M = E - e sin E             (M anomali rata-rata, E anomali eksentrik)
    r = a (1 - e cos E) ,  tan(nu/2) = sqrt((1+e)/(1-e)) tan(E/2)
    T = 2 pi sqrt(a^3/(G M))    (hukum III)
Persamaan Kepler tidak punya solusi tertutup dan diselesaikan dengan Newton-Raphson.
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


def anomali_eksentrik(M, e, tol=1e-13):
    """Menyelesaikan persamaan Kepler; M (rad) boleh array, 0 <= e < 1."""
    M = np.mod(np.asarray(M, dtype=float) + np.pi, 2 * np.pi) - np.pi
    E = M + e * np.sign(np.sin(M))              # tebakan awal yang menjamin konvergensi
    for _ in range(100):
        dE = (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
        E = E - dE
        if np.max(np.abs(dE)) < tol:
            return E
    raise RuntimeError("Persamaan Kepler tidak konvergen.")


def posisi(t, a, e, T):
    """Posisi (x, y) pada waktu t sejak perihelion; Matahari di titik asal."""
    E = anomali_eksentrik(2 * np.pi * t / T, e)
    return a * (np.cos(E) - e), a * np.sqrt(1 - e**2) * np.sin(E)


if __name__ == '__main__':
    print("=== HUKUM KEPLER ===")
    a, e = tanya("Sumbu semi-mayor (AU)", 17.834), tanya("Eksentrisitas", 0.96714)
    T = a**1.5
    print(f"Periode = {T:.2f} tahun, perihelion = {a * (1 - e):.3f} AU, aphelion = {a * (1 + e):.2f} AU "
          "(nilai bawaan: komet Halley)")
    t = np.linspace(0, T, 13)
    x, y = posisi(np.linspace(0, T, 1_200_001), a, e, T)
    luas = np.add.reduceat((x[:-1] * np.diff(y) - y[:-1] * np.diff(x)) / 2, np.arange(0, 1_200_000, 100_000))
    print(f"Hukum II: luas tiap 1/12 periode sama, variasi relatif = {np.ptp(luas) / luas.mean():.1e}")
    print("Bagian periode di dalam 5 AU: "
          f"{100 * np.mean(np.hypot(x, y) < 5):.1f} %")
    plt.plot(x[::1000], y[::1000])
    plt.plot(*posisi(t, a, e, T), "o", label="Selang waktu sama")
    plt.plot(0, 0, "y*", ms=15, markeredgecolor="k")
    plt.gca().set_aspect("equal")
    plt.xlabel("x (AU)")
    plt.ylabel("y (AU)")
    plt.legend()
    plt.show()
