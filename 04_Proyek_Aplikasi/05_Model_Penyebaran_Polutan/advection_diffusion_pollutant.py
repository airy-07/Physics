"""
Proyek: Penyebaran Polutan 2D (adveksi-difusi dengan volume hingga).

    C_t + u C_x + v C_y = K (C_xx + C_yy) - k C + S(x, y)
Adveksi memakai rekonstruksi linier dengan pembatas van Leer (orde dua, tidak menghasilkan
konsentrasi negatif), difusi memakai beda pusat, dan waktu memakai Runge-Kutta SSP orde 2.
Model diuji dengan kepulan Gauss yang mempunyai solusi eksak.
"""
from pathlib import Path

import numpy as np

HASIL = Path(__file__).resolve().parent / "hasil"


def fluks_adveksi(C, kec, sumbu):
    """Fluks upwind orde dua di muka sel sepanjang sumbu; C sudah diberi 2 sel tambahan tiap sisi."""
    C = np.moveaxis(C, sumbu, 0)
    a, b = C[1:-1] - C[:-2], C[2:] - C[1:-1]
    kali = a * b
    miring = np.where(kali > 0, 2 * kali / np.where(kali > 0, a + b, 1.0), 0.0)      # van Leer
    kiri, kanan = C[1:-1] + miring / 2, C[1:-1] - miring / 2
    f = kec * (kiri[:-1] if kec > 0 else kanan[1:])
    return np.moveaxis(f, 0, sumbu)


def laju(C, u, v, K, k, S, h):
    """Ruas kanan persamaan; di tepi, konsentrasi udara luar dianggap nol di sisi masuk."""
    P = np.pad(C, 2)
    P[:, -2:] = P[:, [-3]] if u > 0 else 0      # tepi keluar: gradien nol
    P[:, :2] = P[:, [2]] if u < 0 else 0
    P[-2:] = P[[-3]] if v > 0 else 0
    P[:2] = P[[2]] if v < 0 else 0
    fx = fluks_adveksi(P[2:-2], u, 1) if u else 0 * P[2:-2, 1:-2]
    fy = fluks_adveksi(P[:, 2:-2], v, 0) if v else 0 * P[1:-2, 2:-2]
    lap = P[2:-2, 3:-1] + P[2:-2, 1:-3] + P[3:-1, 2:-2] + P[1:-3, 2:-2] - 4 * C
    return -(np.diff(fx, axis=1) + np.diff(fy, axis=0)) / h + K * lap / h**2 - k * C + S


def simulasi(C0, h, T, angin, K, k=0.0, S=0.0, simpan=10):
    """
    Menjalankan model.

    Parameter:
        C0 (ndarray)     : konsentrasi awal (ny, nx).
        h (float)        : ukuran sel (m).  T (float): lama simulasi (s).
        angin (callable) : t -> (u, v) dalam m/s.
        K (float)        : difusivitas turbulen (m^2/s).  k (float): laju peluruhan (1/s).
        S (ndarray)      : sumber (konsentrasi per detik).
    Kembalian:
        tuple (t, C) dengan C berukuran (simpan + 1, ny, nx).
    """
    C, t = C0.astype(float), 0.0
    catat_t, catat = [0.0], [C.copy()]
    for tujuan in np.linspace(0, T, simpan + 1)[1:]:
        while t < tujuan - 1e-9:
            u, v = angin(t)
            dt = min(0.4 / ((abs(u) + abs(v)) / h + 4 * K / h**2 + k), tujuan - t)
            C1 = C + dt * laju(C, u, v, K, k, S, h)
            C = (C + C1 + dt * laju(C1, u, v, K, k, S, h)) / 2
            t += dt
        catat_t.append(t)
        catat.append(C.copy())
    return np.array(catat_t), np.array(catat)


def kepulan_gauss(X, Y, t, M, x0, y0, u, v, K, s0):
    """Solusi eksak kepulan bermassa M dengan lebar awal s0 dalam angin tetap."""
    s2 = s0**2 + 2 * K * t
    return M / (2 * np.pi * s2) * np.exp(-((X - x0 - u * t)**2 + (Y - y0 - v * t)**2) / (2 * s2))


def skenario_kota(h=100.0):
    """Kawasan 20 x 14 km dengan dua cerobong dan angin yang berubah arah."""
    nx, ny = int(20_000 / h), int(14_000 / h)
    S = np.zeros((ny, nx))
    tebal = 500.0                               # tinggi lapisan campuran (m)
    for x, y, emisi in ((4000, 5000, 80.0), (7000, 9000, 50.0)):       # emisi g/s
        S[int(y / h), int(x / h)] = emisi * 1e6 / (h**2 * tebal)       # ug/m^3/s
    angin = lambda t: (3.0, 1.5 * np.sin(2 * np.pi * t / 7200))
    return simulasi(np.zeros((ny, nx)), h, 7200.0, angin, K=30.0, k=1e-5, S=S, simpan=8)


def run_project():
    """Uji ketelitian lalu skenario dua cerobong."""
    print("Uji kepulan Gauss (u = 2, v = 1 m/s, K = 10 m^2/s, 1000 s):")
    lama = None
    for n in (50, 100, 200):
        h = 5000 / n
        s = (np.arange(n) + 0.5) * h
        X, Y = np.meshgrid(s, s)
        arg = (1e6, 1200, 1500, 2, 1, 10, 200)
        _, C = simulasi(kepulan_gauss(X, Y, 0, *arg), h, 1000, lambda t: (2.0, 1.0), 10.0, simpan=1)
        eksak = kepulan_gauss(X, Y, 1000, *arg)
        g = np.sum(np.abs(C[-1] - eksak)) / np.sum(eksak)
        print(f"  h = {h:5.1f} m: galat relatif = {g:.4f}, massa = {C[-1].sum() * h**2 / 1e6:.6f}, minimum = {C[-1].min():.1e}"
              + (f", orde = {np.log2(lama / g):.2f}" if lama else ""))
        lama = g
    t, C = skenario_kota()
    HASIL.mkdir(exist_ok=True)
    np.savez_compressed(HASIL / "polutan_kota.npz", t=t, C=C.astype(np.float32))
    print(f"Skenario kota setelah {t[-1] / 3600:.0f} jam: konsentrasi maksimum {C[-1].max():.0f} ug/m^3, "
          f"luas di atas 15 ug/m^3 = {np.sum(C[-1] > 15) * 0.01:.1f} km^2")
    print("Tersimpan: hasil/polutan_kota.npz")


if __name__ == '__main__':
    print("=== PROYEK: PENYEBARAN POLUTAN ===")
    run_project()
