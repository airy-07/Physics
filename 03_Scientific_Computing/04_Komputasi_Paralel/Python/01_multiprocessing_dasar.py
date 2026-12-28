"""
Dasar Multiprocessing.

Python biasa menjalankan satu utas kode pada satu waktu (GIL). Modul multiprocessing
menjalankan beberapa proses terpisah sehingga memakai semua inti prosesor.
Hukum Amdahl membatasi percepatan: S(p) = 1 / [(1 - f) + f/p], f bagian yang paralel.

Aturan penting:
- fungsi pekerja harus didefinisikan di tingkat modul
- kode utama harus di dalam if __name__ == '__main__'
- tugas harus cukup berat, karena membuat proses dan mengirim data juga memakan waktu
"""
import os
import time
from multiprocessing import Pool

import numpy as np
import matplotlib.pyplot as plt


def hitung_prima(batas):
    """Banyaknya bilangan prima pada selang [a, b) dengan pembagian coba-coba."""
    a, b = batas
    return sum(all(n % d for d in range(2, int(n**0.5) + 1)) for n in range(max(a, 2), b))


def bagi_tugas(N, bagian):
    """Membagi [0, N) menjadi beberapa selang."""
    tepi = np.linspace(0, N, bagian + 1, dtype=int)
    return [(int(a), int(b)) for a, b in zip(tepi[:-1], tepi[1:])]


def amdahl(p, f):
    """Percepatan teoretis dengan p proses dan bagian paralel f."""
    return 1 / ((1 - f) + f / p)


if __name__ == '__main__':
    print("=== MULTIPROCESSING DASAR ===")
    N, inti = 200_000, os.cpu_count()
    t = time.perf_counter()
    seri = hitung_prima((0, N))
    t_seri = time.perf_counter() - t
    print(f"Seri: {seri} bilangan prima di bawah {N}, {t_seri:.2f} s")
    ps, cepat = [p for p in (1, 2, 4, 8) if p <= inti], []
    for p in ps:
        with Pool(p) as kolam:
            t = time.perf_counter()
            # Bagian lebih banyak daripada proses, agar beban merata
            hasil = sum(kolam.imap_unordered(hitung_prima, bagi_tugas(N, 8 * p)))
            dt = time.perf_counter() - t
        assert hasil == seri
        cepat.append(t_seri / dt)
        print(f"  {p} proses: {dt:.2f} s, percepatan {t_seri / dt:.2f}x")
    s = np.linspace(1, 16, 100)
    for f in (0.5, 0.9, 0.99):
        plt.plot(s, amdahl(s, f), label=f"Amdahl f = {f}")
    plt.plot(ps, cepat, "ko", label="Terukur")
    plt.xlabel("Jumlah proses")
    plt.ylabel("Percepatan")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()
