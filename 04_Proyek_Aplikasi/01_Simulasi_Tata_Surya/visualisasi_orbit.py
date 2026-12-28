"""
Proyek: Visualisasi orbit hasil simulasi tata surya.

Membaca hasil/tata_surya.npz (dihitung lebih dulu bila belum ada) lalu menggambar planet
dalam, planet luar, gerak Matahari, dan kekekalan energi. Gambar: hasil/orbit.png.
"""
import numpy as np
import matplotlib.pyplot as plt

from simulasi_tata_surya import HASIL, NAMA, simulasi


def muat_data():
    """Memuat hasil simulasi, atau menjalankannya bila berkas belum ada."""
    try:
        with np.load(HASIL / "tata_surya.npz") as z:
            return {k: z[k] for k in z.files}
    except (FileNotFoundError, EOFError, ValueError):
        return simulasi()


def run_project():
    """Menggambar empat panel dan menyimpannya."""
    d = muat_data()
    relatif = d["r"] - d["r"][:, :1]
    fig, ax = plt.subplots(2, 2, figsize=(10, 9), layout="constrained")
    for a, pilih, batas, judul in ((ax[0, 0], range(1, 5), 1.8, "Planet dalam"), (ax[0, 1], range(5, 9), 32, "Planet luar")):
        for k in pilih:
            garis, = a.plot(relatif[:, k, 0], relatif[:, k, 1], lw=1, label=NAMA[k])
            a.plot(*relatif[-1, k, :2], "o", color=garis.get_color(), ms=6)
        a.plot(0, 0, "o", color="orange", ms=10)
        a.set(xlim=(-batas, batas), ylim=(-batas, batas), aspect="equal", xlabel="x (AU)", ylabel="y (AU)", title=judul)
        a.legend(fontsize=8, loc="upper right")
    ax[1, 0].plot(d["r"][:, 0, 0] * 215.032, d["r"][:, 0, 1] * 215.032)
    ax[1, 0].set(aspect="equal", xlabel="x (jari-jari Matahari)", ylabel="y (jari-jari Matahari)", title="Gerak Matahari terhadap pusat massa")
    ax[1, 1].plot(d["t"], d["E"] / d["E"][0] - 1, lw=0.8)
    ax[1, 1].set(xlabel="t (tahun)", ylabel="Perubahan energi relatif", title="Kekekalan energi")
    HASIL.mkdir(exist_ok=True)
    fig.savefig(HASIL / "orbit.png", dpi=100)
    print("Tersimpan: hasil/orbit.png")


if __name__ == '__main__':
    print("=== PROYEK: VISUALISASI ORBIT ===")
    run_project()
    plt.show()
