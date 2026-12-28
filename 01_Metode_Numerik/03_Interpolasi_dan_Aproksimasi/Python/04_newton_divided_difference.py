"""
Interpolasi Newton dengan Beda Terbagi (Divided Difference).

Polinomial ditulis bertahap:
    P(x) = f[x0] + f[x0,x1](x-x0) + f[x0,x1,x2](x-x0)(x-x1) + ...
dengan beda terbagi rekursif
    f[x_i..x_(i+k)] = (f[x_(i+1)..x_(i+k)] - f[x_i..x_(i+k-1)]) / (x_(i+k) - x_i).
Kelebihannya, titik data baru cukup menambah satu suku tanpa menghitung ulang.
"""
import numpy as np


def tanya(teks, bawaan):
    """Meminta masukan pengguna; tekan Enter untuk memakai nilai bawaan."""
    try:
        jawaban = input(f"{teks} [{bawaan}]: ").strip()
    except EOFError:
        print()
        jawaban = ""
    return type(bawaan)(jawaban) if jawaban else bawaan


def tabel_beda_terbagi(x_data, y_data):
    """
    Tabel beda terbagi n x n; elemen [i, k] = f[x_i, ..., x_(i+k)].
    Baris pertama adalah koefisien polinomial Newton.
    """
    x = np.asarray(x_data, dtype=float)
    if len(np.unique(x)) != len(x):
        raise ValueError("Nilai x_data tidak boleh ada yang sama.")
    n = len(x)
    T = np.zeros((n, n))
    T[:, 0] = y_data
    for k in range(1, n):
        for i in range(n - k):
            T[i, k] = (T[i + 1, k - 1] - T[i, k - 1]) / (x[i + k] - x[i])
    return T


def newton(x_data, y_data, x):
    """Nilai polinomial Newton di x, dihitung dengan perkalian bersarang."""
    koef = tabel_beda_terbagi(x_data, y_data)[0]
    hasil = np.full_like(np.asarray(x, dtype=float), koef[-1])
    for c, xi in zip(koef[-2::-1], x_data[-2::-1]):
        hasil = hasil * (x - xi) + c
    return hasil


if __name__ == '__main__':
    print("=== INTERPOLASI NEWTON (BEDA TERBAGI) ===")
    xd = [0.0, 1.0, 2.0, 4.0]
    yd = [1.0, 1.0, 2.0, 5.0]
    T = tabel_beda_terbagi(xd, yd)
    print("   x      " + "".join(f"orde {k:<6d}" for k in range(len(xd))))
    for i, baris in enumerate(T):
        print(f"{xd[i]:5.1f}  " + " ".join(f"{v:10.5f}" for v in baris[:len(xd) - i]))
    x = tanya("Titik yang dicari", 3.0)
    print(f"P({x}) = {newton(xd, yd, x):.8f}")
    print(f"Pembanding np.polyfit: {np.polyval(np.polyfit(xd, yd, 3), x):.8f}")
