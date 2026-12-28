"""
Pencarian Rasio Emas (Golden Section Search) untuk minimum fungsi satu variabel.

Untuk fungsi unimodal pada [a, b], dua titik dalam ditempatkan dengan rasio
1/phi = (sqrt(5) - 1)/2 ~ 0,618. Setiap langkah membuang 38,2% interval dan satu
titik lama dapat dipakai lagi, jadi hanya perlu satu evaluasi baru. Tidak memerlukan
turunan. Ketelitian x dibatasi sekitar sqrt(eps) ~ 1e-8.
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

INV_PHI = (np.sqrt(5) - 1) / 2


def golden_section(f, a, b, tol=1e-8, verbose=False):
    """
    Minimum f pada [a, b]. Untuk maksimum, pakai -f.

    Kembalian:
        tuple (x minimum, jumlah iterasi).
    """
    if a >= b:
        raise ValueError("Batas harus memenuhi a < b.")
    c, d = b - INV_PHI * (b - a), a + INV_PHI * (b - a)
    fc, fd = f(c), f(d)
    n = 0
    while b - a > tol:
        n += 1
        if fc < fd:                     # minimum di [a, d]
            b, d, fd = d, c, fc
            c = b - INV_PHI * (b - a)
            fc = f(c)
        else:                           # minimum di [c, b]
            a, c, fc = c, d, fd
            d = a + INV_PHI * (b - a)
            fd = f(d)
        if verbose and n <= 10:
            print(f"  {n:2d}  [{a:.6f}, {b:.6f}]  lebar = {b - a:.6f}")
    return (a + b) / 2, n


if __name__ == '__main__':
    print("=== GOLDEN SECTION SEARCH ===")
    f = buat_fungsi(tanya("f(x)", "x**2 - 4*x + 7"))
    x, n = golden_section(f, tanya("a", 0.0), tanya("b", 5.0), verbose=True)
    print(f"Minimum x = {x:.8f}, f(x) = {f(x):.8f}, {n} iterasi")
    # Sudut lemparan terjauh dari ketinggian h: g = 9,8 m/s^2, v = 20 m/s, h = 10 m
    jarak = lambda s: 20 * np.cos(s) / 9.8 * (20 * np.sin(s) + np.sqrt((20 * np.sin(s))**2 + 2 * 9.8 * 10))
    s, _ = golden_section(lambda s: -jarak(s), 0, np.pi / 2)
    eksak = np.arctan(20 / np.sqrt(20**2 + 2 * 9.8 * 10))
    print(f"\nLemparan dari ketinggian 10 m: sudut terbaik {np.degrees(s):.4f} derajat "
          f"(eksak {np.degrees(eksak):.4f}), jarak {jarak(s):.2f} m")
