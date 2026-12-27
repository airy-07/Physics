"""
FDM: persamaan gelombang 1D dan dispersi numerik.

    u_tt = c^2 u_xx ,   skema leapfrog dengan bilangan Courant S = c dt/dx <= 1
Hubungan dispersi numerik:
    sin(w dt/2) = S sin(k dx/2)
Gelombang pendek (sedikit titik per panjang gelombang) merambat terlalu lambat. Pada S = 1
skema ini tepat (langkah ajaib).
"""
import numpy as np
import matplotlib.pyplot as plt


def kecepatan_fase(kdx, S):
    """Rasio kecepatan fase numerik terhadap c."""
    return 2 * np.arcsin(S * np.sin(kdx / 2)) / (S * kdx)


def leapfrog(f, N, S, langkah):
    """Gelombang berjalan ke kanan pada N titik periodik di [0, 1); f(x) adalah bentuk awalnya."""
    x = np.arange(N) / N
    lama, kini = f(x), f((x - S / N) % 1)
    for _ in range(langkah - 1):
        lama, kini = kini, 2 * kini - lama + S**2 * (np.roll(kini, 1) + np.roll(kini, -1) - 2 * kini)
    return x, kini


if __name__ == '__main__':
    print("=== FDM: GELOMBANG 1D DAN DISPERSI NUMERIK ===")
    print("Kecepatan fase numerik / c untuk S = 0,5:")
    for ppw in (5, 10, 20, 40):
        # diukur dari simulasi: pergeseran fase satu ragam Fourier
        m, n = 8, 4 * ppw
        k = 2 * np.pi / ppw
        x, u = leapfrog(lambda x: np.cos(2 * np.pi * m * x), m * ppw, 0.5, n)
        fase = -np.angle(np.fft.rfft(u)[m])
        teori = kecepatan_fase(k, 0.5)
        putar = 2 * np.pi * round((teori * k * 0.5 * n - fase) / (2 * np.pi))
        print(f"  {ppw:2d} titik per panjang gelombang: simulasi {(fase + putar) / (k * 0.5 * n):.5f}, teori {teori:.5f}")
    pulsa = lambda x: np.exp(-((x - 0.3) / 0.02)**2)
    fig, ax = plt.subplots(1, 2, figsize=(10, 4), layout="constrained")
    for S in (1.0, 0.5):
        x, u = leapfrog(pulsa, 200, S, int(200 / S))          # tepat satu putaran
        print(f"Satu putaran dengan S = {S}: galat maksimum = {np.max(np.abs(u - pulsa(x))):.2e}")
        ax[0].plot(x, u, label=f"S = {S}")
    ax[0].set(xlabel="x", ylabel="u", title="Pulsa setelah satu putaran")
    ax[0].legend()
    k = np.linspace(0.01, np.pi, 200)
    for S in (0.25, 0.5, 0.9, 1.0):
        ax[1].plot(k, kecepatan_fase(k, S), label=f"S = {S}")
    ax[1].set(xlabel="k Δx", ylabel="v fase / c", title="Dispersi numerik")
    ax[1].legend()
    plt.show()
