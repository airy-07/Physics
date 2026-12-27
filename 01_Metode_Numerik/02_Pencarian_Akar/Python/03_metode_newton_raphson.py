"""
Metode Newton-Raphson untuk mencari akar f(x) = 0.

Fungsi didekati dengan garis singgung di x_n, lalu perpotongannya dengan sumbu x
menjadi tebakan berikutnya:
    x_(n+1) = x_n - f(x_n) / f'(x_n)
Di dekat akar sederhana konvergensinya kuadratik: jumlah angka benar kira-kira
berlipat dua setiap iterasi. Metode dapat gagal bila f'(x) mendekati nol atau
tebakan awal terlalu jauh.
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


def newton_raphson(f, x0, df=None, tol=1e-12, maks_iter=100, verbose=False):
    """
    Mencari akar f mulai dari tebakan x0.

    Parameter:
        f (callable)  : fungsi satu variabel.
        x0 (float)    : tebakan awal.
        df (callable) : turunan f. Bila None, dipakai beda pusat.
        tol (float)   : berhenti bila |x_(n+1) - x_n| < tol (1 + |x|).
    Kembalian:
        tuple (akar, daftar semua iterasi x_n).
    """
    if df is None:
        def df(x):
            h = 6e-6 * max(1.0, abs(x))
            return (f(x + h) - f(x - h)) / (2 * h)
    x, riwayat = float(x0), [float(x0)]
    for k in range(1, maks_iter + 1):
        fx, turunan = f(x), df(x)
        if fx == 0:
            return x, riwayat
        if turunan == 0:
            raise ZeroDivisionError(f"Turunan nol di x = {x}. Coba tebakan lain.")
        x_baru = x - fx / turunan
        if verbose:
            print(f"{k:3d}  x = {x:.12f}  f = {fx: .3e}  f' = {turunan: .4f}  x_baru = {x_baru:.12f}")
        riwayat.append(x_baru)
        if abs(x_baru - x) < tol * (1 + abs(x_baru)):
            return x_baru, riwayat
        x = x_baru
    raise RuntimeError("Newton-Raphson tidak konvergen. Coba tebakan awal lain.")


if __name__ == '__main__':
    print("=== METODE NEWTON-RAPHSON ===")
    f = buat_fungsi(tanya("f(x)", "x**2 - 2"))
    akar, riwayat = newton_raphson(f, tanya("Tebakan awal x0", 1.0), verbose=True)
    print(f"\nAkar = {akar:.14f}, f(akar) = {f(akar):.2e}")
    print("Galat tiap iterasi:", " ".join(f"{abs(x - akar):.1e}" for x in riwayat[:-1]))

    print("\nPenerapan fisika: persamaan Kepler M = E - e sin E (M = 1.0, e = 0.6)")
    E, _ = newton_raphson(lambda E: E - 0.6 * np.sin(E) - 1.0, 1.0, lambda E: 1 - 0.6 * np.cos(E))
    print(f"Anomali eksentrik E = {E:.10f} rad")
