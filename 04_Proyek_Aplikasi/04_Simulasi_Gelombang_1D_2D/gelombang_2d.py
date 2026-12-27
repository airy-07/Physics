"""
Proyek: Gelombang 2D, difraksi dan interferensi dua celah.

    u_tt = c^2 (u_xx + u_yy) - 2 s(x, y) u_t
s adalah lapisan peredam di tepi agar gelombang tidak memantul. Syarat stabil: c dt/dx <=
1/sqrt(2). Pola intensitas jauh dibandingkan dengan sudut maksimum d sin(theta) = m lambda.
"""
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

HASIL = Path(__file__).resolve().parent / "hasil"


def lapisan_peredam(nx, ny, tebal, kuat):
    """Koefisien redaman yang membesar secara kuadratik ke arah tepi."""
    def tepi(n):
        i = np.arange(n)
        return np.clip(1 - np.minimum(i, n - 1 - i) / tebal, 0, 1)**2
    return kuat * np.maximum(tepi(nx)[None, :], tepi(ny)[:, None])


def simulasi_2d(nx, ny, langkah, dinding, sumber, c=1.0, dx=1.0, cfl=0.6, simpan_tiap=0, rata_dari=None):
    """
    Gelombang 2D dengan leapfrog.

    Parameter:
        dinding (ndarray bool): True di tempat u = 0 (penghalang), ukuran (ny, nx).
        sumber (callable)     : f(t, u) yang mengubah u langsung untuk memberi sumber.
        simpan_tiap (int)     : simpan bingkai setiap sekian langkah (0 = tidak).
        rata_dari (int)       : mulai merata-ratakan u^2 pada langkah ini.
    Kembalian:
        dict: u akhir, bingkai (array), intensitas rata-rata (atau None).
    """
    dt = cfl * dx / c
    g = lapisan_peredam(nx, ny, 30, 0.15) * dt
    C = (c * dt / dx)**2
    lama = np.zeros((ny, nx))
    kini, bingkai = lama.copy(), []
    I = np.zeros((ny, nx))
    for n in range(langkah):
        lap = np.zeros_like(kini)
        lap[1:-1, 1:-1] = kini[2:, 1:-1] + kini[:-2, 1:-1] + kini[1:-1, 2:] + kini[1:-1, :-2] - 4 * kini[1:-1, 1:-1]
        baru = (2 * kini - (1 - g) * lama + C * lap) / (1 + g)
        sumber(n * dt, baru)
        baru[dinding] = 0
        lama, kini = kini, baru
        if simpan_tiap and n % simpan_tiap == 0:
            bingkai.append(kini.astype(np.float32))
        if rata_dari is not None and n >= rata_dari:
            I += kini**2
    return {"u": kini, "bingkai": np.array(bingkai), "I": I / (langkah - rata_dari) if rata_dari is not None else None}


def susunan_dua_celah(nx, ny, x_dinding, jarak, lebar):
    """Dinding tegak di kolom x_dinding dengan dua celah berjarak `jarak` (pusat ke pusat)."""
    dinding = np.zeros((ny, nx), dtype=bool)
    dinding[:, x_dinding:x_dinding + 3] = True
    for tanda in (-1, 1):
        y = ny // 2 + tanda * jarak // 2
        dinding[y - lebar // 2:y + lebar // 2 + 1, x_dinding:x_dinding + 3] = False
    return dinding


def sumber_bidang(lam, kolom=35, c=1.0):
    """Sumber gelombang bidang sinus (panjang gelombang lam) yang dinyalakan perlahan."""
    w = 2 * np.pi * c / lam

    def sumber(t, u):
        u[:, kolom] += 0.2 * min(1.0, t / (3 * lam)) * np.sin(w * t)
    return sumber


def run_project():
    """Simulasi dua celah dan perbandingan sudut maksimum dengan teori."""
    nx, ny, lam, jarak = 420, 500, 14.0, 56
    x0 = 70
    h = simulasi_2d(nx, ny, 1600, susunan_dua_celah(nx, ny, x0, jarak, 8), sumber_bidang(lam), rata_dari=1100)
    R = 270                                     # intensitas pada busur berjari-jari R dari pusat celah
    sudut = np.radians(np.linspace(-45, 45, 361))
    ix = np.round(x0 + 2 + R * np.cos(sudut)).astype(int)
    iy = np.round(ny // 2 + R * np.sin(sudut)).astype(int)
    I = np.convolve(h["I"][iy, ix], np.ones(5) / 5, "same")
    I /= I.max()
    print(f"Dua celah berjarak {jarak} sel, panjang gelombang {lam:.0f} sel")
    for m in (0, 1, 2):
        teori = np.degrees(np.arcsin(m * lam / jarak))
        nilai = []
        for tanda in ((1,) if m == 0 else (-1, 1)):
            daerah = np.abs(np.degrees(sudut) - tanda * teori) < 5
            nilai.append(abs(np.degrees(sudut[daerah][np.argmax(I[daerah])])))
        print(f"  Orde {m}: sudut simulasi = {np.mean(nilai):.1f} derajat, teori = {teori:.1f} derajat")
    fig, ax = plt.subplots(1, 2, figsize=(11, 5), layout="constrained")
    ax[0].imshow(h["u"], origin="lower", cmap="RdBu_r", vmin=-0.6 * np.abs(h["u"]).max(), vmax=0.6 * np.abs(h["u"]).max())
    ax[0].plot(ix, iy, "k:", lw=1)
    ax[0].set(xlabel="x (sel)", ylabel="y (sel)", title="Simpangan gelombang")
    ax[1].plot(np.degrees(sudut), I)
    for m in (-2, -1, 0, 1, 2):
        ax[1].axvline(np.degrees(np.arcsin(m * lam / jarak)), color="gray", ls=":")
    ax[1].set(xlabel="Sudut (derajat)", ylabel="Intensitas", title="Garis putus: d sin θ = mλ")
    HASIL.mkdir(exist_ok=True)
    fig.savefig(HASIL / "dua_celah.png", dpi=100)
    print("Tersimpan: hasil/dua_celah.png")


if __name__ == '__main__':
    print("=== PROYEK: GELOMBANG 2D ===")
    run_project()
    plt.show()
