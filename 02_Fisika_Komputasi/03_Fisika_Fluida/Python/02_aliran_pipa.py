"""
Aliran Pipa: bilangan Reynolds, faktor gesek, dan kehilangan tekanan.

    Re = rho v D / mu    (laminar < 2300, turbulen > 4000)
    Darcy-Weisbach : dP = f (L/D) rho v^2 / 2
    laminar        : f = 64/Re
    turbulen       : 1/sqrt(f) = -2 log10[ e/(3.7 D) + 2.51/(Re sqrt(f)) ]  (Colebrook)
Persamaan Colebrook implisit, diselesaikan dengan iterasi titik tetap.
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


def reynolds(v, D, rho=998.0, mu=1.002e-3):
    """Bilangan Reynolds; nilai bawaan untuk air 20 C."""
    return rho * v * D / mu


def faktor_gesek(Re, kekasaran_relatif=0.0):
    """Faktor gesek Darcy. Daerah transisi 2300-4000 memakai rumus turbulen sebagai perkiraan aman."""
    if Re < 2300:
        return 64 / Re
    s = -1.8 * np.log10((kekasaran_relatif / 3.7)**1.11 + 6.9 / Re)     # Haaland, tebakan awal
    for _ in range(100):
        baru = -2 * np.log10(kekasaran_relatif / 3.7 + 2.51 * s / Re)
        if abs(baru - s) < 1e-13:
            break
        s = baru
    return 1 / baru**2


def kehilangan_tekanan(Q, D, L, kekasaran=0.0, rho=998.0, mu=1.002e-3):
    """
    Penurunan tekanan pipa lurus.

    Parameter:
        Q (m^3/s), D (m), L (m), kekasaran (m).
    Kembalian:
        dict: kecepatan, Re, f, dP (Pa), dan daya pompa ideal (W).
    """
    v = Q / (np.pi * D**2 / 4)
    Re = reynolds(v, D, rho, mu)
    f = faktor_gesek(Re, kekasaran / D)
    dP = f * L / D * rho * v**2 / 2
    return {"v": v, "Re": Re, "f": f, "dP": dP, "daya": dP * Q}


if __name__ == '__main__':
    print("=== ALIRAN PIPA ===")
    Q = tanya("Debit (L/menit)", 20.0) / 60000
    print("Pipa 50 m, kekasaran 0,045 mm (baja):")
    for D in (0.015, 0.020, 0.025, 0.050):
        h = kehilangan_tekanan(Q, D, 50, 4.5e-5)
        print(f"  D = {1000 * D:3.0f} mm: v = {h['v']:.2f} m/s, Re = {h['Re']:6.0f}, f = {h['f']:.4f}, "
              f"dP = {h['dP'] / 1000:7.2f} kPa, daya = {h['daya']:.2f} W")
    for eps in (0, 1e-4, 1e-3, 1e-2):
        Re = np.logspace(3.61, 8, 200)
        plt.loglog(Re, [faktor_gesek(r, eps) for r in Re], label=f"e/D = {eps}")
    Re = np.logspace(2.5, np.log10(2300), 50)
    plt.loglog(Re, 64 / Re, "k", label="Laminar")
    plt.xlabel("Re")
    plt.ylabel("f")
    plt.title("Diagram Moody")
    plt.legend()
    plt.grid(which="both", alpha=0.3)
    plt.show()
