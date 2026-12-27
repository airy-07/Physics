"""
Model Ising 2D dengan Monte Carlo Metropolis.

    E = -J sum_<ij> s_i s_j   pada kisi persegi periodik L x L
Terdapat transisi fase pada suhu kritis eksak (Onsager):
    kT_c/J = 2 / ln(1 + sqrt(2)) ~ 2,269
Di bawah T_c magnetisasi spontannya M = [1 - sinh(2J/kT)^-4]^(1/8), dan nol di atasnya.
Spin diperbarui berpola papan catur agar dapat divektorkan. Satuan: J = k = 1.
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

T_KRITIS = 2 / np.log(1 + np.sqrt(2))


def sapuan(s, T, rng, papan):
    """Satu sapuan Metropolis pada seluruh kisi (mengubah s langsung)."""
    for warna in (0, 1):
        tetangga = np.roll(s, 1, 0) + np.roll(s, -1, 0) + np.roll(s, 1, 1) + np.roll(s, -1, 1)
        balik = (papan == warna) & (rng.random(s.shape) < np.exp(-2 * s * tetangga / T))
        s[balik] *= -1


def simulasi(L, T, n_sapuan=2000, buang=1000, rng=None):
    """
    Simulasi pada satu suhu, mulai dari semua spin searah.

    Parameter:
        L (int) : panjang sisi kisi, genap.
    Kembalian:
        dict: |M| dan E per spin, kapasitas kalor, suseptibilitas, dan konfigurasi akhir.
    """
    rng = rng or np.random.default_rng()
    s = np.ones((L, L), dtype=int)
    papan = np.indices((L, L)).sum(axis=0) % 2
    M, E = [], []
    for k in range(n_sapuan + buang):
        sapuan(s, T, rng, papan)
        if k >= buang:
            M.append(abs(s.sum()))
            E.append(-np.sum(s * (np.roll(s, 1, 0) + np.roll(s, 1, 1))))
    M, E, N = np.array(M, float), np.array(E, float), L * L
    return {"M": M.mean() / N, "E": E.mean() / N, "C": E.var() / (N * T**2), "chi": M.var() / (N * T), "spin": s}


def magnetisasi_onsager(T):
    """Magnetisasi spontan eksak kisi tak hingga."""
    return (1 - np.sinh(2 / T)**-4)**0.125 if T < T_KRITIS else 0.0


if __name__ == '__main__':
    print("=== MODEL ISING 2D ===")
    L = tanya("Ukuran kisi L (genap)", 32)
    print(f"Suhu kritis eksak = {T_KRITIS:.4f}")
    rng = np.random.default_rng(0)
    Ts = [1.5, 1.8, 2.0, 2.1, 2.2, 2.27, 2.35, 2.5, 2.8, 3.5]
    print("   T     |M| sim.  M Onsager    E        C       chi")
    data = []
    for T in Ts:
        h = simulasi(L, T, rng=rng)
        data.append(h)
        print(f"{T:5.2f}   {h['M']:.4f}    {magnetisasi_onsager(T):.4f}   {h['E']:.4f}   {h['C']:.3f}   {h['chi']:.3f}")
    fig, ax = plt.subplots(1, 4, figsize=(14, 3.5))
    t = np.linspace(1.5, 3.5, 300)
    ax[0].plot(t, [magnetisasi_onsager(v) for v in t], label="Onsager")
    ax[0].plot(Ts, [h["M"] for h in data], "o", label=f"L = {L}")
    ax[0].set(xlabel="T", ylabel="|M|")
    ax[0].legend()
    for a, i in zip(ax[1:], (2, 5, 9)):
        a.imshow(data[i]["spin"], cmap="gray")
        a.set_title(f"T = {Ts[i]}")
    plt.show()
