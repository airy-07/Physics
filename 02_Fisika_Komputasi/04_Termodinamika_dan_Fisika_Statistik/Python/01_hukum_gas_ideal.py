"""
Hukum Gas Ideal dan proses termodinamika.

    P V = n R T
Usaha oleh gas untuk proses dari V1 ke V2:
    isobarik   : W = P (V2 - V1)
    isotermal  : W = n R T ln(V2/V1)
    adiabatik  : P V^gamma tetap, W = (P1 V1 - P2 V2)/(gamma - 1)
Gas nyata didekati dengan van der Waals: (P + a n^2/V^2)(V - n b) = n R T.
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

R_GAS = 8.314462618         # J/(mol K)


def tekanan_ideal(n, V, T):
    """Tekanan (Pa) gas ideal: n (mol), V (m^3), T (K)."""
    return n * R_GAS * T / V


def tekanan_van_der_waals(n, V, T, a, b):
    """Tekanan (Pa) gas van der Waals; a (Pa m^6/mol^2), b (m^3/mol)."""
    return n * R_GAS * T / (V - n * b) - a * n**2 / V**2


def usaha(proses, n, T1, V1, V2, gamma=5 / 3):
    """Usaha (J) yang dilakukan gas dan suhu akhir (K) untuk proses dari V1 ke V2."""
    if proses == "isobarik":
        return tekanan_ideal(n, V1, T1) * (V2 - V1), T1 * V2 / V1
    if proses == "isotermal":
        return n * R_GAS * T1 * np.log(V2 / V1), T1
    if proses == "adiabatik":
        T2 = T1 * (V1 / V2)**(gamma - 1)
        return n * R_GAS * (T1 - T2) / (gamma - 1), T2
    raise ValueError(f"Proses tidak dikenal: {proses}")


if __name__ == '__main__':
    print("=== HUKUM GAS IDEAL ===")
    n, T = tanya("Jumlah mol", 1.0), tanya("Suhu (K)", 300.0)
    V1, V2 = 0.01, 0.02
    print(f"P pada V = 10 L: {tekanan_ideal(n, V1, T) / 1000:.2f} kPa")
    print(f"P gas CO2 van der Waals: {tekanan_van_der_waals(n, V1, T, 0.3640, 4.267e-5) / 1000:.2f} kPa")
    V = np.linspace(V1, V2, 2001)
    kurva = {"isobarik": np.full_like(V, tekanan_ideal(n, V1, T)), "isotermal": tekanan_ideal(n, V, T),
             "adiabatik": tekanan_ideal(n, V1, T) * (V1 / V)**(5 / 3)}
    for nama, P in kurva.items():
        W, T2 = usaha(nama, n, T, V1, V2)
        numerik = np.sum(np.diff(V) * (P[1:] + P[:-1]) / 2)
        print(f"  {nama:10s}: W = {W:8.2f} J (integral numerik {numerik:8.2f} J), T akhir = {T2:.1f} K")
        plt.plot(V * 1000, P / 1000, label=nama)
    plt.xlabel("V (L)")
    plt.ylabel("P (kPa)")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()
