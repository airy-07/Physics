"""
Vektorisasi NumPy.

Operasi pada seluruh array dijalankan oleh kode C yang terkompilasi, jauh lebih cepat
daripada perulangan Python. Teknik utama:
- irisan (slicing) untuk operasi tetangga, misalnya beda hingga
- broadcasting untuk operasi semua pasangan
- mask boolean sebagai pengganti if
"""
import time

import numpy as np
import matplotlib.pyplot as plt


def laplacian_loop(u):
    """Laplacian 5 titik dengan perulangan."""
    hasil = np.zeros_like(u)
    for i in range(1, u.shape[0] - 1):
        for j in range(1, u.shape[1] - 1):
            hasil[i, j] = u[i + 1, j] + u[i - 1, j] + u[i, j + 1] + u[i, j - 1] - 4 * u[i, j]
    return hasil


def laplacian_vektor(u):
    """Laplacian 5 titik dengan irisan array."""
    hasil = np.zeros_like(u)
    hasil[1:-1, 1:-1] = u[2:, 1:-1] + u[:-2, 1:-1] + u[1:-1, 2:] + u[1:-1, :-2] - 4 * u[1:-1, 1:-1]
    return hasil


def energi_loop(r):
    """Energi Coulomb semua pasangan dengan perulangan."""
    E = 0.0
    for i in range(len(r)):
        for j in range(i + 1, len(r)):
            E += 1 / np.sqrt((r[i, 0] - r[j, 0])**2 + (r[i, 1] - r[j, 1])**2 + (r[i, 2] - r[j, 2])**2)
    return E


def energi_vektor(r):
    """Energi Coulomb semua pasangan dengan broadcasting."""
    d = np.sqrt(np.sum((r[:, None] - r[None])**2, axis=-1))
    return np.sum(1 / d[np.triu_indices(len(r), 1)])


def waktu(f, x, ulang=3):
    """Waktu tercepat dari beberapa ulangan."""
    catat = []
    for _ in range(ulang):
        t = time.perf_counter()
        f(x)
        catat.append(time.perf_counter() - t)
    return min(catat)


if __name__ == '__main__':
    print("=== VEKTORISASI NUMPY ===")
    rng = np.random.default_rng(0)
    kasus = (("Laplacian", laplacian_loop, laplacian_vektor, [rng.random((n, n)) for n in (20, 60, 200, 400)]),
             ("Energi Coulomb", energi_loop, energi_vektor, [rng.random((n, 3)) for n in (20, 60, 200, 400)]))
    fig, ax = plt.subplots(1, 2, figsize=(10, 4), layout="constrained")
    for a, (nama, lambat, cepat, data) in zip(ax, kasus):
        assert np.allclose(lambat(data[0]), cepat(data[0]))
        t = np.array([(waktu(lambat, d), waktu(cepat, d)) for d in data])
        print(f"  {nama:14s} N = {len(data[-1])}: perulangan {t[-1, 0] * 1000:.1f} ms, vektor {t[-1, 1] * 1000:.2f} ms, "
              f"{t[-1, 0] / t[-1, 1]:.0f}x lebih cepat")
        a.loglog([len(d) for d in data], t, "o-", label=["Perulangan", "Vektor"])
        a.set(xlabel="N", ylabel="Waktu (s)", title=nama)
        a.legend()
        a.grid(alpha=0.3)
    x = rng.normal(size=5)
    print("  Mask boolean: np.where(x > 0, x, 0) =", np.round(np.where(x > 0, x, 0), 2))
    plt.show()
