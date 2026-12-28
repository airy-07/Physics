"""
FDTD 2D ragam TMz (Ez, Hx, Hy) dengan lapisan serap PML.

    Ez_t = Hy_x - Hx_y ,   Hx_t = -Ez_y ,   Hy_t = Ez_x      (c = 1)
PML (Perfectly Matched Layer, bentuk Berenger): Ez dipecah menjadi Ezx + Ezy, masing-masing
teredam hanya pada arahnya. Syarat Courant: dt <= dx/sqrt(2). Contoh: sumber titik, dan
lensa dielektrik yang memfokuskan gelombang bidang.
"""
import numpy as np
import matplotlib.pyplot as plt


def koefisien_pml(n, tebal, dt, geser=0.0, R0=1e-6):
    """Koefisien (a, b) pembaruan f = a f + b (turunan) dengan konduktivitas kubik di tepi."""
    i = np.arange(n) + geser
    jarak = np.maximum(np.maximum(tebal - i, i - (n - 1 + 2 * geser - tebal)), 0) / tebal
    s = -4 * np.log(R0) / (2 * tebal) * jarak**3
    return (1 - s * dt / 2) / (1 + s * dt / 2), dt / (1 + s * dt / 2)


def fdtd_2d(eps_r, langkah, sumber, pml=12, dt=0.5, rekam=(), rata_dari=None):
    """
    Simulasi TMz pada kisi dx = 1.

    Parameter:
        eps_r (ndarray)   : permitivitas relatif (ny, nx).
        sumber (callable) : f(n, Ez) menambah sumber ke Ez langsung.
        rekam (iter)      : titik (iy, ix) yang direkam.
        rata_dari (int)   : mulai merata-ratakan Ez^2 pada langkah ini.
    Kembalian:
        tuple (Ez, rekaman, intensitas rata-rata atau None).
    """
    ny, nx = eps_r.shape
    Ezx, Ezy = np.zeros((ny, nx)), np.zeros((ny, nx))
    Hx, Hy = np.zeros((ny - 1, nx)), np.zeros((ny, nx - 1))
    ax, bx = koefisien_pml(nx, pml, dt)
    ay, by = (k[:, None] for k in koefisien_pml(ny, pml, dt))
    ahx, bhx = koefisien_pml(nx - 1, pml, dt, 0.5)
    ahy, bhy = (k[:, None] for k in koefisien_pml(ny - 1, pml, dt, 0.5))
    catat, I = np.empty((langkah, len(rekam))), np.zeros((ny, nx))
    for n in range(langkah):
        Ez = Ezx + Ezy
        Hx = ahy * Hx - bhy * (Ez[1:] - Ez[:-1])
        Hy = ahx * Hy + bhx * (Ez[:, 1:] - Ez[:, :-1])
        Ezx[:, 1:-1] = ax[1:-1] * Ezx[:, 1:-1] + bx[1:-1] / eps_r[:, 1:-1] * (Hy[:, 1:] - Hy[:, :-1])
        Ezy[1:-1] = ay[1:-1] * Ezy[1:-1] - by[1:-1] / eps_r[1:-1] * (Hx[1:] - Hx[:-1])
        sumber(n, Ezx)
        Ez = Ezx + Ezy
        catat[n] = [Ez[p] for p in rekam]
        if rata_dari is not None and n >= rata_dari:
            I += Ez**2
    return Ez, catat, I / (langkah - rata_dari) if rata_dari is not None else None


def uji_pml(n=100, langkah=300):
    """Pantulan relatif PML: bandingkan dengan kisi sangat besar yang belum terpantul."""
    pulsa = lambda t: np.exp(-((t - 30) / 8)**2) * (t - 30) / 8

    def jalankan(N):
        c = N // 2

        def sumber(t, E):
            E[c, c] += pulsa(t)
        return fdtd_2d(np.ones((N, N)), langkah, sumber, rekam=[(c, c + n // 2 - 14)])[1][:, 0]
    kecil, besar = jalankan(n), jalankan(n + 160)
    return np.max(np.abs(kecil - besar)) / np.max(np.abs(besar))


if __name__ == '__main__':
    print("=== FDTD 2D ===")
    print(f"Pantulan PML 12 sel = {uji_pml():.1e} dari medan puncak")
    ny, nx, lam, R, n_lensa = 240, 320, 16.0, 60.0, 1.5
    Y, X = np.mgrid[:ny, :nx].astype(float)
    # Lensa datar-cembung: muka datar di x = 90, muka lengkung berjari-jari R
    tebal = 25.0
    lensa = (X > 90) & (np.hypot(X - (90 + tebal - R), Y - ny / 2) < R)
    eps = np.where(lensa, n_lensa**2, 1.0)
    w = 2 * np.pi / lam * 0.5
    bukaan = np.exp(-((np.arange(ny) - ny / 2) / 45.0)**4)

    def gelombang(n, E):
        E[:, 40] += 0.1 * min(1, n / 60) * np.sin(w * n) * bukaan

    Ez, _, I = fdtd_2d(eps, 1000, gelombang, rata_dari=800)
    poros = np.convolve(I[ny // 2, :], np.ones(9) / 9, "same")
    fokus = 125 + np.argmax(poros[125:nx - 15])
    print(f"Fokus lensa n = 1,5: {fokus - 115:.0f} sel dari puncak lensa, optika geometri R/(n - 1) = {R / (n_lensa - 1):.0f} sel")
    print(f"Penguatan intensitas di fokus = {poros[fokus] / poros[70]:.1f} kali. Fokus lebih dekat karena difraksi dan aberasi sferis")
    fig, ax = plt.subplots(1, 2, figsize=(12, 4), layout="constrained")
    m = np.abs(Ez).max() * 0.7
    for a, data, warna, judul in ((ax[0], Ez, "RdBu_r", "Medan Ez"), (ax[1], I, "inferno", "Intensitas rata-rata")):
        a.imshow(data, origin="lower", cmap=warna, **({"vmin": -m, "vmax": m} if data is Ez else {}))
        a.contour(lensa, [0.5], colors="g", linewidths=1)
        a.set(xlabel="x (sel)", ylabel="y (sel)", title=judul)
    plt.show()
