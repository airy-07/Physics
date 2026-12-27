"""
Gelombang Elektromagnetik Bidang.

    E = E0 cos(kz - wt) x^ ,  B = (E0/c) cos(kz - wt) y^ ,  w = c k
    intensitas rata-rata I = eps0 c E0^2 / 2 ,  tekanan radiasi = I/c (diserap)
Di batas dua medium (datang tegak lurus dan menurut Fresnel):
    R = [(n1 - n2)/(n1 + n2)]^2 ,   sudut Brewster tan(b) = n2/n1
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

C = 299792458.0
EPS0 = 8.8541878128e-12
H = 6.62607015e-34


def sifat_gelombang(panjang_gelombang, E0):
    """Dict berisi frekuensi, B0, intensitas, tekanan radiasi, dan energi foton."""
    f = C / panjang_gelombang
    I = EPS0 * C * E0**2 / 2
    return {"frekuensi (Hz)": f, "B0 (T)": E0 / C, "intensitas (W/m^2)": I,
            "tekanan radiasi (Pa)": I / C, "energi foton (eV)": H * f / 1.602176634e-19}


def fresnel(n1, n2, sudut):
    """
    Reflektansi (R_s, R_p) untuk sudut datang dalam radian.
    Pantulan sempurna otomatis menghasilkan R = 1.
    """
    ci = np.cos(sudut)
    ct = np.sqrt(1 - (n1 / n2 * np.sin(sudut))**2 + 0j)
    rs = (n1 * ci - n2 * ct) / (n1 * ci + n2 * ct)
    rp = (n2 * ci - n1 * ct) / (n2 * ci + n1 * ct)
    return np.abs(rs)**2, np.abs(rp)**2


if __name__ == '__main__':
    print("=== GELOMBANG ELEKTROMAGNETIK ===")
    lam = tanya("Panjang gelombang (nm)", 550.0) * 1e-9
    for nama, nilai in sifat_gelombang(lam, 1000.0).items():
        print(f"  {nama:22s} = {nilai:.4e}")
    n1, n2 = 1.0, 1.5
    print(f"Udara ke kaca: R tegak lurus = {fresnel(n1, n2, 0.0)[0]:.4f}, "
          f"sudut Brewster = {np.degrees(np.arctan(n2 / n1)):.2f} derajat, "
          f"R_p di sana = {fresnel(n1, n2, np.arctan(n2 / n1))[1]:.1e}")
    print(f"Kaca ke udara: sudut kritis = {np.degrees(np.arcsin(n1 / n2)):.2f} derajat")
    fig = plt.figure(figsize=(11, 4))
    ax = fig.add_subplot(121, projection="3d")
    z = np.linspace(0, 2, 200)
    ax.plot(z, np.cos(2 * np.pi * z), 0 * z, "r", label="E")
    ax.plot(z, 0 * z, np.cos(2 * np.pi * z), "b", label="cB")
    ax.set(xlabel="z/λ", ylabel="E", zlabel="cB")
    ax.legend()
    ax = fig.add_subplot(122)
    s = np.radians(np.linspace(0, 90, 300))
    Rs, Rp = fresnel(n1, n2, s)
    ax.plot(np.degrees(s), Rs, label="R_s")
    ax.plot(np.degrees(s), Rp, label="R_p")
    ax.set(xlabel="Sudut datang (derajat)", ylabel="Reflektansi", title="Udara ke kaca")
    ax.legend()
    plt.show()
