"""
Proyek: Distribusi Temperatur Pelat Logam.

    T_t = alpha (T_xx + T_yy) + q/(rho c)
Pelat persegi dengan suhu tepi tetap dan pemanas opsional, dihitung dengan metode ADI
(Peaceman-Rachford) yang stabil untuk semua dt. Keadaan tunak diperiksa terhadap solusi
deret Fourier untuk pelat yang satu sisinya panas.
"""
from pathlib import Path

import numpy as np
from scipy.linalg import solve_banded

HASIL = Path(__file__).resolve().parent / "hasil"
# difusivitas alpha (m^2/s), konduktivitas k (W/m/K)
LOGAM = {"tembaga": (1.11e-4, 398.0), "aluminium": (9.7e-5, 237.0), "baja": (1.2e-5, 45.0)}


def simulasi_pelat(logam="aluminium", L=0.2, N=61, tepi=(20.0, 20.0, 20.0, 100.0), T0=20.0, q=None,
                   waktu=600.0, dt=1.0, simpan_tiap=10):
    """
    Suhu pelat L x L terhadap waktu.

    Parameter:
        logam (str)  : kunci pada LOGAM.
        tepi (tuple) : suhu tepi (kiri, kanan, bawah, atas) dalam C.
        q (ndarray)  : sumber panas (W/m^3) berukuran N x N, indeks [iy, ix]; None = tanpa sumber.
    Kembalian:
        tuple (t, T) dengan T berukuran (n, N, N).
    """
    alpha, k = LOGAM[logam]
    h = L / (N - 1)
    r = alpha * dt / (2 * h**2)
    kiri, kanan, bawah, atas = tepi
    T = np.full((N, N), float(T0))
    T[:, 0], T[:, -1], T[0], T[-1] = kiri, kanan, bawah, atas
    S = np.zeros((N, N)) if q is None else alpha * dt / 2 * q / k
    M = N - 2
    pita = np.zeros((3, M))
    pita[0, 1:] = pita[2, :-1] = -r
    pita[1] = 1 + 2 * r
    ts, hasil = [0.0], [T.copy()]
    for n in range(1, int(round(waktu / dt)) + 1):
        b = T[1:-1, 1:-1] + r * (T[2:, 1:-1] - 2 * T[1:-1, 1:-1] + T[:-2, 1:-1]) + S[1:-1, 1:-1]
        b[:, 0] += r * kiri
        b[:, -1] += r * kanan
        T[1:-1, 1:-1] = solve_banded((1, 1), pita, b.T).T               # implisit arah x
        b = T[1:-1, 1:-1] + r * (T[1:-1, 2:] - 2 * T[1:-1, 1:-1] + T[1:-1, :-2]) + S[1:-1, 1:-1]
        b[0] += r * bawah
        b[-1] += r * atas
        T[1:-1, 1:-1] = solve_banded((1, 1), pita, b)                   # implisit arah y
        if n % simpan_tiap == 0:
            ts.append(n * dt)
            hasil.append(T.copy())
    return np.array(ts), np.array(hasil)


def tunak_fourier(N, T_dingin, T_panas, suku=99):
    """Suhu tunak eksak: sisi atas T_panas, tiga sisi lain T_dingin."""
    s = np.linspace(0, 1, N)
    X, Y = np.meshgrid(s, s)
    u = np.zeros((N, N))
    for n in range(1, 2 * suku, 2):
        # sinh(n pi y)/sinh(n pi) ditulis dengan exp agar tidak meluap
        rasio = np.exp(n * np.pi * (Y - 1)) * (1 - np.exp(-2 * n * np.pi * Y)) / (1 - np.exp(-2 * n * np.pi))
        u += 4 / (n * np.pi) * np.sin(n * np.pi * X) * rasio
    return T_dingin + (T_panas - T_dingin) * u


def waktu_tunak(t, T, toleransi=0.01):
    """Waktu saat suhu pusat pelat sudah dalam `toleransi` dari kenaikan totalnya."""
    p = T[:, T.shape[1] // 2, T.shape[2] // 2]
    return t[np.argmax(np.abs(p - p[-1]) < toleransi * abs(p[-1] - p[0]))]


def run_project():
    """Membandingkan logam, memeriksa keadaan tunak, dan menyimpan hasil."""
    HASIL.mkdir(exist_ok=True)
    print("Pelat 20 x 20 cm, sisi atas 100 C, sisi lain 20 C")
    for logam, waktu in (("tembaga", 300.0), ("aluminium", 300.0), ("baja", 2500.0)):
        t, T = simulasi_pelat(logam, waktu=waktu)
        print(f"  {logam:10s}: suhu pusat akhir {T[-1, 30, 30]:.2f} C (eksak 40.00), hampir tunak setelah {waktu_tunak(t, T):.0f} s")
        if logam == "aluminium":
            eksak = tunak_fourier(61, 20, 100)
            print(f"              galat maksimum di bagian dalam = {np.max(np.abs(T[-1] - eksak)[3:-3, 3:-3]):.3f} C")
            np.savez_compressed(HASIL / "pelat_aluminium.npz", t=t, T=T)
    q = np.zeros((61, 61))
    q[25:36, 25:36] = 2e6                       # pemanas di tengah
    _, T = simulasi_pelat("baja", tepi=(20,) * 4, q=q, waktu=2500.0)
    print(f"  Pemanas 2 MW/m^3 di tengah pelat baja: suhu maksimum {T[-1].max():.1f} C")
    print("Tersimpan: hasil/pelat_aluminium.npz")


if __name__ == '__main__':
    print("=== PROYEK: DISTRIBUSI TEMPERATUR PELAT ===")
    run_project()
