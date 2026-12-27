"""
Mencari SEMUA akar polinomial (real maupun kompleks) dengan metode Durand-Kerner.

Untuk polinomial monik p(z) derajat n, semua tebakan akar diperbaiki bersamaan:
    z_i <- z_i - p(z_i) / prod_{j != i} (z_i - z_j)
Konvergensinya kuadratik untuk akar sederhana. Nilai p(z) dihitung dengan skema
Horner, yang hanya memerlukan n perkalian dan n penjumlahan.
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


def horner(koef, z):
    """Nilai polinomial di z; koef diurutkan dari pangkat tertinggi."""
    hasil = 0
    for c in koef:
        hasil = hasil * z + c
    return hasil


def akar_polinomial(koef, tol=1e-13, maks_iter=1000):
    """
    Semua akar polinomial koef[0] z^n + ... + koef[n] = 0.

    Parameter:
        koef (list) : koefisien dari pangkat tertinggi ke konstanta.
    Kembalian:
        ndarray kompleks berisi n akar, terurut menurut bagian real.
    """
    koef = np.trim_zeros(np.array(koef, dtype=complex), "f")
    if len(koef) < 2:
        raise ValueError("Derajat polinomial minimal 1.")
    koef = koef / koef[0]
    n = len(koef) - 1
    # Tebakan awal tersebar pada lingkaran yang pasti melingkupi semua akar
    radius = 1 + np.max(np.abs(koef[1:]))
    z = radius * np.exp(2j * np.pi * np.arange(n) / n + 0.4j)
    for _ in range(maks_iter):
        selisih = z[:, None] - z[None, :] + np.eye(n)  # diagonal menjadi 1
        koreksi = horner(koef, z) / np.prod(selisih, axis=1)
        z = z - koreksi
        if np.max(np.abs(koreksi)) < tol * (1 + np.max(np.abs(z))):
            break
    else:
        raise RuntimeError("Durand-Kerner tidak konvergen (mungkin ada akar kembar).")
    z.imag[np.abs(z.imag) < 1e-10 * (1 + np.abs(z))] = 0.0
    return z[np.lexsort((z.imag, np.round(z.real, 10)))]


if __name__ == '__main__':
    print("=== AKAR POLINOMIAL (DURAND-KERNER) ===")
    koef = [float(v) for v in tanya("Koefisien dari pangkat tertinggi", "1 -6 11 -6").split()]
    for k in (koef, [1, 0, 0, -1], [1, 2, 5]):
        print(f"\nKoefisien {k}")
        for z in akar_polinomial(k):
            print(f"  z = {z.real: .10f} {z.imag:+.10f}i   |p(z)| = {abs(horner(k, z)):.1e}")
