"""
Proyek: Gelombang 1D pada tali tak homogen.

    u_tt = c(x)^2 u_xx ,   c(x) = sqrt(tegangan/massa per panjang)
Tegangan tali sama di mana-mana, sedangkan massanya boleh berubah. Skema: leapfrog. Pada
sambungan dua tali, koefisien amplitudonya
    pantul r = (c2 - c1)/(c2 + c1) ,   terus t = 2 c2/(c1 + c2)
Pulsa terpantul terbalik bila masuk ke tali yang lebih berat (c2 < c1).
"""
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

HASIL = Path(__file__).resolve().parent / "hasil"


def simulasi_1d(c, L, T, u0, ut0=None, cfl=0.9, ujung="tetap", simpan=200):
    """
    Gelombang 1D dengan leapfrog.

    Parameter:
        c (ndarray)  : cepat rambat di setiap titik kisi (m/s).
        L, T (float) : panjang tali (m) dan lama simulasi (s).
        u0, ut0      : simpangan dan kecepatan awal di setiap titik.
        ujung (str)  : 'tetap' (u = 0) atau 'serap' (gelombang keluar tanpa pantulan).
    Kembalian:
        tuple (x, t, U) dengan U berukuran (n, N).
    """
    N = len(c)
    x, dx = np.linspace(0, L, N), L / (N - 1)
    n = int(np.ceil(T * c.max() / (cfl * dx)))
    dt = T / n
    c2 = (c[1:-1] * dt / dx)**2

    def laju(u):
        return np.concatenate([[0], c2 * np.diff(u, 2), [0]])

    lama = np.array(u0, dtype=float)
    kini = lama + dt * (0 if ut0 is None else ut0) + laju(lama) / 2
    kini[[0, -1]] = 0
    tiap, ts, U = max(1, n // simpan), [0.0], [lama.copy()]
    if tiap == 1:
        ts.append(dt)
        U.append(kini.copy())
    s = c[[0, -1]] * dt / dx
    k = (s - 1) / (s + 1)
    for i in range(2, n + 1):
        baru = 2 * kini - lama + laju(kini)
        if ujung == "serap":                    # syarat batas Mur orde satu
            baru[0] = kini[1] + k[0] * (baru[1] - kini[0])
            baru[-1] = kini[-2] + k[1] * (baru[-2] - kini[-1])
        else:
            baru[[0, -1]] = 0
        lama, kini = kini, baru
        if i % tiap == 0:
            ts.append(i * dt)
            U.append(kini.copy())
    return x, np.array(ts), np.array(U)


def run_project():
    """Pantulan di sambungan dua tali dan ragam normal tali gitar."""
    N, L = 2001, 10.0
    x = np.linspace(0, L, N)
    pulsa = np.exp(-((x - 2) / 0.25)**2)
    fig, ax = plt.subplots(1, 2, figsize=(11, 4), layout="constrained")
    for a, c2, judul in zip(ax, (0.5, 2.0), ("Masuk ke tali berat", "Masuk ke tali ringan")):
        c = np.where(x < 5, 1.0, c2)
        # kecepatan awal -c u' membuat pulsa bergerak ke kanan saja
        _, t, U = simulasi_1d(c, L, 4.5, pulsa, -np.gradient(pulsa, x), ujung="serap")
        akhir = U[-1]
        kiri, kanan = akhir[x < 5], akhir[x > 5]
        r, tr = kiri[np.argmax(np.abs(kiri))], kanan.max()
        print(f"  c2/c1 = {c2}: pantul {r:.3f} (teori {(c2 - 1) / (c2 + 1):.3f}), terus {tr:.3f} (teori {2 * c2 / (c2 + 1):.3f})")
        p = a.pcolormesh(x, t, U, cmap="RdBu_r", vmin=-1.2, vmax=1.2, shading="nearest", rasterized=True)
        a.axvline(5, color="k", lw=0.8)
        a.set(xlabel="x (m)", ylabel="t (s)", title=judul)
    fig.colorbar(p, ax=ax, label="u")
    HASIL.mkdir(exist_ok=True)
    fig.savefig(HASIL / "gelombang_1d.png", dpi=100)
    # Tali gitar: dipetik di 1/4 panjang, frekuensi ragam f_n = n c/(2L)
    xg = np.linspace(0, 0.65, 261)
    petik = np.where(xg < 0.1625, xg / 0.1625, (0.65 - xg) / 0.4875) * 0.005
    _, t, U = simulasi_1d(np.full(261, 143.0), 0.65, 0.5, petik, simpan=20_000)
    sinyal = U[:, 37] * np.hanning(len(t))
    Y, f = np.abs(np.fft.rfft(sinyal, 8 * len(t))), np.fft.rfftfreq(8 * len(t), t[1])
    puncak = [f[(f > (n - 0.5) * 110) & (f < (n + 0.5) * 110)][np.argmax(Y[(f > (n - 0.5) * 110) & (f < (n + 0.5) * 110)])] for n in (1, 2, 3)]
    print(f"  Tali gitar 65 cm: frekuensi {np.round(puncak, 1)} Hz (teori 110, 220, 330)")
    print("Tersimpan: hasil/gelombang_1d.png")


if __name__ == '__main__':
    print("=== PROYEK: GELOMBANG 1D ===")
    run_project()
    plt.show()
