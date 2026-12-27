"""
FVM: difusi 1D dengan bahan berlapis.

    -(k u')' = f
Neraca fluks tiap sel: F_{i+1/2} - F_{i-1/2} = f_i h, dengan F = -k u'. Di antara dua sel
berbeda bahan dipakai rata-rata harmonik k = 2 k1 k2/(k1 + k2), seperti hambatan panas
seri. Rata-rata aritmetik memberi fluks yang salah.
"""
import numpy as np
import matplotlib.pyplot as plt


def difusi_tunak(k, f, h, u_kiri, u_kanan, rata="harmonik"):
    """
    Menyelesaikan difusi tunak; k dan f diberikan per sel.

    Kembalian:
        tuple (u di pusat sel, fluks di muka sel sebanyak N + 1).
    """
    k, f = np.asarray(k, dtype=float), np.asarray(f, dtype=float)
    N = len(k)
    dalam = 2 * k[1:] * k[:-1] / (k[1:] + k[:-1]) if rata == "harmonik" else (k[1:] + k[:-1]) / 2
    g = np.concatenate([[2 * k[0]], dalam, [2 * k[-1]]]) / h        # daya hantar muka; tepi berjarak h/2
    A = np.diag(g[:-1] + g[1:]) - np.diag(g[1:-1], 1) - np.diag(g[1:-1], -1)
    b = f * h
    b[0] += g[0] * u_kiri
    b[-1] += g[-1] * u_kanan
    u = np.linalg.solve(A, b)
    tepi = np.concatenate([[u_kiri], u, [u_kanan]])
    return u, -g * np.diff(tepi)


if __name__ == '__main__':
    print("=== FVM: DIFUSI PADA DINDING BERLAPIS ===")
    # Dinding: plester 2 cm (k = 0,8), isolasi 8 cm (0,04), bata 10 cm (0,7); 30 C di luar, 20 C di dalam
    tebal, hantar = [0.02, 0.08, 0.10], [0.8, 0.04, 0.7]
    N, L = 50, 0.2
    h = L / N
    x = (np.arange(N) + 0.5) * h
    k = np.select([x < 0.02, x < 0.10], hantar[:2], hantar[2])
    eksak = 10 / sum(t / c for t, c in zip(tebal, hantar))
    for rata in ("harmonik", "aritmetik"):
        u, F = difusi_tunak(k, np.zeros(N), h, 30.0, 20.0, rata)
        print(f"  Rata-rata {rata:9s}: fluks = {F.mean():.5f} W/m^2 (eksak {eksak:.5f}), variasi antar-muka = {np.ptp(F):.1e}")
        plt.plot(x * 100, u, ".-", label=rata)
    g = []
    for n in (20, 40, 80):
        s = (np.arange(n) + 0.5) / n
        u, F = difusi_tunak(np.ones(n), np.pi**2 * np.sin(np.pi * s), 1 / n, 0, 0)
        g.append(np.max(np.abs(u - np.sin(np.pi * s))))
    print(f"  Dengan sumber sinus: galat {g[0]:.1e}, {g[1]:.1e}, {g[2]:.1e}, orde = {np.log2(g[1] / g[2]):.2f}")
    print(f"  Neraca: fluks keluar = {F[-1] - F[0]:.6f}, sumber total = {np.sum(np.pi**2 * np.sin(np.pi * s)) / n:.6f}")
    for b in (2, 10):
        plt.axvline(b, color="gray", ls=":")
    plt.xlabel("x (cm)")
    plt.ylabel("Suhu (°C)")
    plt.legend()
    plt.show()
