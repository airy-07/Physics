"""
Metode Secant (Tali Busur) untuk mencari akar f(x) = 0.

Turunan pada Newton-Raphson diganti kemiringan garis melalui dua titik terakhir:
    x_(n+1) = x_n - f(x_n) (x_n - x_(n-1)) / (f(x_n) - f(x_(n-1)))
Orde konvergensinya rasio emas, sekitar 1,618. Setiap iterasi hanya butuh satu
evaluasi f baru, sehingga sering lebih hemat daripada Newton-Raphson.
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


def secant(f, x0, x1, tol=1e-12, maks_iter=100, verbose=False):
    """
    Mencari akar f dari dua tebakan awal x0 dan x1 (tidak harus mengapit akar).

    Kembalian:
        tuple (akar, daftar semua iterasi).
    """
    if x0 == x1:
        raise ValueError("x0 dan x1 harus berbeda.")
    f0, f1 = f(x0), f(x1)
    riwayat = [x0, x1]
    for k in range(1, maks_iter + 1):
        if f1 == 0:
            return x1, riwayat
        if f1 == f0:
            raise ZeroDivisionError("f(x_n) = f(x_(n-1)): garis tali busur mendatar.")
        x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
        if verbose:
            print(f"{k:3d}  x = {x2:.12f}  f(x) = {f(x2):.3e}")
        riwayat.append(x2)
        if abs(x2 - x1) < tol * (1 + abs(x2)):
            return x2, riwayat
        x0, f0, x1, f1 = x1, f1, x2, f(x2)
    raise RuntimeError("Metode secant tidak konvergen.")


if __name__ == '__main__':
    print("=== METODE SECANT ===")
    f = buat_fungsi(tanya("f(x)", "cos(x) - x"))
    akar, riwayat = secant(f, tanya("x0", 0.0), tanya("x1", 1.0), verbose=True)
    print(f"\nAkar = {akar:.14f}, f(akar) = {f(akar):.2e}")
    # Orde p ditaksir dari e_(n+1) ~ C e_n^p
    e = [abs(x - akar) for x in riwayat]
    e = [v for v in e if v > 1e-13]
    if len(e) >= 3:
        print(f"Taksiran orde konvergensi: {np.log(e[-1] / e[-2]) / np.log(e[-2] / e[-3]):.2f} (teori 1,62)")
