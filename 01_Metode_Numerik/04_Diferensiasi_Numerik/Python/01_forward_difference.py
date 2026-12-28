"""
Beda Maju (Forward Difference) untuk turunan pertama.

Dari deret Taylor f(x+h) = f(x) + h f'(x) + h^2/2 f''(x) + ... diperoleh
    f'(x) = [f(x+h) - f(x)] / h - (h/2) f''(xi),
jadi galat pemotongannya O(h). Rumus tiga titik mencapai O(h^2):
    f'(x) = [-3 f(x) + 4 f(x+h) - f(x+2h)] / (2h).
Berguna di tepi kiri data atau saat nilai di x-h tidak tersedia.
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


def beda_maju(f, x, h=1e-8):
    """Turunan pertama f di x dengan beda maju dua titik, galat O(h)."""
    return (f(x + h) - f(x)) / h


def beda_maju_3titik(f, x, h=1e-5):
    """Turunan pertama f di x dengan beda maju tiga titik, galat O(h^2)."""
    return (-3 * f(x) + 4 * f(x + h) - f(x + 2 * h)) / (2 * h)


if __name__ == '__main__':
    print("=== BEDA MAJU ===")
    f = buat_fungsi(tanya("f(x)", "exp(x)"))
    df = buat_fungsi(tanya("f'(x) eksak", "exp(x)"))
    x = tanya("Titik x", 1.0)
    print(f"\nNilai eksak f'({x}) = {df(x):.12f}")
    print("     h        galat 2 titik   galat 3 titik")
    for k in range(1, 13, 1):
        h = 10.0**-k
        print(f"{h:8.0e}   {abs(beda_maju(f, x, h) - df(x)):13.3e}   {abs(beda_maju_3titik(f, x, h) - df(x)):13.3e}")
    print("\nGalat mengecil dulu (pemotongan), lalu membesar lagi (pembulatan).")
