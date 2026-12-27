"""
Menyusun Banyak Plot: subplots, sumbu bersama, GridSpec, dan sumbu kembar.

- plt.subplots(baris, kolom, sharex=True) untuk susunan teratur.
- GridSpec untuk panel berbeda ukuran.
- ax.twinx() untuk dua besaran berbeda satuan pada sumbu x yang sama. Pakai seperlunya,
  karena dua skala mudah disalahartikan.
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec


def osilator_teredam(t, w0=2.0, gamma=0.15):
    """Posisi, kecepatan, dan energi (m = 1) osilator teredam dengan x(0) = 1, v(0) = 0."""
    w = np.sqrt(w0**2 - gamma**2)
    e = np.exp(-gamma * t)
    x = e * (np.cos(w * t) + gamma / w * np.sin(w * t))
    v = -e * w0**2 / w * np.sin(w * t)
    return x, v, (v**2 + w0**2 * x**2) / 2


if __name__ == '__main__':
    print("=== SUBPLOT ===")
    t = np.linspace(0, 20, 800)
    x, v, E = osilator_teredam(t)
    fig, ax = plt.subplots(3, 1, sharex=True, figsize=(7, 6), layout="constrained")
    for a, y, nama in zip(ax, (x, v, E), ("x (m)", "v (m/s)", "E (J)")):
        a.plot(t, y)
        a.set_ylabel(nama)
        a.grid(alpha=0.3)
    ax[-1].set_xlabel("t (s)")
    fig.suptitle("Sumbu waktu bersama")

    fig = plt.figure(figsize=(9, 5), layout="constrained")
    g = GridSpec(2, 3, figure=fig)
    besar = fig.add_subplot(g[:, :2])
    besar.plot(x, v)
    besar.set(xlabel="x (m)", ylabel="v (m/s)", title="Ruang fase")
    atas = fig.add_subplot(g[0, 2])
    atas.semilogy(t, E)
    atas.set(xlabel="t (s)", ylabel="E (J)", title="Energi (log)")
    bawah = fig.add_subplot(g[1, 2])
    f = np.fft.rfftfreq(len(t), t[1])
    bawah.plot(f[:40], np.abs(np.fft.rfft(x))[:40])
    bawah.set(xlabel="f (Hz)", ylabel="|X(f)|", title="Spektrum")
    m = np.polyfit(t, np.log(E), 1)[0]
    print(f"Laju peluruhan energi dari kemiringan semilog = {-m:.4f} (teori 2 gamma = 0.3000)")
    print("Dua gambar dibuat: sumbu bersama dan GridSpec")
    plt.show()
