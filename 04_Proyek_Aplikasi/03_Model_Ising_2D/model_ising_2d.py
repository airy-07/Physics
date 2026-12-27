"""
Proyek: Model Ising 2D dengan algoritma Metropolis dan Wolff (dipercepat Numba).

    E = -J sum_<ij> s_i s_j ,   kT_c/J = 2/ln(1 + sqrt(2)) ~ 2,2692
Metropolis membalik satu spin setiap kali dan menjadi sangat lambat di dekat T_c.
Algoritma Wolff membalik satu gugus spin sekaligus, dengan peluang ikatan
p = 1 - exp(-2J/kT), sehingga pelambatan kritis hampir hilang. Satuan: J = k = 1.
"""
from pathlib import Path

import numpy as np
from numba import njit

HASIL = Path(__file__).resolve().parent / "hasil"
T_KRITIS = 2 / np.log(1 + np.sqrt(2))


@njit
def atur_benih(benih):
    """Mengatur benih bilangan acak di dalam kode Numba."""
    np.random.seed(benih)


@njit
def sapuan_metropolis(s, T):
    """L*L percobaan pembalikan satu spin."""
    L = s.shape[0]
    peluang = np.exp(-2 * np.arange(5) * 2.0 / 2 / T)       # exp(-dE/T) untuk dE = 0, 2, 4, 6, 8
    for _ in range(L * L):
        i, j = np.random.randint(L), np.random.randint(L)
        h = s[i, j] * (s[(i + 1) % L, j] + s[i - 1, j] + s[i, (j + 1) % L] + s[i, j - 1])
        if h <= 0 or np.random.random() < peluang[h]:
            s[i, j] = -s[i, j]


@njit
def langkah_wolff(s, T):
    """Membalik satu gugus Wolff; mengembalikan ukurannya."""
    L = s.shape[0]
    p = 1 - np.exp(-2 / T)
    i, j = np.random.randint(L), np.random.randint(L)
    lama = s[i, j]
    s[i, j] = -lama
    tumpukan, ukuran = [(i, j)], 1
    while tumpukan:
        i, j = tumpukan.pop()
        for a, b in (((i + 1) % L, j), ((i - 1) % L, j), (i, (j + 1) % L), (i, (j - 1) % L)):
            if s[a, b] == lama and np.random.random() < p:
                s[a, b] = -lama
                ukuran += 1
                tumpukan.append((a, b))
    return ukuran


@njit
def energi_magnet(s):
    """Energi total dan magnetisasi total."""
    L, E, M = s.shape[0], 0, 0
    for i in range(L):
        for j in range(L):
            E -= s[i, j] * (s[(i + 1) % L, j] + s[i, (j + 1) % L])
            M += s[i, j]
    return E, M


@njit
def jalankan(s, T, n, buang, wolff):
    """
    Menjalankan simulasi pada suhu T dan mencatat (E, M) per spin sebanyak n kali.
    Untuk Wolff, satu catatan = sejumlah tetap gugus, kira-kira setara satu sapuan kisi.
    Jumlah itu ditentukan saat pemanasan; menghentikannya berdasarkan ukuran gugus yang baru
    dibalik akan membuat hasil rata-rata bias.
    """
    N = s.size
    catat = np.empty((n, 2))
    gugus, dibalik, banyak = 1, 0, 0
    for k in range(-buang, n):
        if wolff:
            for _ in range(gugus):
                ukuran = langkah_wolff(s, T)
                if k < 0:
                    dibalik += ukuran
                    banyak += 1
            if k < 0:
                gugus = max(1, round(N * banyak / dibalik))
        else:
            sapuan_metropolis(s, T)
        if k >= 0:
            E, M = energi_magnet(s)
            catat[k, 0], catat[k, 1] = E / N, M / N
    return catat


def besaran(catat, T, N):
    """Rata-rata E, |M|, kapasitas kalor, suseptibilitas, dan kumulan Binder dari catatan."""
    E, M = catat[:, 0], np.abs(catat[:, 1])
    return {"E": E.mean(), "M": M.mean(), "C": N * E.var() / T**2, "chi": N * M.var() / T,
            "U": 1 - np.mean(M**4) / (3 * np.mean(M**2)**2)}


def waktu_korelasi(x):
    """Waktu autokorelasi terintegrasi, dihentikan saat jendela > 6 tau."""
    x = x - x.mean()
    f = np.fft.rfft(x, 2 * len(x))
    c = np.fft.irfft(f * f.conj())[:len(x)] / np.arange(len(x), 0, -1)
    tau = 0.5
    for t in range(1, len(x)):
        tau += c[t] / c[0]
        if t > 6 * tau:
            break
    return tau


def energi_onsager(T):
    """Energi per spin eksak kisi tak hingga (Onsager)."""
    from scipy.special import ellipk
    K = 1 / T
    k = 2 * np.sinh(2 * K) / np.cosh(2 * K)**2
    return -1 / np.tanh(2 * K) * (1 + 2 / np.pi * (2 * np.tanh(2 * K)**2 - 1) * ellipk(k**2))


def run_project():
    """Memeriksa simulasi terhadap hasil eksak dan membandingkan kedua algoritma."""
    atur_benih(1)
    L = 64
    print(f"Suhu kritis eksak = {T_KRITIS:.5f}; kisi {L} x {L}")
    for T in (1.8, 2.2, 2.6, 3.5):
        h = besaran(jalankan(np.ones((L, L), dtype=np.int64), T, 4000, 500, True), T, L * L)
        print(f"  T = {T}: E = {h['E']:.5f} (Onsager {energi_onsager(T):.5f}), |M| = {h['M']:.4f}, C = {h['C']:.3f}")
    tau = {}
    for nama, wolff in (("Metropolis", False), ("Wolff", True)):
        catat = jalankan(np.ones((32, 32), dtype=np.int64), T_KRITIS, 30_000, 1000, wolff)
        tau[nama] = waktu_korelasi(np.abs(catat[:, 1]))
        print(f"  Waktu autokorelasi |M| di T_c (L = 32), {nama:10s}: {tau[nama]:.1f} sapuan")
    HASIL.mkdir(exist_ok=True)
    spin = np.ones((128, 128), dtype=np.int64)
    contoh = {}
    for T in (1.8, T_KRITIS, 3.0):
        jalankan(spin, T, 1, 300, True)
        contoh[f"T_{T:.2f}"] = spin.astype(np.int8)
    np.savez_compressed(HASIL / "konfigurasi_ising.npz", **contoh)
    print("Tersimpan: hasil/konfigurasi_ising.npz")


if __name__ == '__main__':
    print("=== PROYEK: MODEL ISING 2D ===")
    run_project()
