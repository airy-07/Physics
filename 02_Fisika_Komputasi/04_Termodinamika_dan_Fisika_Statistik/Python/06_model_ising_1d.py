"""
Model Ising 1D dan solusi eksaknya.

    E = -J sum_i s_i s_(i+1) - B sum_i s_i ,   s_i = +1 atau -1, cincin periodik
Solusi eksak (matriks transfer, B = 0, N besar):
    E/N = -J tanh(J/kT) ,   C/N = k (J/kT)^2 sech^2(J/kT) ,   korelasi g(r) = tanh(J/kT)^r
Model 1D tidak memiliki transisi fase pada T > 0. Satuan: J = k = 1.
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


def energi_eksak(T):
    """Energi per spin eksak untuk B = 0."""
    return -np.tanh(1 / T)


def kapasitas_eksak(T):
    """Kapasitas kalor per spin eksak untuk B = 0."""
    return (1 / T)**2 / np.cosh(1 / T)**2


def simulasi(N, T, sapuan, rng, buang=500):
    """
    Monte Carlo Metropolis cincin N spin (N genap) dengan pembaruan papan catur.

    Kembalian:
        tuple (energi per spin, kapasitas kalor per spin).
    """
    s = rng.choice([-1, 1], N)
    ganjil = np.arange(N) % 2
    E = []
    for k in range(sapuan + buang):
        for warna in (0, 1):
            dE = 2 * s * (np.roll(s, 1) + np.roll(s, -1))
            balik = (ganjil == warna) & (rng.random(N) < np.exp(-dE / T))
            s = np.where(balik, -s, s)
        if k >= buang:
            E.append(-np.sum(s * np.roll(s, 1)))
    E = np.array(E, dtype=float)
    return E.mean() / N, E.var() / (T**2 * N)


if __name__ == '__main__':
    print("=== MODEL ISING 1D ===")
    N = tanya("Jumlah spin (genap)", 200)
    rng = np.random.default_rng(0)
    print("   T     E sim.    E eksak    C sim.   C eksak")
    Ts, hasil = [0.8, 1.0, 1.5, 2.0, 3.0, 5.0], []
    for T in Ts:
        e, c = simulasi(N, T, 8000, rng)
        hasil.append((e, c))
        print(f"{T:4.1f}   {e:.4f}   {energi_eksak(T):.4f}    {c:.4f}   {kapasitas_eksak(T):.4f}")
    t = np.linspace(0.3, 5, 200)
    hasil = np.array(hasil)
    plt.plot(t, energi_eksak(t), label="E eksak")
    plt.plot(t, kapasitas_eksak(t), label="C eksak")
    plt.plot(Ts, hasil, "o", label="Simulasi")
    plt.xlabel("T (J/k)")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()
