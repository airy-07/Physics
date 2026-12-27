"""
Simulated Annealing: mencari keadaan dasar sistem fisika.

Contoh: masalah Thomson, yaitu N elektron pada permukaan bola yang saling menolak,
    U = sum_{i<j} 1 / |r_i - r_j| .
Sistem "didinginkan" perlahan dengan Monte Carlo Metropolis sampai mencapai energi
minimum. Energi minimum yang sudah diketahui dipakai sebagai pembanding.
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

ENERGI_ACUAN = {2: 0.5, 3: 1.732050808, 4: 3.674234614, 5: 6.474691495, 6: 9.985281374,
                8: 19.675287861, 12: 49.165253058}


def energi_satu(r, i, posisi):
    """Energi interaksi elektron i bila berada di `posisi`."""
    d = np.linalg.norm(np.delete(r, i, axis=0) - posisi, axis=1)
    return np.sum(1 / d)


def energi_total(r):
    """Energi elektrostatik total."""
    return sum(np.sum(1 / np.linalg.norm(r[i + 1:] - r[i], axis=1)) for i in range(len(r) - 1))


def anil_thomson(N, T0=1.0, T_akhir=1e-7, alpha=0.9, sapuan=30, rng=None):
    """
    Mencari susunan N elektron berenergi terendah pada bola satuan.

    Kembalian:
        tuple (posisi N x 3, energi, riwayat energi tiap suhu).
    """
    rng = rng or np.random.default_rng()
    r = rng.normal(size=(N, 3))
    r /= np.linalg.norm(r, axis=1)[:, None]
    T, langkah, riwayat = T0, 1.0, []
    while T > T_akhir:
        terima = 0
        for _ in range(sapuan):
            for i in range(N):
                baru = r[i] + langkah * rng.normal(size=3)
                baru /= np.linalg.norm(baru)
                dE = energi_satu(r, i, baru) - energi_satu(r, i, r[i])
                if dE <= 0 or rng.random() < np.exp(-dE / T):
                    r[i] = baru
                    terima += 1
        langkah *= 1.1 if terima > 0.4 * sapuan * N else 0.8
        langkah = min(langkah, 1.0)
        riwayat.append(energi_total(r))
        T *= alpha
    return r, riwayat[-1], riwayat


if __name__ == '__main__':
    print("=== SIMULATED ANNEALING: MASALAH THOMSON ===")
    rng = np.random.default_rng(tanya("Benih acak (seed)", 0))
    for N in (2, 4, 6, 12):
        r, E, riwayat = anil_thomson(N, rng=rng)
        print(f"  N = {N:2d}: U = {E:.6f}, acuan = {ENERGI_ACUAN[N]:.6f}, selisih = {E - ENERGI_ACUAN[N]:.1e}")
    fig = plt.figure(figsize=(10, 4))
    ax = fig.add_subplot(121)
    ax.plot(riwayat)
    ax.set(xlabel="Tahap pendinginan", ylabel="U")
    ax = fig.add_subplot(122, projection="3d")
    ax.scatter(*r.T, s=60)
    ax.set_title("12 elektron membentuk ikosahedron")
    plt.show()
