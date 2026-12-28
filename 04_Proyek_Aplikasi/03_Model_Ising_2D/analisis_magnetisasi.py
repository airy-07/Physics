"""
Proyek: Analisis transisi fase model Ising 2D.

Kumulan Binder U = 1 - <M^4>/(3 <M^2>^2) untuk berbagai ukuran kisi berpotongan di T_c.
Penskalaan ukuran hingga (nu = 1, beta = 1/8, gamma = 7/4):
    |M| L^(1/8) dan chi L^(-7/4) menjadi satu kurva bila digambar terhadap (T - T_c) L .
Gambar: hasil/transisi_fase.png.
"""
import numpy as np
import matplotlib.pyplot as plt

from model_ising_2d import HASIL, T_KRITIS, atur_benih, besaran, jalankan


def pindai(L, Ts, n=3500, buang=300):
    """Besaran termodinamika untuk daftar suhu Ts pada kisi L x L."""
    s = np.ones((L, L), dtype=np.int64)
    return [besaran(jalankan(s, T, n, buang, True), T, L * L) for T in Ts]


def titik_potong(Ts, U1, U2):
    """
    Suhu tempat dua kurva Binder berpotongan, dari fit kuadrat selisihnya.
    Hanya titik di tengah rentang yang dipakai, karena jauh di bawah T_c selisihnya jenuh.
    """
    x = Ts - Ts.mean()
    pakai = np.abs(x) < 0.04
    akar = np.roots(np.polyfit(x[pakai], (U1 - U2)[pakai], 2))
    akar = akar[np.abs(akar.imag) < 1e-9].real
    return Ts.mean() + akar[np.argmin(np.abs(akar))] if len(akar) else np.nan


def run_project():
    """Memindai suhu, menaksir T_c dan pangkat kritis, lalu menggambar hasilnya."""
    atur_benih(7)
    Ts = np.concatenate([[1.6, 1.9, 2.1], np.linspace(2.18, 2.36, 13), [2.5, 2.8, 3.2]])
    dekat = (Ts > 2.17) & (Ts < 2.37)
    # Kisi kecil lebih murah, jadi diberi lebih banyak sampel
    data = {L: pindai(L, Ts, int(3500 * (64 / L)**1.5)) for L in (8, 16, 32, 64)}
    ambil = lambda L, k: np.array([h[k] for h in data[L]])
    for a, b in ((8, 16), (16, 32), (32, 64)):
        print(f"  Perpotongan Binder L = {a:2d} dan {b:2d}: T_c = {titik_potong(Ts[dekat], ambil(a, 'U')[dekat], ambil(b, 'U')[dekat]):.4f}")
    print(f"  T_c eksak = {T_KRITIS:.4f}")
    Ls = np.array(list(data))
    kritis = [pindai(int(L), [T_KRITIS], 10_000)[0] for L in Ls]
    for nama, kunci, tanda, teori in (("beta/nu", "M", -1, 0.125), ("gamma/nu", "chi", 1, 1.75)):
        m = np.polyfit(np.log(Ls), np.log([h[kunci] for h in kritis]), 1)[0]
        print(f"  {nama:8s} = {tanda * m:.3f} (eksak {teori})")
    fig, ax = plt.subplots(2, 2, figsize=(10, 8), layout="constrained")
    T = np.linspace(1.6, T_KRITIS, 300)
    ax[0, 0].plot(T, np.maximum(1 - np.sinh(2 / T)**-4, 0)**0.125, "k", label="Onsager-Yang")
    for L in data:
        ax[0, 0].plot(Ts, ambil(L, "M"), "o-", ms=3, label=f"L = {L}")
        ax[0, 1].semilogy(Ts, ambil(L, "chi"), "o-", ms=3)
        ax[1, 0].plot(Ts[dekat], ambil(L, "U")[dekat], "o-", ms=3)
        ax[1, 1].plot((Ts[dekat] - T_KRITIS) * L, ambil(L, "M")[dekat] * L**0.125, "o", ms=3)
    ax[0, 0].set(xlabel="T", ylabel="|M|", title="Magnetisasi")
    ax[0, 0].legend(fontsize=8)
    ax[0, 1].set(xlabel="T", ylabel="χ", title="Suseptibilitas")
    ax[1, 0].axvline(T_KRITIS, color="gray", ls=":")
    ax[1, 0].set(xlabel="T", ylabel="U", title="Kumulan Binder")
    ax[1, 1].set(xlabel="(T - T_c) L", ylabel="|M| L^(1/8)", title="Penskalaan ukuran hingga")
    HASIL.mkdir(exist_ok=True)
    fig.savefig(HASIL / "transisi_fase.png", dpi=100)
    print("Tersimpan: hasil/transisi_fase.png")


if __name__ == '__main__':
    print("=== PROYEK: ANALISIS TRANSISI FASE ===")
    run_project()
    plt.show()
