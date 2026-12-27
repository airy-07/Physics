"""
Proyek: Simulasi Tata Surya (Matahari dan 8 planet, gravitasi timbal balik).

    a_i = sum_{j != i} G m_j (r_j - r_i)/|r_j - r_i|^3
Keadaan awal dihitung dari elemen orbit rata-rata J2000, lalu semua benda dimajukan
dengan velocity Verlet (simplektik). Satuan: AU, tahun, massa Matahari, G = 4 pi^2.
Hasil disimpan ke hasil/tata_surya.npz.
"""
from pathlib import Path

import numpy as np

G = 4 * np.pi**2
HASIL = Path(__file__).resolve().parent / "hasil"
# massa (Matahari), a (AU), e, inklinasi, bujur simpul naik, bujur perihelion, bujur rata-rata (derajat)
ELEMEN = {
    "Merkurius": (1.6601e-7, 0.38709927, 0.20563593, 7.00497902, 48.33076593, 77.45779628, 252.25032350),
    "Venus": (2.4478e-6, 0.72333566, 0.00677672, 3.39467605, 76.67984255, 131.60246718, 181.97909950),
    "Bumi": (3.0404e-6, 1.00000261, 0.01671123, -0.00001531, 0.0, 102.93768193, 100.46457166),
    "Mars": (3.2272e-7, 1.52371034, 0.09339410, 1.84969142, 49.55953891, -23.94362959, -4.55343205),
    "Jupiter": (9.5479e-4, 5.20288700, 0.04838624, 1.30439695, 100.47390909, 14.72847983, 34.39644051),
    "Saturnus": (2.8589e-4, 9.53667594, 0.05386179, 2.48599187, 113.66242448, 92.59887831, 49.95424423),
    "Uranus": (4.3662e-5, 19.18916464, 0.04725744, 0.77263783, 74.01692503, 170.95427630, 313.23810451),
    "Neptunus": (5.1514e-5, 30.06992276, 0.00859048, 1.77004347, 131.78422574, 44.96476227, -55.12002969),
}
NAMA = ["Matahari", *ELEMEN]


def keadaan_kepler(m, a, e, i, simpul, perihelion, bujur):
    """Posisi (AU) dan kecepatan (AU/tahun) heliosentrik dari elemen orbit."""
    i, O, w, M = np.radians([i, simpul, perihelion - simpul, bujur - perihelion])
    E = M + e * np.sin(M)
    for _ in range(50):
        E -= (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    b, n = np.sqrt(1 - e**2), np.sqrt(G * (1 + m) / a**3)
    r = a * np.array([np.cos(E) - e, b * np.sin(E), 0])
    v = a * n / (1 - e * np.cos(E)) * np.array([-np.sin(E), b * np.cos(E), 0])
    putar = lambda s, u: np.array([[np.cos(s), -np.sin(s), 0], [np.sin(s), np.cos(s), 0], [0, 0, 1]]) @ u
    miring = np.array([[1, 0, 0], [0, np.cos(i), -np.sin(i)], [0, np.sin(i), np.cos(i)]])
    return putar(O, miring @ putar(w, r)), putar(O, miring @ putar(w, v))


def keadaan_awal():
    """Massa, posisi, dan kecepatan semua benda dalam kerangka pusat massa."""
    m = np.array([1.0] + [d[0] for d in ELEMEN.values()])
    r, v = np.zeros((9, 3)), np.zeros((9, 3))
    for k, d in enumerate(ELEMEN.values(), 1):
        r[k], v[k] = keadaan_kepler(*d)
    return m, r - m @ r / m.sum(), v - m @ v / m.sum()


def percepatan(r, m):
    """Percepatan gravitasi semua benda."""
    d = r[None] - r[:, None]
    jarak2 = np.sum(d**2, axis=2)
    np.fill_diagonal(jarak2, 1.0)               # d diagonal = 0, jadi sumbangannya tetap nol
    return G * np.einsum("ijk,ij,j->ik", d, jarak2**-1.5, m)


def energi(r, v, m):
    """Energi mekanik total."""
    i, j = np.triu_indices(len(m), 1)
    return np.sum(m[:, None] * v**2) / 2 - G * np.sum(m[i] * m[j] / np.linalg.norm(r[i] - r[j], axis=1))


def simulasi(tahun=12.0, dt=0.0005, simpan_tiap=20):
    """
    Menjalankan simulasi.

    Parameter:
        tahun (float) : lama simulasi.  dt (float): langkah waktu (tahun).
    Kembalian:
        dict: t, r (N, 9, 3), E (N), massa.
    """
    m, r, v = keadaan_awal()
    a, langkah = percepatan(r, m), int(round(tahun / dt))
    t, R, E = [], [], []
    for k in range(langkah + 1):
        if k % simpan_tiap == 0:
            t.append(k * dt)
            R.append(r.copy())
            E.append(energi(r, v, m))
        v += a * dt / 2
        r += v * dt
        a = percepatan(r, m)
        v += a * dt / 2
    return {"t": np.array(t), "r": np.array(R), "E": np.array(E), "massa": m}


def periode(t, r):
    """Periode orbit (tahun) dari laju rata-rata sudut heliosentrik di bidang ekliptika."""
    sudut = np.unwrap(np.arctan2(r[:, 1], r[:, 0]))
    putaran = (sudut[-1] - sudut[0]) / (2 * np.pi)
    if putaran < 1:
        return np.nan
    n = int(putaran)
    return np.interp(sudut[0] + 2 * np.pi * n, sudut, t) / n


def run_project():
    """Menjalankan proyek dan menyimpan hasilnya."""
    data = simulasi()
    HASIL.mkdir(exist_ok=True)
    np.savez_compressed(HASIL / "tata_surya.npz", **data)
    print(f"Simulasi {data['t'][-1]:.0f} tahun, perubahan energi relatif maks = {np.max(np.abs(data['E'] / data['E'][0] - 1)):.1e}")
    print("  Planet      T simulasi   T = a^1.5   (tahun)")
    for k, (nama, d) in enumerate(ELEMEN.items(), 1):
        T = periode(data["t"], data["r"][:, k] - data["r"][:, 0])
        print(f"  {nama:10s}  {'belum 1 putaran' if np.isnan(T) else f'{T:.4f}':>10s}   {d[1]**1.5:.4f}")
    goyang = np.linalg.norm(data["r"][:, 0], axis=1).max() * 149_597_870.7
    print(f"Matahari bergeser sampai {goyang:,.0f} km dari pusat massa (jari-jari Matahari 695.700 km)")
    print("Tersimpan: hasil/tata_surya.npz")
    return data


if __name__ == '__main__':
    print("=== PROYEK: SIMULASI TATA SURYA ===")
    run_project()
