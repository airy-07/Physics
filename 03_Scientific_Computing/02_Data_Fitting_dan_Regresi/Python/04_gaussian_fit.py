"""
Pencocokan Puncak Gauss dengan algoritma Gauss-Newton/Levenberg-Marquardt.

    f(x) = A exp(-(x - mu)^2/(2 s^2)) + B
Setiap iterasi menyelesaikan (J^T J + lam diag(J^T J)) dp = J^T r dengan J turunan
model terhadap parameter. FWHM = 2 sqrt(2 ln 2) s, luas puncak = A s sqrt(2 pi).
"""
import numpy as np
import matplotlib.pyplot as plt

FAKTOR_FWHM = 2 * np.sqrt(2 * np.log(2))


def gauss(x, A, mu, s, B):
    """Puncak Gauss di atas latar tetap B."""
    return A * np.exp(-(x - mu)**2 / (2 * s**2)) + B


def jacobian(x, A, mu, s, B):
    """Turunan model terhadap (A, mu, s, B)."""
    e = np.exp(-(x - mu)**2 / (2 * s**2))
    return np.column_stack([e, A * e * (x - mu) / s**2, A * e * (x - mu)**2 / s**3, np.ones_like(x)])


def fit_gauss(x, y, sigma=None, tol=1e-10, maks=200):
    """
    Levenberg-Marquardt dengan tebakan awal otomatis dari data.

    Parameter:
        sigma (ndarray): galat tiap data; None berarti sama rata.
    Kembalian:
        tuple (parameter [A, mu, s, B], galat bakunya, chi^2 tereduksi).
    """
    w = 1 / (np.ones_like(y, dtype=float) if sigma is None else sigma)
    B = np.median(y)
    A = y.max() - B
    lebar = np.ptp(x[y > B + A / 2]) or np.ptp(x) / 10
    p, lam = np.array([A, x[np.argmax(y)], lebar / FAKTOR_FWHM, B]), 1e-3
    biaya = lambda q: np.sum((w * (y - gauss(x, *q)))**2)
    c = biaya(p)
    for _ in range(maks):
        J = jacobian(x, *p) * w[:, None]
        JTJ, g = J.T @ J, J.T @ (w * (y - gauss(x, *p)))
        dp = np.linalg.solve(JTJ + lam * np.diag(np.diag(JTJ)), g)
        baru = biaya(p + dp)
        if baru <= c:
            p, c, lam = p + dp, baru, lam / 10
            if np.max(np.abs(dp) / (np.abs(p) + 1e-12)) < tol:
                break
        else:
            lam *= 10
            if lam > 1e12:
                break
    J = jacobian(x, *p) * w[:, None]
    chi2r = c / (len(x) - 4)
    kov = np.linalg.inv(J.T @ J) * (chi2r if sigma is None else 1)
    p[2] = abs(p[2])
    return p, np.sqrt(np.diag(kov)), chi2r


if __name__ == '__main__':
    print("=== FIT GAUSS: PUNCAK SPEKTRUM GAMMA ===")
    from scipy.optimize import curve_fit
    rng = np.random.default_rng(8)
    x = np.arange(560, 765, 5.0)
    benar = (400.0, 661.7, 22.0, 50.0)          # energi puncak Cs-137 = 661,7 keV
    y = rng.poisson(gauss(x, *benar)).astype(float)
    sigma = np.sqrt(np.maximum(y, 1))
    p, s, chi2r = fit_gauss(x, y, sigma)
    ps, ks = curve_fit(gauss, x, y, p0=(300, 650, 15, 40), sigma=sigma, absolute_sigma=True)
    for nama, v, g, q, b in zip(("A", "mu (keV)", "s (keV)", "B"), p, s, ps, benar):
        print(f"  {nama:9s}= {v:8.3f} +/- {g:.3f}   SciPy {q:8.3f}   sebenarnya {b}")
    print(f"  chi^2 tereduksi = {chi2r:.2f}, FWHM = {FAKTOR_FWHM * p[2]:.1f} keV, "
          f"resolusi = {100 * FAKTOR_FWHM * p[2] / p[1]:.1f} %, luas = {p[0] * p[2] * np.sqrt(2 * np.pi) / 5:.0f} cacahan")
    u = np.linspace(x[0], x[-1], 400)
    plt.errorbar(x, y, sigma, fmt="o", ms=4, label="Data tiruan")
    plt.plot(u, gauss(u, *p), label="Fit Gauss + latar")
    plt.xlabel("Energi (keV)")
    plt.ylabel("Cacahan")
    plt.legend()
    plt.show()
