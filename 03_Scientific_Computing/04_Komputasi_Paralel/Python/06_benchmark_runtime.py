"""
Mengukur Kecepatan Program (Benchmark).

Cara mengukur yang baik:
- pakai time.perf_counter, bukan time.time
- ulangi beberapa kali dan ambil nilai terkecil (gangguan sistem hanya menambah waktu)
- jalankan sekali sebelum mengukur (pemanasan, kompilasi Numba)
- ukur untuk beberapa N dan cari pangkatnya: waktu ~ N^p menjadi garis lurus log-log
"""
import time

import numpy as np
import matplotlib.pyplot as plt
from numba import njit


def ukur(f, *arg, ulang=5, minimal=0.01):
    """Waktu tercepat per panggilan (s); tiap pengukuran diulang sampai `minimal` detik."""
    f(*arg)
    n, terbaik = 1, np.inf
    for _ in range(ulang):
        while True:
            t = time.perf_counter()
            for _ in range(n):
                f(*arg)
            dt = time.perf_counter() - t
            if dt >= minimal:
                break
            n = max(2 * n, int(n * 1.2 * minimal / max(dt, 1e-9)))
        terbaik = min(terbaik, dt / n)
    return terbaik


def jumlah_kuadrat_python(x):
    """Jumlah kuadrat dengan perulangan Python."""
    s = 0.0
    for v in x:
        s += v * v
    return s


jumlah_kuadrat_numba = njit(jumlah_kuadrat_python)


def jumlah_kuadrat_numpy(x):
    """Jumlah kuadrat dengan NumPy."""
    return np.dot(x, x)


def pangkat(N, t):
    """Pangkat p pada waktu ~ N^p dari dua titik terbesar."""
    return np.log(t[-1] / t[-2]) / np.log(N[-1] / N[-2])


if __name__ == '__main__':
    print("=== BENCHMARK ===")
    N = [100, 1000, 10_000, 100_000]
    metode = {"Python": jumlah_kuadrat_python, "NumPy": jumlah_kuadrat_numpy, "Numba": jumlah_kuadrat_numba}
    fig, ax = plt.subplots(1, 2, figsize=(10, 4), layout="constrained")
    print("Jumlah kuadrat (mikrodetik):   " + "  ".join(f"N={n}" for n in N))
    for nama, f in metode.items():
        t = [ukur(f, np.arange(n, dtype=float), ulang=3) for n in N]
        print(f"  {nama:7s}" + "".join(f"{1e6 * v:12.2f}" for v in t))
        ax[0].loglog(N, t, "o-", label=nama)
    ns = [200, 400, 800]
    rng = np.random.default_rng(0)
    for nama, f in (("Perkalian matriks", lambda A: A @ A), ("Solusi SPL", lambda A: np.linalg.solve(A, A[0])),
                    ("Pengurutan N² data", lambda A: np.sort(A, axis=None))):
        t = [ukur(f, rng.random((n, n)), ulang=3) for n in ns]
        print(f"  {nama:19s}: waktu ~ N^{pangkat(ns, t):.1f}")
        ax[1].loglog(ns, t, "o-", label=nama)
    print("  (teori: perkalian dan SPL mendekati N^3 untuk N besar, pengurutan ~ N^2 log N)")
    for a in ax:
        a.set(xlabel="N", ylabel="Waktu (s)")
        a.legend()
        a.grid(alpha=0.3)
    plt.show()
