"""
Animasi Gelombang: gelombang berjalan, gelombang berdiri, dan layangan.

    berjalan : y = A sin(kx - wt)
    berdiri  : y = 2A sin(kx) cos(wt)   (jumlah dua gelombang berlawanan arah)
    layangan : jumlah dua gelombang dengan k dan w berdekatan
Selubung layangan bergerak dengan kecepatan grup dw/dk, bukan kecepatan fase w/k.
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter

SIMPAN = False


def berjalan(x, t, k=1.0, w=1.0, A=1.0):
    """Gelombang berjalan ke arah x positif."""
    return A * np.sin(k * x - w * t)


def berdiri(x, t, k=1.0, w=1.0, A=1.0):
    """Gelombang berdiri dari dua gelombang berlawanan arah."""
    return berjalan(x, t, k, w, A) + berjalan(x, t, k, -w, A)


def layangan(x, t, k1=2.0, k2=2.2, dispersi=np.sqrt):
    """Jumlah dua gelombang; bawaan w = sqrt(k) seperti gelombang air dalam (g = 1)."""
    return berjalan(x, t, k1, dispersi(k1)) + berjalan(x, t, k2, dispersi(k2))


if __name__ == '__main__':
    print("=== ANIMASI GELOMBANG ===")
    x = np.linspace(0, 20 * np.pi, 1000)
    fig, ax = plt.subplots(3, 1, sharex=True, figsize=(8, 6), layout="constrained")
    fungsi = {"Berjalan": berjalan, "Berdiri": berdiri, "Layangan (gelombang air)": layangan}
    garis = []
    for a, nama in zip(ax, fungsi):
        a.set(ylim=(-2.2, 2.2), ylabel="y", title=nama)
        garis.append(a.plot(x, 0 * x)[0])
    ax[-1].set_xlabel("x")

    def bingkai(i):
        for g, f in zip(garis, fungsi.values()):
            g.set_ydata(f(x, 0.1 * i))
        return garis

    anim = FuncAnimation(fig, bingkai, frames=300, interval=30, blit=True)
    anim._init_draw()
    vf, vg = np.sqrt(2.1) / 2.1, (np.sqrt(2.2) - np.sqrt(2.0)) / 0.2
    print(f"Layangan: kecepatan fase = {vf:.4f}, kecepatan grup = {vg:.4f} (teori air dalam: grup = fase/2)")
    print(f"Simpul gelombang berdiri di x = pi selalu diam: |y| maks = "
          f"{max(abs(berdiri(np.pi, s)) for s in np.linspace(0, 6, 50)):.1e}")
    if SIMPAN:
        anim.save("gelombang.gif", writer=PillowWriter(fps=30))
        print("Tersimpan: gelombang.gif")
    plt.show()
