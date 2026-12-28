"""
Kapasitor Pelat Sejajar dan efek tepi.

Ideal: C = eps_r eps0 A / d ,  E = V/d ,  U = C V^2 / 2.
Pada pelat berukuran terbatas, medan "meluber" di tepi sehingga kapasitansi nyata lebih
besar. Di sini potensial 2D di sekitar dua pelat dihitung dengan persamaan Laplace (SOR),
lalu kapasitansi per panjang diperoleh dari energi medan: C' = 2 U' / V^2.
"""
import numpy as np
import matplotlib.pyplot as plt


def tanya(teks, bawaan):
    """Meminta masukan pengguna; tekan Enter untuk memakai nilai bawaan."""
    try:
        jawaban = input(f"{teks} [{bawaan}]: ").strip()
    except EOFError:
        print()
        jawaban = ""
    return type(bawaan)(jawaban) if jawaban else bawaan

EPS0 = 8.8541878128e-12


def kapasitansi_ideal(A, d, eps_r=1.0):
    """Kapasitansi (F) untuk luas A (m^2), jarak d (m), dan permitivitas relatif eps_r."""
    return eps_r * EPS0 * A / d


def potensial_2d(lebar, jarak, n=121, tol=1e-5):
    """
    Potensial di penampang dua pelat (+1/2 V dan -1/2 V) dalam kotak ditanahkan.

    Parameter:
        lebar, jarak (int) : lebar pelat dan jarak antarpelat dalam jumlah sel kisi.
    Kembalian:
        ndarray n x n potensial (V).
    """
    V = np.zeros((n, n))
    tetap = np.zeros((n, n), dtype=bool)
    c, a = n // 2, (n - lebar) // 2
    for baris, nilai in ((c - jarak // 2, -0.5), (c - jarak // 2 + jarak, 0.5)):
        V[baris, a:a + lebar + 1] = nilai
        tetap[baris, a:a + lebar + 1] = True
    i, j = np.indices((n - 2, n - 2))
    warna = [((i + j) % 2 == w) & ~tetap[1:-1, 1:-1] for w in (0, 1)]
    omega = 2 / (1 + np.sin(np.pi / (n - 1)))
    dalam = V[1:-1, 1:-1]
    for _ in range(20_000):
        maks = 0.0
        for w in warna:
            res = (V[2:, 1:-1] + V[:-2, 1:-1] + V[1:-1, 2:] + V[1:-1, :-2]) / 4 - dalam
            dalam[w] += omega * res[w]
            maks = max(maks, np.abs(res[w]).max())
        if maks < tol:
            return V
    raise RuntimeError("Potensial belum konvergen.")


def kapasitansi_per_panjang(V):
    """Kapasitansi per meter (F/m) dari energi medan, beda potensial pelat 1 V."""
    return EPS0 * (np.sum(np.diff(V, axis=0)**2) + np.sum(np.diff(V, axis=1)**2))


if __name__ == '__main__':
    print("=== KAPASITOR PELAT SEJAJAR ===")
    A, d = tanya("Luas pelat (cm^2)", 100.0) * 1e-4, tanya("Jarak pelat (mm)", 1.0) * 1e-3
    for bahan, er in (("udara", 1.0006), ("kertas", 3.7), ("kaca", 5.6)):
        C = kapasitansi_ideal(A, d, er)
        print(f"  {bahan:7s}: C = {C * 1e12:8.2f} pF, energi pada 12 V = {C * 72 * 1e9:.2f} nJ")
    print("\nEfek tepi (rasio kapasitansi numerik terhadap ideal):")
    for lebar, jarak in ((40, 4), (40, 10), (40, 20)):
        V = potensial_2d(lebar, jarak)
        print(f"  lebar/jarak = {lebar / jarak:4.1f}: {kapasitansi_per_panjang(V) / (EPS0 * lebar / jarak):.3f}")
    Ey, Ex = np.gradient(-V)
    plt.contourf(V, 30, cmap="RdBu_r")
    plt.colorbar(label="V (volt)")
    x = np.arange(V.shape[0])
    plt.streamplot(x, x, Ex, Ey, color="k", linewidth=0.4, density=1.2)
    plt.gca().set_aspect("equal")
    plt.title("Medan dan efek tepi")
    plt.show()
