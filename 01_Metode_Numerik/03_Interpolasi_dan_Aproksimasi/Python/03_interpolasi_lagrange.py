"""
Interpolasi Lagrange.

Polinomial interpolasi ditulis langsung tanpa menyelesaikan SPL:
    P(x) = sum_i y_i L_i(x),   L_i(x) = prod_{j != i} (x - x_j) / (x_i - x_j)
Basis L_i bernilai 1 di x_i dan 0 di titik data lain. Bentuk barisentrisnya,
    P(x) = [sum w_i y_i / (x - x_i)] / [sum w_i / (x - x_i)],
menghasilkan nilai yang sama, lebih stabil, dan hanya O(n) per titik.
"""
import numpy as np
import matplotlib.pyplot as plt


def tanya(teks, bawaan):
    """Meminta masukan pengguna; tekan Enter untuk memakai nilai bawaan."""
    try:
        jawaban = input(f"{teks} [{bawaan}]: ").strip()
    except EOFError:
        print()
        jawaban = ""
    return type(bawaan)(jawaban) if jawaban else bawaan


def basis_lagrange(x_data, i, x):
    """Nilai polinomial basis L_i(x)."""
    hasil = np.ones_like(np.asarray(x, dtype=float))
    for j, xj in enumerate(x_data):
        if j != i:
            hasil = hasil * (x - xj) / (x_data[i] - xj)
    return hasil


def lagrange(x_data, y_data, x, verbose=False):
    """
    Nilai polinomial Lagrange di x (skalar atau array).

    Parameter:
        x_data, y_data : titik data dengan x_data saling berbeda.
        verbose (bool) : cetak kontribusi setiap suku (untuk x skalar).
    """
    if len(set(x_data)) != len(x_data):
        raise ValueError("Nilai x_data tidak boleh ada yang sama.")
    total = np.zeros_like(np.asarray(x, dtype=float))
    for i, yi in enumerate(y_data):
        L = basis_lagrange(x_data, i, x)
        if verbose:
            print(f"  L_{i}({x}) = {L: .6f},  y_{i} L_{i} = {yi * L: .6f}")
        total = total + yi * L
    return total


def lagrange_barisentris(x_data, y_data, x):
    """Interpolasi Lagrange bentuk barisentris di satu titik x."""
    x_data, y_data = np.asarray(x_data, dtype=float), np.asarray(y_data, dtype=float)
    selisih = x - x_data
    if np.any(selisih == 0):
        return float(y_data[np.argmax(selisih == 0)])
    w = 1 / np.prod(x_data[:, None] - x_data[None, :] + np.eye(len(x_data)), axis=1)
    return float(np.sum(w * y_data / selisih) / np.sum(w / selisih))


if __name__ == '__main__':
    print("=== INTERPOLASI LAGRANGE ===")
    xd, yd = [1.0, 2.0, 4.0, 5.0], [np.log(v) for v in (1, 2, 4, 5)]
    x = tanya("Perkirakan ln(x) di x", 3.0)
    p = lagrange(xd, yd, x, verbose=True)
    print(f"P({x}) = {p:.8f}, barisentris = {lagrange_barisentris(xd, yd, x):.8f}")
    print(f"ln({x}) = {np.log(x):.8f}, galat = {abs(p - np.log(x)):.2e}")

    xs = np.linspace(0.8, 5.2, 300)
    plt.plot(xs, np.log(xs), "k", label="ln x")
    plt.plot(xs, lagrange(xd, yd, xs), "--", label="P(x)")
    plt.plot(xd, yd, "o", label="Data")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()
