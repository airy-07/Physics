"""
Pencocokan Eksponensial N = N0 exp(-lambda t).

Mengambil logaritma mengubahnya menjadi garis lurus: ln N = ln N0 - lambda t. Namun
logaritma juga mengubah galat: sigma(ln N) = sigma_N/N. Untuk data cacahan sigma_N =
sqrt(N), sehingga bobot yang benar adalah w = 1/sigma(ln N)^2 = N.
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


def fit_eksponensial(t, N, bobot=None):
    """
    Regresi linier berbobot pada ln N.

    Parameter:
        bobot (ndarray): 1/sigma^2 dari ln N; None berarti sama rata.
    Kembalian:
        tuple (N0, lambda, galat lambda bila bobot benar).
    """
    if np.any(N <= 0):
        raise ValueError("Semua data harus positif sebelum diambil logaritmanya.")
    w, z = np.ones(len(t)) if bobot is None else bobot, np.log(N)
    tr, zr = np.sum(w * t) / np.sum(w), np.sum(w * z) / np.sum(w)
    Stt = np.sum(w * (t - tr)**2)
    m = np.sum(w * (t - tr) * (z - zr)) / Stt
    return np.exp(zr - m * tr), -m, 1 / np.sqrt(Stt)


if __name__ == '__main__':
    print("=== FIT EKSPONENSIAL: PELURUHAN RADIOAKTIF ===")
    T_paruh = tanya("Waktu paruh sebenarnya (menit)", 10.0)
    lam, rng = np.log(2) / T_paruh, np.random.default_rng(4)
    t = np.linspace(0, 5 * T_paruh, 21)
    N = rng.poisson(500 * np.exp(-lam * t))
    for nama, w in (("tanpa bobot", None), ("bobot N", N)):
        N0, l, s = fit_eksponensial(t, N, w)
        print(f"  {nama:12s}: N0 = {N0:.1f}, waktu paruh = {np.log(2) / l:.3f} menit" +
              (f" +/- {np.log(2) * s / l**2:.3f}" if w is not None else ""))
    ulang = np.array([[fit_eksponensial(t, d, w)[1] for w in (None, d)]
                      for d in np.maximum(rng.poisson(500 * np.exp(-lam * t), size=(2000, 21)), 1)])
    print(f"2000 percobaan tiruan: sebaran lambda tanpa bobot {ulang[:, 0].std():.5f}, berbobot {ulang[:, 1].std():.5f}")
    N0, l, _ = fit_eksponensial(t, N, N)
    plt.errorbar(t, N, np.sqrt(N), fmt="o", capsize=2, label="Data tiruan")
    plt.semilogy(t, N0 * np.exp(-l * t), label="Fit berbobot")
    plt.xlabel("t (menit)")
    plt.ylabel("Cacahan")
    plt.legend()
    plt.show()
