"""
Integrasi Romberg: aturan trapesium + ekstrapolasi Richardson.

Kolom pertama tabel berisi trapesium dengan n = 1, 2, 4, ... Kolom berikutnya:
    R[i,j] = R[i,j-1] + (R[i,j-1] - R[i-1,j-1]) / (4^j - 1)
Kolom kedua setara Simpson 1/3, kolom ketiga setara Boole. Titik lama dipakai lagi
sehingga setiap baris hanya mengevaluasi titik tengah yang baru.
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


def romberg(f, a, b, tol=1e-12, maks_baris=20):
    """
    Integral f dari a ke b.

    Kembalian:
        tuple (nilai integral, tabel sebagai daftar baris).
    """
    h = b - a
    tabel = [[h * (f(a) + f(b)) / 2]]
    for i in range(1, maks_baris):
        h /= 2
        tengah = sum(f(a + (2 * k - 1) * h) for k in range(1, 2**(i - 1) + 1))
        baris = [tabel[-1][0] / 2 + h * tengah]
        for j in range(1, i + 1):
            baris.append(baris[-1] + (baris[-1] - tabel[-1][j - 1]) / (4**j - 1))
        tabel.append(baris)
        # minimal 4 baris agar tidak berhenti karena kebetulan (mis. fungsi periodik)
        if i >= 4 and abs(baris[-1] - tabel[-2][-1]) <= tol * max(1.0, abs(baris[-1])):
            return baris[-1], tabel
    raise RuntimeError("Romberg belum mencapai toleransi.")


if __name__ == '__main__':
    print("=== INTEGRASI ROMBERG ===")
    f = buat_fungsi(tanya("f(x)", "4/(1 + x**2)"))
    a, b = tanya("Batas bawah", 0.0), tanya("Batas atas", 1.0)
    I, tabel = romberg(f, a, b)
    print("\nTabel Romberg:")
    for baris in tabel:
        print("  " + "  ".join(f"{v:.10f}" for v in baris[:6]))
    print(f"\nIntegral = {I:.14f} dengan {2**(len(tabel) - 1) + 1} evaluasi fungsi")
    print(f"(Untuk contoh bawaan nilainya pi = {np.pi:.14f})")
