"""
Efek Terobosan (Tunneling) pada penghalang persegi setinggi V0 dan selebar a.

    E < V0 : T = [1 + V0^2 sinh^2(kappa a) / (4 E (V0 - E))]^-1 ,  kappa = sqrt(2m(V0-E))/hbar
    E > V0 : sinh diganti sin, dengan k' = sqrt(2m(E-V0))/hbar
Untuk penghalang berbentuk sembarang dipakai metode matriks transfer: penghalang dibagi
menjadi irisan tipis dan syarat sambung psi serta psi' dikalikan berurutan.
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

HBAR = 1.054571817e-34
M_E = 9.1093837015e-31
EV = 1.602176634e-19
KONST = np.sqrt(2 * M_E * EV) / HBAR * 1e-9      # k (1/nm) = KONST sqrt(E dalam eV)


def transmisi_persegi(E, V0, a):
    """Peluang terobosan; E dan V0 dalam eV (E != 0), a dalam nm."""
    if np.isclose(E, V0):
        return 1 / (1 + (KONST * a)**2 * V0 / 4)
    s = np.sin(KONST * np.sqrt(E - V0 + 0j) * a)**2       # menjadi -sinh^2 bila E < V0
    return float(1 / (1 + (V0**2 * s / (4 * E * (E - V0))).real))


def transmisi_transfer(E, V, dx):
    """
    Peluang terobosan penghalang sembarang.

    Parameter:
        E (float)   : energi elektron (eV).
        V (ndarray) : potensial tiap irisan (eV); di luar penghalang V = 0.
        dx (float)  : tebal irisan (nm).
    """
    M = np.eye(2, dtype=complex)                # memetakan (psi, psi') dari kiri ke kanan
    for v in V:
        q = KONST * np.sqrt(E - v + 1e-14j)
        M = np.array([[np.cos(q * dx), np.sin(q * dx) / q], [-q * np.sin(q * dx), np.cos(q * dx)]]) @ M
    k = KONST * np.sqrt(E)
    return float(4 / abs(M[0, 0] + M[1, 1] + 1j * (M[1, 0] / k - k * M[0, 1]))**2)


if __name__ == '__main__':
    print("=== EFEK TEROBOSAN ===")
    V0, a = tanya("Tinggi penghalang (eV)", 5.0), tanya("Lebar penghalang (nm)", 0.5)
    for E in (0.2 * V0, 0.5 * V0, 0.9 * V0, 1.5 * V0):
        print(f"  E = {E:.2f} eV: T rumus = {transmisi_persegi(E, V0, a):.6e}, "
              f"matriks transfer = {transmisi_transfer(E, np.full(50, V0), a / 50):.6e}")
    T1, T2 = transmisi_persegi(0.1, 4.5, 0.5), transmisi_persegi(0.1, 4.5, 0.6)
    print(f"Mikroskop STM: menjauh 0,1 nm menurunkan arus {T1 / T2:.1f} kali")
    ganda = np.concatenate([np.full(20, 1.0), np.zeros(60), np.full(20, 1.0)])   # penghalang ganda
    E = np.linspace(0.01, 1.0, 1500)
    T = np.array([transmisi_transfer(e, ganda, 0.05) for e in E])
    i = np.argmax(T[E < 0.5])
    print(f"Penghalang ganda: resonansi pertama di E = {E[i]:.3f} eV dengan T = {T[i]:.3f}")
    fig, ax = plt.subplots(1, 2, figsize=(10, 4))
    e = np.linspace(0.02, 3, 500) * V0
    ax[0].plot(e, [transmisi_persegi(s, V0, a) for s in e])
    ax[0].axvline(V0, ls=":", color="gray")
    ax[0].set(xlabel="E (eV)", ylabel="T", title="Penghalang tunggal")
    ax[1].semilogy(E, T)
    ax[1].set(xlabel="E (eV)", title="Penghalang ganda (terobosan resonan)")
    plt.show()
