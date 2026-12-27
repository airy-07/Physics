"""
Aturan Simpson 1/3 Komposit.

Setiap pasang subinterval didekati dengan parabola melalui tiga titik:
    I ~ h/3 [ f0 + 4 (f1 + f3 + ...) + 2 (f2 + f4 + ...) + fn ]
    galat = -(b - a) h^4 / 180 * f''''(xi)   , O(h^4)
Jumlah subinterval n harus genap. Hasilnya eksak untuk polinomial derajat <= 3.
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


def simpson_1_3(f, a, b, n=100):
    """Integral f dari a ke b dengan n subinterval (n genap, minimal 2)."""
    if n < 2 or n % 2:
        raise ValueError("n harus bilangan genap >= 2.")
    x = np.linspace(a, b, n + 1)
    y = f(x) * np.ones_like(x)
    return (b - a) / (3 * n) * (y[0] + 4 * np.sum(y[1:-1:2]) + 2 * np.sum(y[2:-1:2]) + y[-1])


if __name__ == '__main__':
    print("=== ATURAN SIMPSON 1/3 ===")
    f = buat_fungsi(tanya("f(x)", "sin(x)"))
    a, b = tanya("Batas bawah", 0.0), tanya("Batas atas", float(np.pi))
    acuan = simpson_1_3(f, a, b, 4096)
    print("\n    n        integral        galat      rasio")
    lama = None
    for n in (2, 4, 8, 16, 32, 64):
        I = simpson_1_3(f, a, b, n)
        galat = abs(I - acuan)
        print(f"{n:5d}  {I:.12f}  {galat:.3e}  {'' if not lama or not galat else f'{lama / galat:.2f}'}")
        lama = galat
    print("Rasio sekitar 16 menunjukkan galat O(h^4).")
