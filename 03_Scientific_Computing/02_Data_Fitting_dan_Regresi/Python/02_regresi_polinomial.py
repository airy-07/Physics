"""
Regresi Polinomial dan pemilihan derajat.

    y = c0 + c1 x + ... + cn x^n
Menaikkan derajat selalu mengecilkan sisa, tetapi terlalu tinggi berarti mencocokkan
derau (overfitting). Derajat dipilih dengan:
- chi^2 tereduksi = sum r^2 / (N - n - 1) yang berhenti turun
- validasi silang tinggalkan-satu (LOOCV)
"""
import numpy as np
import matplotlib.pyplot as plt


def regresi_polinomial(x, y, derajat):
    """
    Koefisien [c0, ..., cn] dan galat bakunya.
    x dipetakan ke [-1, 1] di dalam perhitungan agar matriksnya terkondisi baik.
    """
    from numpy.polynomial import Polynomial
    P = Polynomial.fit(x, y, derajat).convert()
    X = np.vander(x, derajat + 1, increasing=True)
    s2 = np.sum((y - P(x))**2) / (len(x) - derajat - 1)
    return P.coef, np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))


def loocv(x, y, derajat):
    """Galat rms validasi silang tinggalkan-satu, dihitung dari matriks proyeksi."""
    u = 2 * (x - x.min()) / np.ptp(x) - 1
    Q, _ = np.linalg.qr(np.vander(u, derajat + 1))
    H = Q @ Q.T
    return np.sqrt(np.mean(((y - H @ y) / (1 - np.diag(H)))**2))


if __name__ == '__main__':
    print("=== REGRESI POLINOMIAL: GERAK JATUH ===")
    rng = np.random.default_rng(2)
    t = np.linspace(0, 1, 15)
    y = 2.0 + 3.0 * t - 4.905 * t**2 + rng.normal(0, 0.03, len(t))
    print("  derajat   sisa rms   LOOCV")
    skor = {}
    for n in range(1, 9):
        skor[n] = loocv(t, y, n)
        c, _ = regresi_polinomial(t, y, n)
        sisa = y - np.polynomial.polynomial.polyval(t, c)
        print(f"  {n:4d}     {np.sqrt(np.mean(sisa**2)):.5f}   {skor[n]:.5f}")
    terbaik = min(skor, key=skor.get)
    c, s = regresi_polinomial(t, y, 2)
    print(f"Derajat terbaik menurut LOOCV = {terbaik}")
    print(f"Model derajat 2: g = {-2 * c[2]:.2f} +/- {2 * s[2]:.2f} m/s^2, v0 = {c[1]:.2f} +/- {s[1]:.2f} m/s")
    u = np.linspace(0, 1, 300)
    plt.plot(t, y, "ko", label="Data tiruan")
    for n in (1, 2, 12):
        P = np.polynomial.Polynomial.fit(t, y, n)
        plt.plot(u, P(u), label=f"Derajat {n}")
    plt.ylim(-0.5, 3)
    plt.xlabel("t (s)")
    plt.ylabel("y (m)")
    plt.legend()
    plt.show()
