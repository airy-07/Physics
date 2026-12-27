"""
Model Energi Surya: daya panel dan kurva arus-tegangan.

    P = G A eta [1 - beta (T_sel - 25)] ,   T_sel = T_udara + (NOCT - 20)/800 G
Kurva I-V modul (model satu dioda ideal):
    I = I_L - I_0 [exp(V/(n N_s V_T)) - 1] ,   V_T = k T/q
Titik daya maksimum (MPP) adalah maksimum P = I V.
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

KB_Q = 8.617333262e-5       # k/q (V/K)


def suhu_sel(G, T_udara, NOCT=45.0):
    """Suhu sel (C) untuk radiasi G (W/m^2) dan suhu udara (C)."""
    return T_udara + (NOCT - 20) / 800 * G


def daya_panel(G, T_udara, luas=1.7, efisiensi=0.20, beta=0.004, NOCT=45.0):
    """Daya listrik (W) panel surya."""
    return np.maximum(0, G * luas * efisiensi * (1 - beta * (suhu_sel(G, T_udara, NOCT) - 25)))


def kurva_iv(G=1000.0, T=25.0, Isc=9.8, Voc=40.0, sel=60, n=1.2, titik=2000):
    """
    Kurva I-V modul.

    Parameter:
        Isc, Voc : arus hubung singkat (A) dan tegangan terbuka (V) pada 1000 W/m^2, 25 C.
    Kembalian:
        tuple (V, I).
    """
    VT = n * sel * KB_Q * (T + 273.15)
    Voc_T = Voc * (1 - 0.003 * (T - 25))        # Voc turun sekitar 0,3 %/C
    I0 = Isc / (np.exp(Voc_T / VT) - 1)
    IL = Isc * G / 1000
    V = np.linspace(0, VT * np.log(IL / I0 + 1), titik)
    return V, IL - I0 * (np.exp(V / VT) - 1)


if __name__ == '__main__':
    print("=== MODEL ENERGI SURYA ===")
    G_maks = tanya("Radiasi puncak (W/m^2)", 900.0)
    jam = np.linspace(0, 24, 1441)
    G = G_maks * np.maximum(0, np.sin(np.pi * (jam - 6) / 12))
    P = daya_panel(G, 28 + 4 * np.cos(2 * np.pi * (jam - 14) / 24))
    E = np.sum(P[:-1] + P[1:]) / 2 * jam[1] / 1000
    print(f"Radiasi harian = {np.sum(G) * jam[1] / 1000:.2f} kWh/m^2, energi panel 340 Wp = {E:.2f} kWh/hari")
    print(f"Untuk kebutuhan 8 kWh/hari dibutuhkan {int(np.ceil(8 / (0.8 * E)))} panel (rugi sistem 20 %)")
    fig, ax = plt.subplots(1, 2, figsize=(10, 4))
    ax[0].plot(jam, P)
    ax[0].set(xlabel="Jam", ylabel="Daya (W)")
    for g, T in ((1000, 25), (1000, 60), (500, 25)):
        V, I = kurva_iv(g, T)
        i = np.argmax(V * I)
        print(f"  G = {g:4d}, T = {T}: MPP {V[i] * I[i]:.0f} W pada {V[i]:.1f} V, faktor isi = {V[i] * I[i] / (V[-1] * I[0]):.3f}")
        ax[1].plot(V, I, label=f"{g} W/m², {T} °C")
        ax[1].plot(V[i], I[i], "ko")
    ax[1].set(xlabel="V (V)", ylabel="I (A)")
    ax[1].legend()
    plt.show()
