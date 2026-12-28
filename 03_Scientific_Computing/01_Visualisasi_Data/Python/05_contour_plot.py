"""
Plot Kontur, garis medan, dan medan vektor.

Garis medan selalu tegak lurus garis ekipotensial karena E = -grad V.
- contour / contourf : garis dan daerah bernilai sama
- streamplot         : garis medan
- quiver             : panah medan
"""
import numpy as np
import matplotlib.pyplot as plt


def medan_muatan(muatan, X, Y):
    """
    Potensial dan medan listrik (satuan k = 1).

    Parameter:
        muatan (list) : [(q, x, y), ...].
    Kembalian:
        tuple (V, Ex, Ey).
    """
    V, Ex, Ey = (np.zeros_like(X) for _ in range(3))
    for q, x0, y0 in muatan:
        dx, dy = X - x0, Y - y0
        r = np.hypot(dx, dy)
        V += q / r
        Ex += q * dx / r**3
        Ey += q * dy / r**3
    return V, Ex, Ey


if __name__ == '__main__':
    print("=== PLOT KONTUR ===")
    s = np.linspace(-3, 3, 200)             # 200 titik: tidak tepat mengenai muatan
    X, Y = np.meshgrid(s, s)
    V, Ex, Ey = medan_muatan([(1, -1, 0), (-1, 1, 0)], X, Y)
    gy, gx = np.gradient(V, s, s)
    jauh = (np.hypot(X - 1, Y) > 0.7) & (np.hypot(X + 1, Y) > 0.7)
    jauh[[0, -1]] = jauh[:, [0, -1]] = False
    print(f"Cek E = -grad V di luar muatan: galat maksimum = {np.max(np.abs(gx + Ex)[jauh]):.1e}")
    fig, ax = plt.subplots(1, 2, figsize=(11, 5), layout="constrained")
    tingkat = np.linspace(-3, 3, 25)
    p = ax[0].contourf(X, Y, V, tingkat, cmap="RdBu_r", extend="both")
    c = ax[0].contour(X, Y, V, tingkat[::3], colors="k", linewidths=0.6)
    ax[0].clabel(c, fontsize=7)
    ax[0].streamplot(s, s, Ex, Ey, color="0.3", linewidth=0.7, density=1.2)
    fig.colorbar(p, ax=ax[0], label="V")
    ax[0].set(title="Ekipotensial dan garis medan dipol", aspect="equal", xlabel="x", ylabel="y")
    L, E = slice(None, None, 12), np.hypot(Ex, Ey)
    ax[1].quiver(X[L, L], Y[L, L], (Ex / E)[L, L], (Ey / E)[L, L], np.log10(E)[L, L])
    ax[1].set(title="Arah medan, warna = log₁₀|E|", aspect="equal", xlabel="x", ylabel="y")
    plt.show()
