"""
Metode Bisection (Bagi Dua) untuk mencari akar f(x) = 0.

Bila f kontinu dan f(a) f(b) < 0, teorema nilai antara menjamin ada akar di
[a, b]. Interval dibelah dua berulang kali dan bagian yang memuat pergantian
tanda dipertahankan. Setelah n langkah, galatnya paling besar (b - a) / 2^(n+1),
sehingga jumlah langkah yang dibutuhkan bisa dihitung di muka. Metode ini lambat
(orde 1) tetapi selalu konvergen.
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


def bisection(f, a, b, tol=1e-10, maks_iter=200, verbose=False):
    """
    Mencari akar f pada interval [a, b].

    Parameter:
        f (callable)   : fungsi kontinu satu variabel.
        a, b (float)   : batas interval dengan f(a) dan f(b) berlawanan tanda.
        tol (float)    : setengah lebar interval maksimum saat berhenti.
    Kembalian:
        tuple (akar, jumlah_iterasi).
    """
    fa, fb = f(a), f(b)
    if fa == 0:
        return a, 0
    if fb == 0:
        return b, 0
    if fa * fb > 0:
        raise ValueError("f(a) dan f(b) harus berlawanan tanda.")
    if verbose:
        print(f"{'n':>3} {'a':>14} {'b':>14} {'c':>14} {'f(c)':>12}")
    for k in range(1, maks_iter + 1):
        c = a + (b - a) / 2
        fc = f(c)
        if verbose:
            print(f"{k:3d} {a:14.9f} {b:14.9f} {c:14.9f} {fc:12.3e}")
        if fc == 0 or abs(b - a) / 2 < tol:
            return c, k
        if fa * fc < 0:
            b = c
        else:
            a, fa = c, fc
    raise RuntimeError("Belum mencapai toleransi dalam batas iterasi.")


if __name__ == '__main__':
    print("=== METODE BISECTION ===")
    ekspresi = tanya("f(x)", "x**3 - x - 2")
    a, b = tanya("Batas bawah a", 1.0), tanya("Batas atas b", 2.0)
    tol = tanya("Toleransi", 1e-8)
    f = buat_fungsi(ekspresi)
    print(f"Perkiraan jumlah langkah: {int(np.ceil(np.log2(abs(b - a) / tol)))}")
    akar, n = bisection(f, a, b, tol, verbose=True)
    print(f"\nAkar = {akar:.10f} setelah {n} iterasi, f(akar) = {f(akar):.2e}")
