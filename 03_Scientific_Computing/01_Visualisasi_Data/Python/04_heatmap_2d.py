"""
Peta Warna (Heatmap) 2D.

- imshow     : kisi seragam, cepat. Perhatikan origin="lower" dan extent.
- pcolormesh : kisi tidak seragam.
Peta warna berurutan (viridis, inferno) untuk besaran satu arah; peta warna divergen
(RdBu) yang berpusat di nol untuk besaran bertanda. Hindari "jet" karena menyesatkan.
"""
import numpy as np
import matplotlib.pyplot as plt


def interferensi_dua_celah(x, y, d=4.0, lam=1.0):
    """Intensitas rata-rata dua sumber titik berjarak d dengan panjang gelombang lam."""
    k = 2 * np.pi / lam
    r1, r2 = np.hypot(x, y - d / 2), np.hypot(x, y + d / 2)
    return np.abs(np.exp(1j * k * r1) / np.sqrt(r1) + np.exp(1j * k * r2) / np.sqrt(r2))**2


def potensial_dipol(x, y, a=1.0):
    """Potensial dua muatan garis berlawanan di x = +a dan x = -a."""
    return np.log(((x + a)**2 + y**2 + 0.05) / ((x - a)**2 + y**2 + 0.05))


if __name__ == '__main__':
    print("=== HEATMAP 2D ===")
    fig, ax = plt.subplots(1, 2, figsize=(11, 4), layout="constrained")
    x, y = np.linspace(1, 20, 300), np.linspace(-10, 10, 300)
    I = interferensi_dua_celah(*np.meshgrid(x, y))
    p = ax[0].imshow(I, origin="lower", extent=[x[0], x[-1], y[0], y[-1]], cmap="inferno")
    fig.colorbar(p, ax=ax[0], label="Intensitas")
    ax[0].set(xlabel="x (λ)", ylabel="y (λ)", title="Interferensi dua sumber")
    s = np.linspace(-3, 3, 200)
    V = potensial_dipol(*np.meshgrid(s, s))
    m = np.abs(V).max()
    p = ax[1].pcolormesh(s, s, V, cmap="RdBu_r", vmin=-m, vmax=m, shading="auto")
    fig.colorbar(p, ax=ax[1], label="Potensial")
    ax[1].set(xlabel="x", ylabel="y", title="Dipol: peta warna divergen", aspect="equal")
    print(f"Intensitas pada sumbu tengah x = 20: {I[150, -1] * 20:.2f}/r (dua gelombang sefase memberi 4/r)")
    plt.show()
