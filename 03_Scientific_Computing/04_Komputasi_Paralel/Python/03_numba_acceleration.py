"""
Percepatan dengan Numba.

Dekorator @njit menerjemahkan fungsi Python menjadi kode mesin saat pertama dipanggil.
Paling berguna untuk perulangan yang sulit divektorkan. prange dengan parallel=True
membagi perulangan ke beberapa utas. Panggilan pertama lambat karena ada kompilasi,
jadi ukurlah waktu pada panggilan kedua.
"""
import time

import numpy as np
import matplotlib.pyplot as plt
from numba import njit, prange


def mandelbrot_python(xs, ys, maks):
    """Jumlah iterasi sebelum z = z^2 + c lepas (Python biasa)."""
    hasil = np.zeros((len(ys), len(xs)), dtype=np.int64)
    for i in range(len(ys)):
        for j in range(len(xs)):
            a = b = 0.0
            n = 0
            while n < maks and a * a + b * b <= 4:
                a, b = a * a - b * b + xs[j], 2 * a * b + ys[i]
                n += 1
            hasil[i, j] = n
    return hasil


mandelbrot_numba = njit(mandelbrot_python)


@njit(parallel=True)
def mandelbrot_paralel(xs, ys, maks):
    """Versi multi-utas: tiap baris gambar dihitung terpisah."""
    hasil = np.zeros((len(ys), len(xs)), dtype=np.int64)
    for i in prange(len(ys)):
        for j in range(len(xs)):
            a = b = 0.0
            n = 0
            while n < maks and a * a + b * b <= 4:
                a, b = a * a - b * b + xs[j], 2 * a * b + ys[i]
                n += 1
            hasil[i, j] = n
    return hasil


def waktu(f, *arg):
    """Menjalankan f dan mengembalikan (hasil, detik)."""
    t = time.perf_counter()
    hasil = f(*arg)
    return hasil, time.perf_counter() - t


if __name__ == '__main__':
    print("=== PERCEPATAN NUMBA ===")
    kisi = lambda n: (np.linspace(-2, 0.6, n), np.linspace(-1.3, 1.3, n))
    acuan, t_py = waktu(mandelbrot_python, *kisi(150), 100)
    _, t_kompilasi = waktu(mandelbrot_numba, *kisi(150), 100)
    cepat, t_nb = waktu(mandelbrot_numba, *kisi(150), 100)
    assert np.array_equal(acuan, cepat)
    print(f"Python biasa     : {t_py * 1000:8.1f} ms")
    print(f"Numba, pertama   : {t_kompilasi * 1000:8.1f} ms (termasuk kompilasi)")
    print(f"Numba, berikutnya: {t_nb * 1000:8.1f} ms ({t_py / t_nb:.0f}x lebih cepat)")
    mandelbrot_paralel(*kisi(10), 10)
    besar, t1 = waktu(mandelbrot_numba, *kisi(800), 200)
    paralel, t2 = waktu(mandelbrot_paralel, *kisi(800), 200)
    assert np.array_equal(besar, paralel)
    print(f"Kisi 800 x 800: satu utas {t1 * 1000:.0f} ms, paralel {t2 * 1000:.0f} ms")
    plt.imshow(np.log(besar), extent=[-2, 0.6, -1.3, 1.3], origin="lower", cmap="magma")
    plt.xlabel("Re c")
    plt.ylabel("Im c")
    plt.title("Himpunan Mandelbrot")
    plt.show()
