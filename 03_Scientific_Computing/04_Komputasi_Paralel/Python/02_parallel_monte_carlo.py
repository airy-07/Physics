"""
Monte Carlo Paralel.

Monte Carlo mudah diparalelkan karena setiap sampel bebas. Setiap proses harus memakai
aliran bilangan acak yang berbeda. Bila semua proses memakai benih yang sama, hasilnya
persis sama dan galat tidak mengecil. NumPy menyediakan SeedSequence.spawn untuk itu.
Contoh: volume bola berdimensi d, V = pi^(d/2)/Gamma(d/2 + 1).
"""
import os
import time
from math import gamma, pi
from multiprocessing import Pool

import numpy as np
import matplotlib.pyplot as plt


def hitung_dalam(argumen):
    """Banyaknya titik acak di dalam bola satuan berdimensi d. argumen = (N, d, benih)."""
    N, d, benih = argumen
    rng, dalam = np.random.default_rng(benih), 0
    while N > 0:                                # per potong agar hemat memori
        n = min(N, 200_000)
        x = rng.uniform(-1, 1, (n, d))
        dalam += int(np.count_nonzero(np.einsum("ij,ij->i", x, x) <= 1))
        N -= n
    return dalam


def volume_bola(N, d, proses, seed=0, tugas=16):
    """
    Volume bola satuan berdimensi d dengan Monte Carlo paralel.
    Hasil hanya bergantung pada seed dan jumlah tugas, bukan pada jumlah proses.

    Kembalian:
        tuple (volume, galat baku).
    """
    kerja = [(N // tugas, d, b) for b in np.random.SeedSequence(seed).spawn(tugas)]
    if proses == 1:
        dalam = sum(map(hitung_dalam, kerja))
    else:
        with Pool(proses) as kolam:
            dalam = sum(kolam.map(hitung_dalam, kerja))
    total = N // tugas * tugas
    f = dalam / total
    return 2**d * f, 2**d * np.sqrt(f * (1 - f) / total)


if __name__ == '__main__':
    print("=== MONTE CARLO PARALEL ===")
    N, d = 16_000_000, 5
    benar = pi**(d / 2) / gamma(d / 2 + 1)
    for p in sorted({1, 2, min(4, os.cpu_count())}):
        t = time.perf_counter()
        V, s = volume_bola(N, d, p)
        print(f"  {p} proses: V = {V:.5f} +/- {s:.5f} (eksak {benar:.5f}), {time.perf_counter() - t:.2f} s")
    sama = {hitung_dalam((10_000, 3, 123)) for _ in range(4)}
    beda = {hitung_dalam((10_000, 3, b)) for b in np.random.SeedSequence(123).spawn(4)}
    print(f"4 proses berbenih sama memberi {len(sama)} hasil berbeda; dengan spawn memberi {len(beda)}")
    ds = np.arange(1, 13)
    taksir = np.array([volume_bola(400_000, int(k), 1) for k in ds])
    plt.errorbar(ds, taksir[:, 0], taksir[:, 1], fmt="o", capsize=3, label="Monte Carlo")
    plt.plot(ds, [pi**(k / 2) / gamma(k / 2 + 1) for k in ds], label="Eksak")
    plt.xlabel("Dimensi d")
    plt.ylabel("Volume bola satuan")
    plt.legend()
    plt.show()
