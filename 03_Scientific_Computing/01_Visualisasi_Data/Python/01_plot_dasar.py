"""
Plot Dasar dengan Matplotlib.

Empat jenis plot yang paling sering dipakai: garis, titik dengan batang galat,
histogram, dan sumbu logaritmik. Kebiasaan baik: selalu beri nama besaran dan satuan
pada sumbu, legenda bila ada lebih dari satu data, dan simpan dengan resolusi cukup.
"""
import numpy as np
import matplotlib.pyplot as plt


def plot_osilator(ax, gamma=0.2):
    """Plot garis: osilator ideal dan teredam."""
    t = np.linspace(0, 10, 200)
    ax.plot(t, np.cos(t), label="Ideal")
    ax.plot(t, np.exp(-gamma * t) * np.cos(t), "--", label="Teredam")
    ax.set(xlabel="t (s)", ylabel="x (m)", title="Plot garis")
    ax.legend()


def plot_galat(ax):
    """Plot titik dengan batang galat."""
    x = np.arange(1, 7)
    ax.errorbar(x, 2 * x + 0.3 * np.sin(5 * x), yerr=0.5, fmt="o", capsize=3)
    ax.set(xlabel="Arus (A)", ylabel="Tegangan (V)", title="Data dengan galat")


def plot_histogram(ax, rng):
    """Histogram ternormalisasi dibandingkan dengan rapat peluang teori."""
    ax.hist(rng.normal(size=5000), bins=40, density=True, alpha=0.5)
    s = np.linspace(-4, 4, 200)
    ax.plot(s, np.exp(-s**2 / 2) / np.sqrt(2 * np.pi))
    ax.set(xlabel="Nilai", ylabel="Rapat peluang", title="Histogram")


def plot_loglog(ax):
    """Hukum pangkat menjadi garis lurus pada skala log-log."""
    a = np.array([0.387, 0.723, 1.0, 1.524, 5.203, 9.537])
    T = np.array([0.241, 0.615, 1.0, 1.881, 11.862, 29.457])
    ax.loglog(a, T, "o", label="Planet")
    m, c = np.polyfit(np.log(a), np.log(T), 1)
    ax.loglog(a, np.exp(c) * a**m, label=f"T ∝ a^{m:.3f}")
    ax.set(xlabel="a (AU)", ylabel="T (tahun)", title="Skala log-log")
    ax.legend()
    return m


if __name__ == '__main__':
    print("=== PLOT DASAR ===")
    fig, ax = plt.subplots(2, 2, figsize=(9, 7), layout="constrained")
    plot_osilator(ax[0, 0])
    plot_galat(ax[0, 1])
    plot_histogram(ax[1, 0], np.random.default_rng(0))
    m = plot_loglog(ax[1, 1])
    print(f"Pangkat hukum III Kepler dari data planet = {m:.4f} (teori 1.5)")
    for a in ax.flat:
        a.grid(alpha=0.3)
    print('Simpan gambar dengan: fig.savefig("plot_dasar.png", dpi=300)')
    plt.show()
