"""
Plot 3D: permukaan, kontur, dan lintasan.

Gunakan projection="3d" saat membuat sumbu. Untuk fungsi dua variabel, peta warna atau
kontur sering lebih mudah dibaca daripada permukaan 3D.
"""
import numpy as np
import matplotlib.pyplot as plt


def lintasan_muatan(t, r=1.0, w=1.0, vz=0.1):
    """Lintasan heliks muatan dalam medan magnet searah sumbu z."""
    return r * np.cos(w * t), r * np.sin(w * t), vz * t


if __name__ == '__main__':
    print("=== PLOT 3D ===")
    X, Y = np.meshgrid(np.linspace(-3, 3, 80), np.linspace(-3, 3, 80))
    Z = np.sinc(3 * np.hypot(X, Y) / np.pi)             # sin(3R)/(3R)
    fig = plt.figure(figsize=(13, 4), layout="constrained")
    ax = fig.add_subplot(131, projection="3d")
    p = ax.plot_surface(X, Y, Z, cmap="viridis")
    fig.colorbar(p, ax=ax, shrink=0.6)
    ax.set(xlabel="x", ylabel="y", title="Permukaan sin(3R)/3R")
    ax = fig.add_subplot(132, projection="3d")
    ax.contour3D(X, Y, X * np.exp(-X**2 - Y**2), 25)
    ax.set(xlabel="x", ylabel="y", title="Kontur 3D")
    ax = fig.add_subplot(133, projection="3d")
    x, y, z = lintasan_muatan(np.linspace(0, 8 * np.pi, 500))
    ax.plot(x, y, z)
    ax.set(xlabel="x", ylabel="y", zlabel="z", title="Muatan dalam medan magnet")
    ax.view_init(elev=25, azim=-60)
    print(f"Permukaan: Z antara {Z.min():.3f} dan {Z.max():.3f}. Putar gambar dengan tetikus.")
    plt.show()
