"""
Simulasi N-Benda gravitasi (penjumlahan langsung, integrator leapfrog).

    a_i = sum_{j != i} G m_j (r_j - r_i) / (|r_j - r_i|^2 + eps^2)^(3/2)
Pelunakan eps mencegah gaya tak hingga saat dua partikel berdekatan. Leapfrog
(kick-drift-kick) bersifat simplektik. Gugus yang runtuh akan menuju kesetimbangan
virial 2K + U = 0, yaitu 2K/|U| ~ 1. Satuan: G = massa total = 1.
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


def percepatan(r, m, eps):
    """Percepatan semua partikel, r berukuran (N, 3)."""
    d = r[None, :, :] - r[:, None, :]
    inv = (np.sum(d**2, axis=2) + eps**2)**-1.5
    return np.einsum("ijk,ij,j->ik", d, inv, m)


def energi(r, v, m, eps):
    """Energi kinetik dan potensial total."""
    jarak = np.sqrt(np.sum((r[None] - r[:, None])**2, axis=2) + eps**2)
    i, j = np.triu_indices(len(m), 1)
    return np.sum(m[:, None] * v**2) / 2, -np.sum(m[i] * m[j] / jarak[i, j])


def simulasi(r, v, m, T, dt, eps=0.05, catat=20):
    """
    Memajukan sistem sampai waktu T.

    Kembalian:
        tuple (r, v, riwayat) dengan riwayat berisi (t, K, U).
    """
    r, v = r.copy(), v.copy()
    a, riwayat = percepatan(r, m, eps), []
    for k in range(int(round(T / dt)) + 1):
        if k % catat == 0:
            riwayat.append((k * dt, *energi(r, v, m, eps)))
        v += a * dt / 2
        r += v * dt
        a = percepatan(r, m, eps)
        v += a * dt / 2
    return r, v, np.array(riwayat)


if __name__ == '__main__':
    print("=== SIMULASI N-BENDA ===")
    N = tanya("Jumlah partikel", 150)
    rng = np.random.default_rng(1)
    arah = rng.normal(size=(N, 3))
    r0 = arah / np.linalg.norm(arah, axis=1)[:, None] * rng.random((N, 1))**(1 / 3)    # bola homogen
    v0 = rng.normal(0, 0.2, size=(N, 3))
    v0 -= v0.mean(axis=0)
    m = np.full(N, 1 / N)
    r, v, h = simulasi(r0, v0, m, 10, 0.005)
    E = h[:, 1] + h[:, 2]
    rasio = 2 * h[:, 1] / -h[:, 2]
    print(f"Perubahan energi relatif maks = {np.max(np.abs(E / E[0] - 1)):.1e}")
    print(f"Momentum total akhir = {np.linalg.norm(m @ v):.1e}")
    print(f"Rasio virial 2K/|U|: awal {rasio[0]:.2f}, rata-rata akhir {rasio[len(rasio) // 2:].mean():.2f}")
    fig, ax = plt.subplots(1, 3, figsize=(13, 4))
    for a, p, judul in ((ax[0], r0, "Awal"), (ax[1], r, "t = 10")):
        a.plot(p[:, 0], p[:, 1], ".")
        a.set(xlim=(-2, 2), ylim=(-2, 2), title=judul, aspect="equal")
    ax[2].plot(h[:, 0], rasio)
    ax[2].axhline(1, color="gray", ls=":")
    ax[2].set(xlabel="t", ylabel="2K/|U|")
    plt.show()
