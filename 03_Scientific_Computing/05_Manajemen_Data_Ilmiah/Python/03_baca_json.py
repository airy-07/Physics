"""
Membaca dan Menulis JSON.

JSON cocok untuk parameter simulasi dan metadata karena mudah dibaca manusia dan mendukung
struktur bertingkat. Untuk array besar gunakan .npz. JSON tidak mengenal tipe NumPy,
bilangan kompleks, maupun tanggal, sehingga perlu diubah lebih dulu.
"""
import json
import tempfile
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt


class PenyandiNumpy(json.JSONEncoder):
    """Mengubah tipe NumPy dan bilangan kompleks menjadi tipe JSON biasa."""

    def default(self, o):
        if isinstance(o, np.ndarray):
            return o.tolist()
        if isinstance(o, np.generic):
            return o.item()
        if isinstance(o, complex):
            return {"re": o.real, "im": o.imag}
        return super().default(o)


def simpan_json(berkas, data):
    """Menyimpan data ke JSON (UTF-8, rapi)."""
    Path(berkas).write_text(json.dumps(data, cls=PenyandiNumpy, indent=2, ensure_ascii=False), encoding="utf-8")


def baca_konfigurasi(berkas, wajib):
    """Membaca JSON dan memastikan semua kunci wajib ada."""
    data = json.loads(Path(berkas).read_text(encoding="utf-8"))
    kurang = [k for k in wajib if k not in data]
    if kurang:
        raise KeyError(f"Kunci tidak ditemukan: {kurang}")
    return data


if __name__ == '__main__':
    print("=== MEMBACA JSON ===")
    konfigurasi = {"nama": "Osilator teredam", "massa_kg": np.float64(1.0), "pegas_N_per_m": 4.0,
                   "redaman": 0.3, "syarat_awal": {"x": 1.0, "v": 0.0}, "waktu": np.linspace(0, 20, 5)}
    with tempfile.TemporaryDirectory() as folder:
        berkas = Path(folder) / "konfigurasi.json"
        simpan_json(berkas, konfigurasi)
        print(berkas.read_text(encoding="utf-8"))
        k = baca_konfigurasi(berkas, ["massa_kg", "pegas_N_per_m", "redaman", "syarat_awal"])
        try:
            baca_konfigurasi(berkas, ["suhu"])
        except KeyError as e:
            print("Pemeriksaan kunci:", e.args[0])
    g = k["redaman"] / (2 * k["massa_kg"])
    w = np.sqrt(k["pegas_N_per_m"] / k["massa_kg"] - g**2)
    t = np.linspace(k["waktu"][0], k["waktu"][-1], 500)
    x0, v0 = k["syarat_awal"]["x"], k["syarat_awal"]["v"]
    print(f"Dari konfigurasi: frekuensi sudut = {w:.4f} rad/s")
    plt.plot(t, np.exp(-g * t) * (x0 * np.cos(w * t) + (v0 + g * x0) / w * np.sin(w * t)))
    plt.title(k["nama"])
    plt.xlabel("t (s)")
    plt.ylabel("x (m)")
    plt.show()
