"""
Distribusi Cahaya: iluminansi (lux) dan PAR.

Lampu titik Lambertian setinggi h di atas bidang:
    E = I0 cos^(m+1)(theta) / d^2 ,   I0 = (m + 1) Phi / (2 pi)
PAR (Photosynthetically Active Radiation, 400-700 nm) dinyatakan sebagai PPFD dalam
umol foton/(m^2 s). Konversi PPFD = lux * faktor bergantung pada spektrum lampu,
misalnya 0,0185 untuk Matahari. DLI = jumlah foton per hari dalam mol/m^2.
"""
import numpy as np
import matplotlib.pyplot as plt


def tanya(teks, bawaan):
    """Meminta masukan pengguna; tekan Enter untuk memakai nilai bawaan."""
    try:
        jawaban = input(f"{teks} [{bawaan}]: ").strip()
    except EOFError:
        print()
        jawaban = ""
    return type(bawaan)(jawaban) if jawaban else bawaan

FAKTOR_PAR = {"matahari": 0.0185, "led putih": 0.015, "HPS": 0.0122}      # (umol/m^2/s)/lux


def iluminansi(lampu, X, Y, h, m=1.0):
    """
    Iluminansi (lux) di bidang horizontal.

    Parameter:
        lampu (list) : [(fluks dalam lumen, x, y dalam m), ...].
        h (float)    : tinggi lampu di atas bidang (m).
        m (float)    : orde Lambertian; 1 = difus, makin besar makin terfokus.
    """
    E = np.zeros(np.broadcast(X, Y).shape)
    for fluks, x0, y0 in lampu:
        d2 = (X - x0)**2 + (Y - y0)**2 + h**2
        E += (m + 1) * fluks / (2 * np.pi) * (h / np.sqrt(d2))**(m + 1) / d2
    return E


def lux_ke_ppfd(lux, sumber="matahari"):
    """Konversi lux menjadi PPFD (umol/m^2/s)."""
    return lux * FAKTOR_PAR[sumber]


def dli(ppfd, jam):
    """Daily Light Integral (mol/m^2/hari) untuk PPFD tetap selama `jam` jam."""
    return ppfd * jam * 3600 / 1e6


if __name__ == '__main__':
    print("=== DISTRIBUSI CAHAYA (LUX DAN PAR) ===")
    h = tanya("Tinggi lampu di atas tanaman (m)", 0.5)
    lampu = [(4000, x, y) for x in (0.4, 1.2, 2.0) for y in (0.3, 0.9)]
    X, Y = np.meshgrid(np.linspace(0, 2.4, 121), np.linspace(0, 1.2, 61))
    E = iluminansi(lampu, X, Y, h)
    P = lux_ke_ppfd(E, "led putih")
    print(f"Enam lampu LED 4000 lm pada meja 2,4 x 1,2 m: rata-rata {E.mean():.0f} lux = {P.mean():.0f} umol/m^2/s")
    print(f"Keseragaman min/rata-rata = {E.min() / E.mean():.2f}, DLI 16 jam = {dli(P.mean(), 16):.1f} mol/m^2/hari")
    luas = np.linspace(-200, 200, 4001)
    satu = iluminansi([(1000, 0, 0)], *np.meshgrid(luas, luas[:1] * 0), 1.0)[0]
    r = np.linspace(0, 200, 400_001)
    total = np.sum(iluminansi([(1000, 0, 0)], r, 0 * r, 1.0) * 2 * np.pi * r) * r[1]
    print(f"Kekekalan fluks: 1000 lm terkumpul di bidang luas = {total:.1f} lm")
    print(f"Matahari 85000 lux = {lux_ke_ppfd(85000):.0f} umol/m^2/s")
    plt.contourf(X, Y, P, 20, cmap="YlGn")
    plt.colorbar(label="PPFD (µmol/m²/s)")
    plt.gca().set_aspect("equal")
    plt.xlabel("x (m)")
    plt.ylabel("y (m)")
    plt.show()
