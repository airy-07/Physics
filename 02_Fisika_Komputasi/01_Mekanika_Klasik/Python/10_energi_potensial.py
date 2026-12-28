"""
Energi Potensial, Gaya, dan Kestabilan Titik Setimbang.

    F(x) = -dU/dx
Titik setimbang: dU/dx = 0. Stabil bila d2U/dx2 > 0, tidak stabil bila < 0.
Getaran kecil di sekitar titik stabil: w = sqrt(U''(x0)/m).
Contoh: sumur ganda U = x^4/4 - x^2/2 dan potensial Lennard-Jones.
"""
import numpy as np
import matplotlib.pyplot as plt


def gaya(U, x, h=1e-5):
    """Gaya F = -dU/dx dengan beda pusat."""
    return -(U(x + h) - U(x - h)) / (2 * h)


def titik_setimbang(U, a, b, n=2001):
    """
    Mencari semua titik setimbang pada (a, b).

    Kembalian:
        daftar (x0, U''(x0), 'stabil' / 'tidak stabil').
    """
    x = np.linspace(a, b, n) + 1e-9          # geser sedikit agar akar tidak tepat di kisi
    F = gaya(U, x)
    hasil = []
    for i in np.where(F[:-1] * F[1:] < 0)[0]:
        kiri, kanan = x[i], x[i + 1]
        for _ in range(60):                  # bisection
            c = (kiri + kanan) / 2
            if gaya(U, kiri) * gaya(U, c) <= 0:
                kanan = c
            else:
                kiri = c
        c = (kiri + kanan) / 2
        d2 = (U(c + 1e-4) - 2 * U(c) + U(c - 1e-4)) / 1e-8
        hasil.append((c, d2, "stabil" if d2 > 0 else "tidak stabil"))
    return hasil


if __name__ == '__main__':
    print("=== ENERGI POTENSIAL ===")
    kasus = [("Sumur ganda", lambda x: x**4 / 4 - x**2 / 2, -2, 2),
             ("Lennard-Jones", lambda r: 4 * (r**-12.0 - r**-6.0), 0.95, 2.5)]
    fig, ax = plt.subplots(1, 2, figsize=(10, 4))
    for s, (nama, U, a, b) in zip(ax, kasus):
        print(f"\n{nama}:")
        x = np.linspace(a, b, 400)
        s.plot(x, U(x), label="U(x)")
        s.plot(x, np.clip(gaya(U, x), -3, 3), "--", label="F(x)")
        for x0, d2, jenis in titik_setimbang(U, a, b):
            ket = f", ω getaran kecil = {np.sqrt(d2):.4f}" if d2 > 0 else ""
            print(f"  x0 = {x0: .5f}: {jenis}{ket}")
            s.plot(x0, U(x0), "o" if d2 > 0 else "x", color="k")
        s.set(xlabel="x", title=nama)
        s.legend()
        s.grid(alpha=0.3)
    plt.show()
