"""
Pencocokan Kurva Nonlinier dengan scipy.optimize.curve_fit.

    popt, pcov = curve_fit(model, x, y, p0, sigma, absolute_sigma=True)
- p0 (tebakan awal) sangat menentukan untuk model berosilasi.
- Galat parameter = sqrt(diag(pcov)); korelasi antar-parameter = pcov_ij/(s_i s_j).
- Pita kepercayaan kurva dihitung dari J pcov J^T.
Contoh: osilator teredam x(t) = A exp(-g t) cos(w t + phi).
"""
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit


def osilator(t, A, g, w, phi):
    """Simpangan osilator teredam."""
    return A * np.exp(-g * t) * np.cos(w * t + phi)


def tebakan_awal(t, y):
    """Tebakan awal (A, g, w, phi); frekuensi diambil dari puncak spektrum FFT."""
    Y = np.fft.rfft(y - y.mean(), 8 * len(t))
    k = np.argmax(np.abs(Y))
    return np.ptp(y) / 2, 1 / np.ptp(t), 2 * np.pi * np.fft.rfftfreq(8 * len(t), t[1] - t[0])[k], np.angle(Y[k])


def pita_kepercayaan(model, t, p, kov):
    """Simpangan baku kurva model di tiap t akibat ketidakpastian parameter."""
    J = np.empty((len(t), len(p)))
    for i in range(len(p)):
        h = 1e-6 * max(1.0, abs(p[i]))
        d = np.zeros(len(p))
        d[i] = h
        J[:, i] = (model(t, *(p + d)) - model(t, *(p - d))) / (2 * h)
    return np.sqrt(np.einsum("ij,jk,ik->i", J, kov, J))


if __name__ == '__main__':
    print("=== CURVE_FIT: OSILATOR TEREDAM ===")
    rng = np.random.default_rng(5)
    benar = (2.0, 0.15, 3.0, 0.4)
    t = np.linspace(0, 15, 80)
    sigma = np.full(80, 0.12)
    y = osilator(t, *benar) + rng.normal(0, 0.12, 80)
    p, kov = curve_fit(osilator, t, y, p0=tebakan_awal(t, y), sigma=sigma, absolute_sigma=True)
    s = np.sqrt(np.diag(kov))
    for nama, v, g, b in zip(("A", "g", "w", "phi"), p, s, benar):
        print(f"  {nama:3s} = {v:.4f} +/- {g:.4f}   (sebenarnya {b}, selisih {abs(v - b) / g:.1f} sigma)")
    print(f"  chi^2 tereduksi = {np.sum(((y - osilator(t, *p)) / sigma)**2) / 76:.2f}")
    print(f"  korelasi w-phi = {kov[2, 3] / (s[2] * s[3]):.2f}, faktor kualitas Q = {p[2] / (2 * p[1]):.1f}")
    buruk, _ = curve_fit(osilator, t, y, p0=(1, 0.1, 20, 0), maxfev=20_000)
    print(f"  Dengan tebakan awal w = 20 hasilnya w = {buruk[2]:.2f} = 2 pi/dt - {2 * np.pi / t[1] - buruk[2]:.2f}: "
          "frekuensi samaran (aliasing) yang sama cocoknya di titik data")
    u = np.linspace(0, 15, 600)
    f, pita = osilator(u, *p), pita_kepercayaan(osilator, u, p, kov)
    plt.errorbar(t, y, sigma, fmt=".", alpha=0.6, label="Data tiruan")
    plt.plot(u, f, label="Fit")
    plt.fill_between(u, f - 2 * pita, f + 2 * pita, alpha=0.3, label="Pita 95 %")
    plt.xlabel("t (s)")
    plt.ylabel("x (cm)")
    plt.legend()
    plt.show()
