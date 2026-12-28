"""
Metode Regula Falsi (Posisi Palsu) untuk mencari akar f(x) = 0.

Mirip bisection, tetapi titik baru diambil dari perpotongan garis lurus antara
(a, f(a)) dan (b, f(b)) dengan sumbu x:
    c = (a f(b) - b f(a)) / (f(b) - f(a))
Untuk fungsi cembung, salah satu ujung sering "macet" sehingga konvergensi
lambat. Varian Illinois mengatasinya dengan membagi dua nilai f pada ujung yang
macet, dan konvergensinya menjadi superlinier.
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


def regula_falsi(f, a, b, tol=1e-10, maks_iter=1000, illinois=True, verbose=False):
    """
    Mencari akar f pada [a, b] dengan f(a) f(b) < 0.

    Parameter:
        illinois (bool): True memakai modifikasi Illinois, False versi klasik.
    Kembalian:
        tuple (akar, jumlah_iterasi). Berhenti bila perubahan c atau |f(c)| < tol.
    """
    fa, fb = f(a), f(b)
    if fa * fb > 0:
        raise ValueError("f(a) dan f(b) harus berlawanan tanda.")
    if fa == 0 or fb == 0:
        return (a if fa == 0 else b), 0
    sisi, c_lama = 0, a
    for k in range(1, maks_iter + 1):
        c = (a * fb - b * fa) / (fb - fa)
        fc = f(c)
        if verbose:
            print(f"{k:3d}  a = {a:.8f}  b = {b:.8f}  c = {c:.10f}  f(c) = {fc:.3e}")
        if abs(fc) < tol or abs(c - c_lama) < tol:
            return c, k
        if fc * fb > 0:              # akar di [a, c]
            b, fb = c, fc
            if illinois and sisi == -1:
                fa /= 2              # ujung a macet dua kali berturut-turut
            sisi = -1
        else:                        # akar di [c, b]
            a, fa = c, fc
            if illinois and sisi == 1:
                fb /= 2
            sisi = 1
        c_lama = c
    raise RuntimeError("Regula falsi tidak konvergen dalam batas iterasi.")


if __name__ == '__main__':
    print("=== METODE REGULA FALSI ===")
    f = buat_fungsi(tanya("f(x)", "x**10 - 1"))
    a, b = tanya("Batas bawah a", 0.0), tanya("Batas atas b", 1.3)
    akar, n = regula_falsi(f, a, b, verbose=True)
    akar_klasik, n_klasik = regula_falsi(f, a, b, illinois=False)
    print(f"\nIllinois : akar = {akar:.10f} ({n} iterasi)")
    print(f"Klasik   : akar = {akar_klasik:.10f} ({n_klasik} iterasi)")
