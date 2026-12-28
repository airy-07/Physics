"""
Alur Lengkap Analisis Data Praktikum: mengukur g dengan bandul.

1. Data  : waktu 10 ayunan, beberapa kali ulang, untuk tiap panjang L.
2. Galat : galat baku rata-rata tiap L, digabung dengan ketelitian stopwatch.
3. Model : T^2 = (4 pi^2/g)(L + d), linier terhadap L; d adalah galat sistematik panjang.
4. Fit   : kuadrat terkecil berbobot, lalu g = 4 pi^2/m dengan s_g = g s_m/m.
5. Uji   : chi^2 tereduksi dan plot sisa.
Data di bawah adalah data tiruan untuk latihan; ganti dengan hasil pengukuranmu.
"""
import numpy as np
import matplotlib.pyplot as plt


def buat_data_tiruan(L, ulang=5, g=9.78, d=0.01, sigma=0.15, seed=1):
    """Waktu 10 ayunan (s) berukuran (len(L), ulang) dengan derau acak dan galat panjang d (m)."""
    rng = np.random.default_rng(seed)
    T = 2 * np.pi * np.sqrt((L + d) / g)
    return 10 * T[:, None] + rng.normal(0, sigma, (len(L), ulang))


def analisis(L, t10, ketelitian=0.01):
    """
    Mengolah data bandul menjadi nilai g.

    Parameter:
        L (m), t10 (s) waktu 10 ayunan tiap ulangan, ketelitian (s) alat ukur.
    Kembalian:
        dict berisi T2, galat T2, m, c, g, sg, d, dan chi2r.
    """
    n = t10.shape[1]
    # Galat tunggal digabung dari semua L agar taksirannya tidak bergantung pada 5 data saja
    gabung = np.sqrt(np.mean(t10.var(axis=1, ddof=1)) / n + ketelitian**2 / 12)
    T, sT = t10.mean(axis=1) / 10, gabung / 10
    T2, s2 = T**2, 2 * T * sT                       # perambatan galat
    (m, c), kov = np.polyfit(L, T2, 1, w=1 / s2, cov="unscaled")
    g = 4 * np.pi**2 / m
    chi2r = np.sum(((T2 - m * L - c) / s2)**2) / (len(L) - 2)
    return {"T2": T2, "s2": s2, "m": m, "c": c, "g": g, "sg": g * np.sqrt(kov[0, 0]) / m, "d": c / m, "chi2r": chi2r}


if __name__ == '__main__':
    print("=== ANALISIS DATA PRAKTIKUM: BANDUL ===")
    L = np.arange(0.3, 1.01, 0.1)
    h = analisis(L, buat_data_tiruan(L))
    print("  L (m)   T^2 (s^2)")
    for a, b, s in zip(L, h["T2"], h["s2"]):
        print(f"  {a:.2f}    {b:.4f} +/- {s:.4f}")
    print(f"g = {h['g']:.3f} +/- {h['sg']:.3f} m/s^2 (nilai pada data tiruan 9.78)")
    print(f"Galat sistematik panjang d = {100 * h['d']:.1f} cm (pada data tiruan 1.0 cm), chi^2 tereduksi = {h['chi2r']:.2f}")
    paksa = np.sum(L * h["T2"]) / np.sum(L**2)
    print(f"Bila garis dipaksa lewat titik nol: g = {4 * np.pi**2 / paksa:.3f}, menyimpang karena d diabaikan")
    fig, ax = plt.subplots(2, 1, sharex=True, height_ratios=[3, 1], layout="constrained")
    ax[0].errorbar(L, h["T2"], h["s2"], fmt="o", capsize=3)
    s = np.linspace(0, 1, 5)
    ax[0].plot(s, h["m"] * s + h["c"], label=f"g = {h['g']:.2f} ± {h['sg']:.2f} m/s²")
    ax[0].set_ylabel("T² (s²)")
    ax[0].legend()
    ax[1].errorbar(L, h["T2"] - h["m"] * L - h["c"], h["s2"], fmt="o", capsize=3)
    ax[1].axhline(0, color="k", lw=0.8)
    ax[1].set(xlabel="L (m)", ylabel="Sisa")
    plt.show()
