"""
Uji Chi-Kuadrat kesesuaian (goodness of fit).

    chi^2 = sum (O_i - E_i)^2 / E_i
O cacahan teramati, E cacahan harapan. Derajat bebas = jumlah kelas - 1 - parameter yang
ditaksir dari data. Bila nilai p < 0,05, hipotesis biasanya ditolak pada tingkat 5 %.
Setiap kelas sebaiknya memiliki E >= 5.
"""
import numpy as np
import matplotlib.pyplot as plt
from scipy.special import gammaincc, gammaln


def tanya(teks, bawaan):
    """Meminta masukan pengguna; tekan Enter untuk memakai nilai bawaan."""
    try:
        jawaban = input(f"{teks} [{bawaan}]: ").strip()
    except EOFError:
        print()
        jawaban = ""
    return type(bawaan)(jawaban) if jawaban else bawaan


def uji_chi2(O, E, parameter=0):
    """
    Uji chi-kuadrat.

    Kembalian:
        tuple (chi2, derajat bebas, nilai p). Nilai p = Q(dof/2, chi2/2).
    """
    O, E = np.asarray(O, dtype=float), np.asarray(E, dtype=float)
    if np.any(E < 5):
        print("Peringatan: ada kelas dengan harapan < 5; gabungkan kelas agar uji sahih.")
    x2, dof = np.sum((O - E)**2 / E), len(O) - 1 - parameter
    return x2, dof, gammaincc(dof / 2, x2 / 2)


def kelas_poisson(cacah, maks):
    """Cacahan teramati dan harapan Poisson untuk kelas 0, 1, ..., maks-1, dan >= maks."""
    n, mu = len(cacah), np.mean(cacah)
    k = np.arange(maks)
    P = np.exp(k * np.log(mu) - mu - gammaln(k + 1))
    O = np.array([np.sum(cacah == i) for i in k] + [np.sum(cacah >= maks)])
    return O, n * np.append(P, 1 - P.sum())


if __name__ == '__main__':
    print("=== UJI CHI-KUADRAT ===")
    O = np.array([int(v) for v in tanya("Cacahan 6 sisi dadu", "18 22 16 25 19 20").split()])
    x2, dof, p = uji_chi2(O, np.full(len(O), O.sum() / len(O)))
    print(f"Dadu: chi^2 = {x2:.3f}, dof = {dof}, p = {p:.3f} -> {'curiga tidak adil' if p < 0.05 else 'sesuai dadu adil'}")
    rng = np.random.default_rng(3)
    O, E = kelas_poisson(rng.poisson(3.0, 500), 7)
    x2, dof, p = uji_chi2(O, E, parameter=1)
    print(f"Peluruhan radioaktif tiruan terhadap Poisson: chi^2 = {x2:.2f}, dof = {dof}, p = {p:.3f}")
    ulang = rng.multinomial(600, np.full(6, 1 / 6), 20_000)
    x2s = np.sum((ulang - 100)**2 / 100, axis=1)
    print(f"20000 dadu adil: rata-rata chi^2 = {x2s.mean():.3f} (teori 5), ditolak pada 5 % = {100 * np.mean(x2s > 11.0705):.1f} %")
    s = np.linspace(0.01, 20, 300)
    plt.hist(x2s, 80, density=True, alpha=0.5, label="Simulasi")
    plt.plot(s, np.exp(1.5 * np.log(s) - s / 2 - 2.5 * np.log(2) - gammaln(2.5)), label="Teori, dof = 5")
    plt.axvline(11.07, color="r", ls="--", label="Batas 5 %")
    plt.xlabel("χ²")
    plt.legend()
    plt.show()
