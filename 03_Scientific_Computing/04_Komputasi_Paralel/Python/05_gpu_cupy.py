"""
Komputasi GPU dengan CuPy.

CuPy meniru antarmuka NumPy tetapi berjalan pada GPU NVIDIA. Kode ditulis satu kali
dengan nama modul `xp`, yang menunjuk ke CuPy bila tersedia atau NumPy bila tidak.
Hal yang perlu diperhatikan:
- memindahkan data CPU <-> GPU itu lambat, jadi lakukan seminimal mungkin
- GPU bekerja asinkron: panggil sinkronisasi sebelum mengukur waktu
- GPU baru unggul untuk array besar
Pemasangan (opsional): pip install cupy-cuda12x, sesuaikan dengan versi CUDA.
"""
import time

import numpy as np
import matplotlib.pyplot as plt

try:
    import cupy as xp
    ADA_GPU = xp.cuda.runtime.getDeviceCount() > 0
except Exception:                               # CuPy tidak terpasang atau GPU tidak ada
    ADA_GPU = False
if not ADA_GPU:
    xp = np


def ke_cpu(a):
    """Menyalin array ke memori CPU."""
    return a.get() if ADA_GPU else a


def sinkron():
    """Menunggu semua pekerjaan GPU selesai (tidak berbuat apa-apa pada CPU)."""
    if ADA_GPU:
        xp.cuda.Stream.null.synchronize()


def difusi(u, r, langkah):
    """Difusi 2D eksplisit pada batas periodik; r = D dt/dx^2 <= 0,25."""
    for _ in range(langkah):
        u = u + r * (xp.roll(u, 1, 0) + xp.roll(u, -1, 0) + xp.roll(u, 1, 1) + xp.roll(u, -1, 1) - 4 * u)
    return u


if __name__ == '__main__':
    print("=== KOMPUTASI GPU DENGAN CUPY ===")
    print("Perangkat:", "GPU (CuPy)" if ADA_GPU else "CPU (CuPy atau GPU tidak ditemukan, memakai NumPy)")
    for n in (128, 512, 1024):
        s = xp.arange(n) - n // 2
        u0 = xp.exp(-(s[:, None]**2 + s[None, :]**2) / (2 * 8.0**2))
        difusi(u0, 0.2, 1)
        sinkron()
        t = time.perf_counter()
        u = difusi(u0, 0.2, 50)
        sinkron()
        print(f"  Kisi {n:4d} x {n:4d}: 50 langkah {1000 * (time.perf_counter() - t):.1f} ms")
    var = float(xp.sum(u * s[None, :]**2) / xp.sum(u))
    print(f"Varians setelah 50 langkah = {var:.4f} (teori 64 + 2 r n = {64 + 2 * 0.2 * 50:.4f})")
    p = ke_cpu(u)[n // 2 - 50:n // 2 + 50, n // 2 - 50:n // 2 + 50]
    plt.imshow(p, cmap="inferno")
    plt.colorbar(label="u")
    plt.show()
