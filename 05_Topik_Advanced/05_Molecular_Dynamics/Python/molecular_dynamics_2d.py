"""
Dinamika Molekul 2D: cairan Lennard-Jones dengan batas periodik.

Integrator velocity Verlet, potensial dipotong dan digeser di r_c = 2,5 sehingga V(r_c) = 0.
    suhu    : T = K/N              (2D, dua derajat bebas tiap partikel)
    tekanan : P = rho T + (1/(2A)) sum_{i<j} r_ij . F_ij
    g(r)    : peluang menemukan partikel sejauh r dibandingkan dengan gas ideal
Satuan tereduksi: eps = sig = m = k = 1.
"""
import numpy as np
import matplotlib.pyplot as plt
from numba import njit

R_POTONG = 2.5
GESER = 4 * (R_POTONG**-12 - R_POTONG**-6)


@njit
def gaya_total(r, L):
    """Gaya tiap partikel, energi potensial, dan virial total (konvensi citra terdekat)."""
    N = len(r)
    F, U, virial = np.zeros((N, 2)), 0.0, 0.0
    for i in range(N - 1):
        for j in range(i + 1, N):
            dx, dy = r[i, 0] - r[j, 0], r[i, 1] - r[j, 1]
            dx -= L * np.rint(dx / L)
            dy -= L * np.rint(dy / L)
            d2 = dx * dx + dy * dy
            if d2 < R_POTONG**2:
                s6 = 1 / d2**3
                f = 24 * (2 * s6 * s6 - s6) / d2
                F[i, 0] += f * dx
                F[i, 1] += f * dy
                F[j, 0] -= f * dx
                F[j, 1] -= f * dy
                U += 4 * (s6 * s6 - s6) - GESER
                virial += f * d2
    return F, U, virial


@njit
def langkah_verlet(r, v, F, L, dt, n):
    """Memajukan n langkah; mengembalikan (F, U, virial) terakhir. r tidak dibungkus."""
    U = virial = 0.0
    for _ in range(n):
        v += F * dt / 2
        r += v * dt
        F, U, virial = gaya_total(r, L)
        v += F * dt / 2
    return F, U, virial


def keadaan_awal(n_sisi, rho, T, rng):
    """Kisi persegi n_sisi x n_sisi dengan kecepatan acak pada suhu T dan momentum total nol."""
    N, L = n_sisi**2, n_sisi / np.sqrt(rho)
    g = (np.arange(n_sisi) + 0.5) * L / n_sisi
    r = np.stack(np.meshgrid(g, g), axis=-1).reshape(-1, 2)
    v = rng.normal(0, np.sqrt(T), (N, 2))
    v -= v.mean(axis=0)
    return r, v * np.sqrt(T * N / (np.sum(v**2) / 2)), L


def distribusi_radial(jarak_hist, tepi, N, L, contoh):
    """g(r) dari histogram jarak pasangan."""
    luas = np.pi * (tepi[1:]**2 - tepi[:-1]**2)
    return jarak_hist / (contoh * N * (N - 1) / 2 * luas / L**2)


def jalankan(n_sisi=14, rho=0.7, T=1.0, dt=0.004, pemanasan=5000, produksi=10_000, tiap=20, seed=0):
    """
    Simulasi NVE dengan penskalaan kecepatan selama pemanasan.

    Kembalian:
        dict berisi T, P, E (riwayat), g(r), MSD, serta posisi akhir.
    """
    r, v, L = keadaan_awal(n_sisi, rho, T, np.random.default_rng(seed))
    N, (F, _, _) = len(r), gaya_total(r, L)
    for k in range(pemanasan // 50):
        F, _, _ = langkah_verlet(r, v, F, L, dt, 50)
        v *= np.sqrt(T * N / (np.sum(v**2) / 2))
    r0, tepi = r.copy(), np.linspace(0, L / 2, 121)
    hist, catat = np.zeros(120), []
    i, j = np.triu_indices(N, 1)
    for k in range(produksi // tiap):
        F, U, virial = langkah_verlet(r, v, F, L, dt, tiap)
        K = np.sum(v**2) / 2
        d = r[i] - r[j]
        d -= L * np.rint(d / L)
        hist += np.histogram(np.hypot(*d.T), tepi)[0]
        catat.append(((k + 1) * tiap * dt, K / N, rho * K / N + virial / (2 * L**2), (K + U) / N,
                      np.mean(np.sum((r - r0)**2, axis=1))))
    t, T_, P, E, msd = np.array(catat).T
    return {"t": t, "T": T_, "P": P, "E": E, "msd": msd, "r": (tepi[1:] + tepi[:-1]) / 2,
            "g": distribusi_radial(hist, tepi, N, L, len(t)), "posisi": r % L, "L": L, "v": v}


if __name__ == '__main__':
    print("=== DINAMIKA MOLEKUL 2D ===")
    fig, ax = plt.subplots(1, 3, figsize=(14, 4), layout="constrained")
    for nama, rho, T in (("Gas", 0.05, 1.5), ("Cair", 0.70, 1.0), ("Padat", 0.90, 0.3)):
        h = jalankan(rho=rho, T=T)
        paruh = len(h["t"]) // 2
        D = np.polyfit(h["t"][paruh:], h["msd"][paruh:], 1)[0] / 4
        print(f"  {nama:5s} rho = {rho:.2f}: T = {h['T'].mean():.3f}, P = {h['P'].mean():7.3f} (ideal {rho * h['T'].mean():.3f}), "
              f"hanyutan energi = {abs(h['E'][-1] - h['E'][0]):.1e}, D = {D:.4f}, puncak g(r) di r = {h['r'][np.argmax(h['g'])]:.2f}")
        ax[0].plot(h["r"], h["g"], label=nama)
        ax[1].loglog(h["t"], h["msd"], label=nama)
        if nama == "Padat":
            ax[2].plot(*h["posisi"].T, "o", ms=7)
            ax[2].set(aspect="equal", title="Susunan heksagonal pada fase padat")
    print(f"  Momentum total akhir = {np.linalg.norm(h['v'].sum(axis=0)):.1e}")
    ax[0].set(xlabel="r/σ", ylabel="g(r)", xlim=(0, 5))
    ax[0].legend()
    ax[1].set(xlabel="t", ylabel="Rata-rata kuadrat perpindahan")
    ax[1].legend()
    plt.show()
