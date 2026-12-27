"""
Aturan Trapesium Komposit.

Luas di bawah kurva didekati dengan n trapesium selebar h = (b - a)/n:
    I ~ h [ f(x0)/2 + f(x1) + ... + f(x_(n-1)) + f(x_n)/2 ]
    galat = -(b - a) h^2 / 12 * f''(xi)   , O(h^2)
Menggandakan n memperkecil galat sekitar empat kali.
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


def trapesium(f, a, b, n=100):
    """
    Integral f dari a ke b dengan n subinterval.

    Parameter:
        f (callable) : fungsi yang menerima array NumPy.
        a, b (float) : batas integral.
        n (int)      : jumlah subinterval, n >= 1.
    """
    if n < 1:
        raise ValueError("n minimal 1.")
    x = np.linspace(a, b, n + 1)
    y = f(x) * np.ones_like(x)      # tetap benar untuk f konstan
    return (b - a) / n * (y[0] / 2 + np.sum(y[1:-1]) + y[-1] / 2)


def trapesium_data(x, y):
    """Integral dari data tabel (x_i, y_i); jarak x boleh tidak seragam."""
    x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    return float(np.sum(np.diff(x) * (y[1:] + y[:-1]) / 2))


if __name__ == '__main__':
    print("=== ATURAN TRAPESIUM ===")
    f = buat_fungsi(tanya("f(x)", "sin(x)"))
    a, b = tanya("Batas bawah", 0.0), tanya("Batas atas", float(np.pi))
    acuan = trapesium(f, a, b, 2**18)
    print("\n    n        integral        galat      rasio")
    lama = None
    for n in (4, 8, 16, 32, 64, 128):
        I = trapesium(f, a, b, n)
        galat = abs(I - acuan)
        print(f"{n:5d}  {I:.12f}  {galat:.3e}  {'' if not lama or not galat else f'{lama / galat:.2f}'}")
        lama = galat
    print("Rasio sekitar 4 menunjukkan galat O(h^2).")
    print("\nUsaha dari data gaya-perpindahan:",
          trapesium_data([0, 0.5, 1.0, 2.0], [0, 4, 7, 10]), "J")
