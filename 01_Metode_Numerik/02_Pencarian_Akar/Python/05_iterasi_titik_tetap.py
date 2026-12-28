"""
Iterasi Titik Tetap: menyelesaikan x = g(x) dengan x_(n+1) = g(x_n).

Persamaan f(x) = 0 ditulis ulang menjadi x = g(x). Iterasi konvergen bila
|g'(x)| < 1 di sekitar titik tetap, dan galatnya mengecil dengan faktor |g'|
setiap langkah. Bentuk g menentukan hasilnya: f yang sama dapat menghasilkan g
yang konvergen maupun divergen. Percepatan Aitken/Steffensen,
    x' = x - (g(x) - x)^2 / (g(g(x)) - 2 g(x) + x),
membuat konvergensinya kuadratik.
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


def buat_fungsi(ekspresi, variabel="x"):
    """Mengubah teks seperti 'x**2 - exp(-x)' menjadi fungsi Python (memakai NumPy)."""
    nama = {k: getattr(np, k) for k in ("sin", "cos", "tan", "exp", "log", "sqrt", "abs", "pi", "e")}
    kode = compile(ekspresi, "<ekspresi>", "eval")
    peubah = [v.strip() for v in variabel.split(",")]
    return lambda *nilai: eval(kode, {"__builtins__": {}}, {**nama, **dict(zip(peubah, nilai))})


def titik_tetap(g, x0, tol=1e-10, maks_iter=500, steffensen=False, verbose=False):
    """
    Mencari titik tetap g mulai dari x0.

    Parameter:
        steffensen (bool): aktifkan percepatan Aitken/Steffensen.
    Kembalian:
        tuple (titik_tetap, jumlah_iterasi).
    """
    x = float(x0)
    for k in range(1, maks_iter + 1):
        x1 = g(x)
        if steffensen:
            x2 = g(x1)
            penyebut = x2 - 2 * x1 + x
            x_baru = x2 if penyebut == 0 else x - (x1 - x)**2 / penyebut
        else:
            x_baru = x1
        if verbose:
            print(f"{k:3d}  x = {x_baru:.12f}  perubahan = {abs(x_baru - x):.3e}")
        if not np.isfinite(x_baru) or abs(x_baru) > 1e12:
            raise RuntimeError("Iterasi divergen: |g'(x)| kemungkinan lebih dari 1.")
        if abs(x_baru - x) < tol:
            return x_baru, k
        x = x_baru
    raise RuntimeError("Iterasi titik tetap tidak konvergen.")


if __name__ == '__main__':
    print("=== ITERASI TITIK TETAP ===")
    g = buat_fungsi(tanya("g(x) dari x = g(x)", "exp(-x)"))
    x0 = tanya("Tebakan awal x0", 0.5)
    x, n = titik_tetap(g, x0, verbose=True)
    xs, ns = titik_tetap(g, x0, steffensen=True)
    h = 1e-6
    print(f"\nTitik tetap = {x:.10f} ({n} iterasi), dengan Steffensen {xs:.10f} ({ns} iterasi)")
    print(f"|g'(x)| di titik tetap = {abs(g(x + h) - g(x - h)) / (2 * h):.4f} (harus < 1)")
