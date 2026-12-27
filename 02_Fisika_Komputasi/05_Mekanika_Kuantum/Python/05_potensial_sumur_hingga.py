"""
Sumur Potensial Berhingga (kedalaman V0, lebar 2a).

Dengan z = k a dan z0 = a sqrt(2 m V0)/hbar, keadaan terikat memenuhi
    genap  : z tan z = sqrt(z0^2 - z^2)
    ganjil : -z cot z = sqrt(z0^2 - z^2)
Selalu ada minimal satu keadaan terikat; jumlahnya = ceil(2 z0 / pi).
Energi dari dasar sumur: E = z^2 hbar^2 / (2 m a^2).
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

HBAR2_2M = 0.0380998212     # hbar^2/(2 m_e) dalam eV nm^2


def keadaan_terikat(V0, a):
    """
    Energi keadaan terikat (eV, dari dasar sumur).

    Parameter:
        V0 (eV) : kedalaman sumur.  a (nm) : setengah lebar sumur.
    Kembalian:
        daftar (E, 'genap'/'ganjil') terurut menaik.
    """
    z0 = a * np.sqrt(V0 / HBAR2_2M)
    # Bentuk tanpa pembagian: genap z sin z - q cos z = 0, ganjil z cos z + q sin z = 0
    genap = lambda z: z * np.sin(z) - np.sqrt(max(z0**2 - z**2, 0)) * np.cos(z)
    ganjil = lambda z: z * np.cos(z) + np.sqrt(max(z0**2 - z**2, 0)) * np.sin(z)
    hasil = []
    for k in range(int(np.ceil(2 * z0 / np.pi))):
        f, paritas = (genap, "genap") if k % 2 == 0 else (ganjil, "ganjil")
        bawah, atas = k * np.pi / 2, min((k + 1) * np.pi / 2, z0)   # tepat satu akar di sini
        tanda = np.sign(f(bawah + 1e-9))
        for _ in range(100):
            c = (bawah + atas) / 2
            if np.sign(f(c)) == tanda:
                bawah = c
            else:
                atas = c
        hasil.append((HBAR2_2M * (c / a)**2, paritas))
    return hasil


def psi(x, E, paritas, V0, a):
    """Fungsi gelombang ternormalisasi (nm^-1/2)."""
    k, kap = np.sqrt(E / HBAR2_2M), np.sqrt((V0 - E) / HBAR2_2M)
    if paritas == "genap":
        p = np.where(np.abs(x) < a, np.cos(k * x), np.cos(k * a) * np.exp(-kap * (np.abs(x) - a)))
    else:
        p = np.where(np.abs(x) < a, np.sin(k * x), np.sign(x) * np.sin(k * a) * np.exp(-kap * (np.abs(x) - a)))
    return p / np.sqrt(np.sum(p**2) * (x[1] - x[0]))


if __name__ == '__main__':
    print("=== SUMUR POTENSIAL BERHINGGA ===")
    V0, a = tanya("Kedalaman (eV)", 5.0), tanya("Setengah lebar (nm)", 0.5)
    keadaan = keadaan_terikat(V0, a)
    x = np.linspace(-6 * a, 6 * a, 6001)
    # Pembanding: beda hingga
    dx = x[1] - x[0]
    from scipy.linalg import eigh_tridiagonal
    V = np.where(np.isclose(np.abs(x), a), V0 / 2, np.where(np.abs(x) < a, 0.0, V0))
    E_fd = eigh_tridiagonal(2 * HBAR2_2M / dx**2 + V, np.full(len(x) - 1, -HBAR2_2M / dx**2),
                            eigvals_only=True, select="i", select_range=(0, len(keadaan) - 1))
    plt.plot(x, V, "k")
    for n, ((E, paritas), e) in enumerate(zip(keadaan, E_fd), 1):
        p = psi(x, E, paritas, V0, a)
        tak_hingga = HBAR2_2M * (n * np.pi / (2 * a))**2
        print(f"  n = {n} ({paritas:6s}): E = {E:.5f} eV, beda hingga = {e:.5f} eV, sumur tak hingga = {tak_hingga:.3f} eV, "
              f"peluang di luar = {np.sum(p[np.abs(x) > a]**2) * dx:.4f}")
        plt.plot(x, E + 0.5 * p, label=f"n = {n}")
    plt.xlabel("x (nm)")
    plt.ylabel("Energi (eV)")
    plt.legend()
    plt.show()
