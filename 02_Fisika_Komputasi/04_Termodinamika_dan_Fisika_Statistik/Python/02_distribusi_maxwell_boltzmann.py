"""
Distribusi Laju Maxwell-Boltzmann.

    f(v) = 4 pi (m / 2 pi kB T)^(3/2) v^2 exp(-m v^2 / 2 kB T)
    v paling mungkin = sqrt(2 kB T/m) ,  <v> = sqrt(8 kB T/(pi m)) ,  v_rms = sqrt(3 kB T/m)
Setiap komponen kecepatan berdistribusi normal dengan simpangan sqrt(kB T/m), sehingga
sampel mudah dibangkitkan.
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

KB = 1.380649e-23
SMA = 1.66053906660e-27     # satuan massa atom (kg)


def distribusi(v, m, T):
    """Rapat peluang laju v (m/s) untuk massa m (kg) dan suhu T (K)."""
    return 4 * np.pi * (m / (2 * np.pi * KB * T))**1.5 * v**2 * np.exp(-m * v**2 / (2 * KB * T))


def laju_khas(m, T):
    """Laju paling mungkin, rata-rata, dan rms (m/s)."""
    return np.sqrt(2 * KB * T / m), np.sqrt(8 * KB * T / (np.pi * m)), np.sqrt(3 * KB * T / m)


def sampel_laju(m, T, N, rng):
    """N laju acak dari distribusi Maxwell-Boltzmann."""
    return np.linalg.norm(rng.normal(0, np.sqrt(KB * T / m), size=(N, 3)), axis=1)


if __name__ == '__main__':
    print("=== DISTRIBUSI MAXWELL-BOLTZMANN ===")
    T = tanya("Suhu (K)", 300.0)
    m = 28.0134 * SMA
    vp, vr, vrms = laju_khas(m, T)
    s = sampel_laju(m, T, 200_000, np.random.default_rng(0))
    print(f"Nitrogen: v paling mungkin = {vp:.1f}, rata-rata = {vr:.1f} (sampel {s.mean():.1f}), "
          f"rms = {vrms:.1f} (sampel {np.sqrt(np.mean(s**2)):.1f}) m/s")
    v = np.linspace(0, 6000, 60_001)
    f = distribusi(v, m, T)
    print(f"Normalisasi = {f.sum() * v[1]:.8f}")
    for nama, massa in (("H2", 2.016), ("O2", 31.998)):
        g = distribusi(np.linspace(11186, 60000, 200_000), massa * SMA, 1000.0)
        print(f"Bagian {nama} yang melebihi laju lepas Bumi pada 1000 K = {g.sum() * (60000 - 11186) / 200_000:.1e}")
    plt.hist(s, 80, density=True, alpha=0.4, label=f"Sampel N₂ {T:.0f} K")
    for suhu in (T, 2 * T, 4 * T):
        plt.plot(v[:25000], distribusi(v[:25000], m, suhu), label=f"{suhu:.0f} K")
    plt.xlabel("v (m/s)")
    plt.ylabel("f(v) (s/m)")
    plt.legend()
    plt.show()
