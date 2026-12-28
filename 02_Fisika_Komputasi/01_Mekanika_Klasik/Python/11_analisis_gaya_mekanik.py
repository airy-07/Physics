"""
Analisis Gaya: bidang miring dan rangka batang (truss).

1. Bidang miring dengan gesekan:
       benda diam bila tan(a) <= mu_s ; bila bergerak a = g (sin a - mu_k cos a)
2. Rangka batang statis tertentu: di setiap titik sambung jumlah gaya x dan y nol.
   Dengan b batang, r reaksi, dan j titik sambung (b + r = 2j), semua gaya batang
   dan reaksi diperoleh dari satu SPL.
"""
import numpy as np


def tanya(teks, bawaan):
    """Meminta masukan pengguna; tekan Enter untuk memakai nilai bawaan."""
    try:
        jawaban = input(f"{teks} [{bawaan}]: ").strip()
    except EOFError:
        print()
        jawaban = ""
    return type(bawaan)(jawaban) if jawaban else bawaan

GRAVITASI_G = 9.80665


def bidang_miring(m, sudut, mu_s, mu_k):
    """
    Gaya pada balok di bidang miring.

    Parameter:
        m (kg), sudut (derajat), mu_s dan mu_k koefisien gesek statis dan kinetis.
    Kembalian:
        dict berisi gaya normal, gesek (N), dan percepatan (m/s^2) menuruni bidang.
    """
    s = np.radians(sudut)
    N, dorong = m * GRAVITASI_G * np.cos(s), m * GRAVITASI_G * np.sin(s)
    if dorong <= mu_s * N:
        return {"normal": N, "gesek": dorong, "percepatan": 0.0}
    return {"normal": N, "gesek": mu_k * N, "percepatan": (dorong - mu_k * N) / m}


def rangka_batang(titik, batang, tumpuan, beban):
    """
    Gaya aksial rangka batang 2D statis tertentu.

    Parameter:
        titik (list)   : koordinat (x, y) tiap titik sambung.
        batang (list)  : pasangan indeks titik (i, j).
        tumpuan (list) : pasangan (indeks titik, arah) dengan arah 0 = x, 1 = y.
        beban (dict)   : {indeks titik: (Fx, Fy)} dalam newton.
    Kembalian:
        tuple (gaya batang, reaksi); gaya batang positif = tarik, negatif = tekan.
    """
    P = np.asarray(titik, dtype=float)
    n = 2 * len(P)
    if len(batang) + len(tumpuan) != n:
        raise ValueError("Rangka tidak statis tertentu: b + r harus sama dengan 2j.")
    A, F = np.zeros((n, n)), np.zeros(n)
    for k, (i, j) in enumerate(batang):
        arah = (P[j] - P[i]) / np.linalg.norm(P[j] - P[i])
        A[2 * i:2 * i + 2, k] = arah             # batang tarik menarik titik i ke arah j
        A[2 * j:2 * j + 2, k] = -arah
    for k, (i, sumbu) in enumerate(tumpuan):
        A[2 * i + sumbu, len(batang) + k] = 1.0
    for i, (fx, fy) in beban.items():
        F[2 * i:2 * i + 2] = -fx, -fy
    x = np.linalg.solve(A, F)
    return x[:len(batang)], x[len(batang):]


if __name__ == '__main__':
    print("=== ANALISIS GAYA MEKANIK ===")
    m = tanya("Massa balok (kg)", 10.0)
    for sudut in (15, 30, 45):
        h = bidang_miring(m, sudut, 0.4, 0.3)
        print(f"Sudut {sudut} derajat: N = {h['normal']:.2f} N, gesek = {h['gesek']:.2f} N, a = {h['percepatan']:.3f} m/s^2")
    titik = [(0, 0), (4, 0), (2, 2)]
    batang = [(0, 1), (0, 2), (1, 2)]
    gaya, reaksi = rangka_batang(titik, batang, [(0, 0), (0, 1), (1, 1)], {2: (0, -1000)})
    print("\nRangka segitiga, beban 1000 N di puncak:")
    for (i, j), g in zip(batang, gaya):
        print(f"  Batang {i}-{j}: {abs(g):8.2f} N ({'tarik' if g > 0 else 'tekan'})")
    print("  Reaksi tumpuan (N):", np.round(reaksi, 2) + 0.0)
