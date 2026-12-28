"""
Perambatan Galat (Propagasi Error).

Untuk f(x1, ..., xn) dengan galat tak berkorelasi:
    s_f^2 = sum (df/dx_i)^2 s_i^2
Dengan korelasi: s_f^2 = J C J^T, C matriks kovarians. Rumus ini pendekatan linier;
simulasi Monte Carlo berlaku juga untuk fungsi yang sangat melengkung.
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


def rambat_galat(f, x, s, kovarians=None):
    """
    Perambatan galat dengan turunan numerik.

    Parameter:
        f (callable) : fungsi f(x1, x2, ...).
        x, s (array) : nilai dan galat baku tiap besaran.
        kovarians    : matriks kovarians penuh (opsional, menggantikan s).
    Kembalian:
        tuple (nilai f, galat f, sumbangan varians tiap besaran bila tak berkorelasi).
    """
    x = np.asarray(x, dtype=float)
    s = np.asarray(s, dtype=float)
    J = np.empty(len(x))
    for i in range(len(x)):
        h = 1e-6 * max(abs(x[i]), 1e-6)
        d = np.zeros(len(x))
        d[i] = h
        J[i] = (f(*(x + d)) - f(*(x - d))) / (2 * h)
    C = np.diag(s**2) if kovarians is None else np.asarray(kovarians)
    return f(*x), np.sqrt(J @ C @ J), (J * s)**2


def monte_carlo(f, x, s, N=200_000, seed=0):
    """Rata-rata, simpangan baku, dan sampel f dengan masukan berdistribusi normal."""
    rng = np.random.default_rng(seed)
    y = f(*(rng.normal(a, b, N) for a, b in zip(x, s)))
    return y.mean(), y.std(ddof=1), y


if __name__ == '__main__':
    print("=== PERAMBATAN GALAT ===")
    L, sL = tanya("Panjang bandul (m)", 1.0), tanya("Galat panjang (m)", 0.005)
    T, sT = tanya("Periode (s)", 2.007), tanya("Galat periode (s)", 0.01)
    f = lambda L, T: 4 * np.pi**2 * L / T**2
    g, sg, bagian = rambat_galat(f, [L, T], [sL, sT])
    print(f"g = {g:.3f} +/- {sg:.3f} m/s^2")
    print(f"Rumus tangan: {g * np.sqrt((sL / L)**2 + (2 * sT / T)**2):.3f}, Monte Carlo: {monte_carlo(f, [L, T], [sL, sT])[1]:.3f}")
    print(f"Sumbangan varians: L {100 * bagian[0] / bagian.sum():.0f} %, T {100 * bagian[1] / bagian.sum():.0f} % "
          "-> perbaiki dulu pengukuran yang terbesar")
    luas = lambda a, b: a * b
    tanpa = rambat_galat(luas, [2, 3], [0.1, 0.1])[1]
    dengan = rambat_galat(luas, [2, 3], [0.1, 0.1], [[0.01, 0.008], [0.008, 0.01]])[1]
    print(f"Luas 2 x 3: galat {tanpa:.3f} tanpa korelasi, {dengan:.3f} bila galat sisi berkorelasi 0,8")
    kuat = lambda x: np.exp(x)
    m, s, y = monte_carlo(kuat, [1.0], [0.8])
    print(f"exp(1 +/- 0,8): linier {np.e:.2f} +/- {rambat_galat(kuat, [1.0], [0.8])[1]:.2f}, Monte Carlo {m:.2f} +/- {s:.2f} "
          "-> pendekatan linier gagal")
    plt.hist(y[y < 20], 200, density=True)
    plt.xlabel("exp(x)")
    plt.ylabel("Rapat peluang")
    plt.title("Sebaran tidak simetris akibat fungsi nonlinier")
    plt.show()
