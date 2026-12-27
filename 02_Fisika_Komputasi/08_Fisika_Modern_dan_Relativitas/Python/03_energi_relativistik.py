"""
Energi dan Momentum Relativistik.

    E = gamma m c^2 ,  p = gamma m v ,  E^2 = (pc)^2 + (m c^2)^2 ,  K = (gamma - 1) m c^2
Untuk v << c, K mendekati m v^2/2. Energi ikat inti: B = [Z m_H + N m_n - M] c^2.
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

MEV_PER_U = 931.49410242
MC2_ELEKTRON, MC2_PROTON = 0.51099895, 938.27208816      # MeV
M_H, M_N = 1.00782503223, 1.00866491595                   # massa atom hidrogen dan neutron (u)


def dari_energi_kinetik(K, mc2):
    """gamma, v/c, dan pc (satuan K) dari energi kinetik K dan energi diam mc2."""
    g = 1 + K / mc2
    return g, np.sqrt(1 - 1 / g**2), np.sqrt(K**2 + 2 * K * mc2)


def energi_ikat(Z, A, massa_atom):
    """Energi ikat inti (MeV) dari massa atom (u)."""
    return (Z * M_H + (A - Z) * M_N - massa_atom) * MEV_PER_U


if __name__ == '__main__':
    print("=== ENERGI RELATIVISTIK ===")
    K = tanya("Energi kinetik (MeV)", 1.0)
    for nama, mc2 in (("Elektron", MC2_ELEKTRON), ("Proton", MC2_PROTON)):
        g, b, pc = dari_energi_kinetik(K, mc2)
        print(f"  {nama:8s}: gamma = {g:.5f}, v = {b:.6f} c, pc = {pc:.4f} MeV, "
              f"cek E^2 - (pc)^2 = {np.sqrt((K + mc2)**2 - pc**2):.6f} MeV")
    g, b, _ = dari_energi_kinetik(6.8e6, MC2_PROTON)
    print(f"  Proton LHC 6,8 TeV: gamma = {g:.0f}, c - v = {(1 / (2 * g**2)) * 299792458:.2f} m/s")
    print("Energi ikat per nukleon:")
    for nama, Z, A, M in (("He-4", 2, 4, 4.00260325413), ("Fe-56", 26, 56, 55.93493633), ("U-235", 92, 235, 235.0439301)):
        print(f"  {nama:6s}: {energi_ikat(Z, A, M) / A:.3f} MeV")
    dm = 2.01410177812 + 3.01604928199 - 4.00260325413 - M_N
    print(f"Fusi D + T -> He + n melepas {dm * MEV_PER_U:.3f} MeV")
    b = np.linspace(0, 0.99, 400)
    plt.plot(b, 1 / np.sqrt(1 - b**2) - 1, label="Relativistik")
    plt.plot(b, b**2 / 2, "--", label="Newton")
    plt.xlabel("v/c")
    plt.ylabel("K / mc²")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()
