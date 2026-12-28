"""
Pencocokan Chi-Kuadrat untuk garis lurus dengan galat berbeda-beda.

    chi^2 = sum [(y_i - m x_i - c)/sigma_i]^2
Dengan bobot w = 1/sigma^2:
    m = (S Sxy - Sx Sy)/D ,  c = (Sxx Sy - Sx Sxy)/D ,  D = S Sxx - Sx^2
    s_m = sqrt(S/D) ,  s_c = sqrt(Sxx/D)
Model baik bila chi^2/dof ~ 1. Nilai p adalah peluang memperoleh chi^2 sebesar itu atau
lebih bila model benar. Kontur dchi^2 = 2,30 membatasi daerah kepercayaan 68 % untuk
dua parameter.
"""
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import chi2 as sebaran_chi2


def fit_chi2(x, y, sigma):
    """
    Garis lurus dengan chi^2 minimum.

    Kembalian:
        dict berisi m, c, sm, sc, chi2, dof, dan p (nilai p).
    """
    x, y, sigma = (np.asarray(v, dtype=float) for v in (x, y, sigma))
    if np.any(sigma <= 0):
        raise ValueError("Semua galat harus positif.")
    w = 1 / sigma**2
    S, Sx, Sy, Sxx, Sxy = (np.sum(w * v) for v in (1, x, y, x * x, x * y))
    D = S * Sxx - Sx**2
    m, c = (S * Sxy - Sx * Sy) / D, (Sxx * Sy - Sx * Sxy) / D
    X2, dof = np.sum(w * (y - m * x - c)**2), len(x) - 2
    return {"m": m, "c": c, "sm": np.sqrt(S / D), "sc": np.sqrt(Sxx / D),
            "chi2": X2, "dof": dof, "p": sebaran_chi2.sf(X2, dof)}


if __name__ == '__main__':
    print("=== FIT CHI-KUADRAT ===")
    x = np.array([1, 2, 3, 4, 5, 6, 7, 8], dtype=float)
    y = np.array([3.1, 4.8, 7.2, 9.1, 10.7, 13.5, 14.6, 17.4])
    sigma = np.array([0.2, 0.2, 0.2, 0.3, 0.3, 0.4, 0.4, 0.5])
    h = fit_chi2(x, y, sigma)
    print(f"m = {h['m']:.4f} +/- {h['sm']:.4f}, c = {h['c']:.4f} +/- {h['sc']:.4f}")
    print(f"chi^2 = {h['chi2']:.3f} untuk {h['dof']} derajat bebas, nilai p = {h['p']:.3f}")
    p, kov = np.polyfit(x, y, 1, w=1 / sigma, cov="unscaled")
    print(f"NumPy: m = {p[0]:.4f} +/- {np.sqrt(kov[0, 0]):.4f}, c = {p[1]:.4f} +/- {np.sqrt(kov[1, 1]):.4f}")
    salah = fit_chi2(x, y + 0.15 * (x - 4.5)**2, sigma)
    print(f"Data melengkung dipaksa garis lurus: chi^2/dof = {salah['chi2'] / salah['dof']:.1f}, p = {salah['p']:.1e} -> model ditolak")
    M, C = np.meshgrid(np.linspace(h["m"] - 4 * h["sm"], h["m"] + 4 * h["sm"], 150),
                       np.linspace(h["c"] - 4 * h["sc"], h["c"] + 4 * h["sc"], 150))
    X2 = np.sum(((y - M[..., None] * x - C[..., None]) / sigma)**2, axis=-1) - h["chi2"]
    fig, ax = plt.subplots(1, 2, figsize=(10, 4), layout="constrained")
    ax[0].errorbar(x, y, sigma, fmt="o", capsize=3)
    ax[0].plot(x, h["m"] * x + h["c"])
    ax[0].set(xlabel="x", ylabel="y")
    k = ax[1].contour(M, C, X2, [2.30, 6.18, 11.83])
    ax[1].clabel(k, fmt={2.30: "68 %", 6.18: "95 %", 11.83: "99,7 %"})
    ax[1].plot(h["m"], h["c"], "k+")
    ax[1].set(xlabel="m", ylabel="c", title="Daerah kepercayaan")
    plt.show()
