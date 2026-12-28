"""
Mencatat Eksperimen dengan modul logging.

Lebih baik daripada print karena tiap catatan punya waktu dan tingkat kepentingan
(DEBUG, INFO, WARNING, ERROR), dan bisa ditulis ke layar serta berkas sekaligus.
Ringkasan tiap percobaan juga ditambahkan ke tabel CSV agar mudah dibandingkan.
"""
import csv
import logging
import tempfile
import time
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt


def buat_logger(berkas, nama="eksperimen"):
    """Logger yang menulis INFO ke layar dan DEBUG ke berkas."""
    log = logging.getLogger(nama)
    log.setLevel(logging.DEBUG)
    for h in log.handlers[:]:                   # cegah catatan ganda bila dipanggil dua kali
        log.removeHandler(h)
        h.close()
    bentuk = logging.Formatter("%(asctime)s %(levelname)-7s %(message)s", "%Y-%m-%d %H:%M:%S")
    for h, tingkat in ((logging.StreamHandler(), logging.INFO), (logging.FileHandler(berkas, encoding="utf-8"), logging.DEBUG)):
        h.setLevel(tingkat)
        h.setFormatter(bentuk)
        log.addHandler(h)
    return log


def catat_ringkasan(berkas, baris):
    """Menambah satu baris (dict) ke tabel CSV; judul kolom ditulis bila berkas baru."""
    baru = not Path(berkas).exists()
    with open(berkas, "a", newline="", encoding="utf-8") as f:
        penulis = csv.DictWriter(f, fieldnames=baris)
        if baru:
            penulis.writeheader()
        penulis.writerow(baris)


def euler_peluruhan(dt, lam=1.0, T=5.0, log=None):
    """Peluruhan dN/dt = -lam N dengan metode Euler; mengembalikan N(T) untuk N(0) = 1."""
    if lam * dt > 2 and log:
        log.warning("dt = %.2f melewati batas stabil 2/lambda; hasil akan meledak", dt)
    N = 1.0
    for i in range(int(round(T / dt))):
        N -= lam * N * dt
        if log:
            log.debug("dt=%.3f langkah=%d N=%.6e", dt, i + 1, N)
    return N


if __name__ == '__main__':
    print("=== LOGGING EKSPERIMEN ===")
    with tempfile.TemporaryDirectory() as folder:       # ganti dengan folder catatanmu
        berkas_log, tabel = Path(folder) / "eksperimen.log", Path(folder) / "ringkasan.csv"
        log = buat_logger(berkas_log)
        dts, galats = (2.5, 0.5, 0.1, 0.02, 0.004), []
        for dt in dts:
            t = time.perf_counter()
            N = euler_peluruhan(dt, log=log)
            galats.append(abs(N - np.exp(-5)))
            log.info("dt = %.3f: N(5) = %.6f, galat = %.2e", dt, N, galats[-1])
            catat_ringkasan(tabel, {"dt": dt, "N_akhir": N, "galat": galats[-1], "durasi_s": time.perf_counter() - t})
        print(f"Berkas log berisi {len(berkas_log.read_text(encoding='utf-8').splitlines())} baris; ringkasan:")
        print(tabel.read_text(encoding="utf-8"))
        for h in log.handlers[:]:
            h.close()
            log.removeHandler(h)
    plt.loglog(dts[1:], galats[1:], "o-")
    plt.xlabel("dt")
    plt.ylabel("Galat")
    plt.grid(alpha=0.3)
    plt.show()
