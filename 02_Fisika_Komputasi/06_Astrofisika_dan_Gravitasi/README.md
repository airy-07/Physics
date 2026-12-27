# Modul 02.06: Astrofisika dan Gravitasi

Modul ini mensimulasikan gerak benda langit, dari orbit dua benda sampai rotasi galaksi.

## Teori

$$\mathbf F = -\frac{GMm}{r^2}\hat{\mathbf r},\qquad E = \frac12mv^2 - \frac{GMm}{r} = -\frac{GMm}{2a}$$

**Hukum Kepler:** orbit berbentuk elips dengan pusat massa di salah satu fokus, garis penghubung menyapu luas yang sama dalam waktu yang sama, dan $T^2 = \frac{4\pi^2}{GM}a^3$.

**Persamaan Kepler** $M = E - e\sin E$ menghubungkan waktu dengan posisi dan diselesaikan dengan Newton-Raphson.

**Satuan astronomi** membuat perhitungan rapi: jarak dalam AU, waktu dalam tahun, massa dalam massa Matahari, sehingga $GM_\odot = 4\pi^2$.

**Relativitas umum** menggeser perihelion sebesar $\Delta\varphi = \frac{6\pi GM}{c^2a(1-e^2)}$ setiap orbit. Untuk Merkurius jumlahnya sekitar 43 detik busur per abad.

**Kecepatan lepas** $v = \sqrt{2GM/R}$ adalah $\sqrt2$ kali kecepatan orbit melingkar di permukaan.

**Masalah N-benda** tidak memiliki solusi umum untuk $N \ge 3$. Gayanya dilunakkan, $r^2 \to r^2 + \epsilon^2$, agar simulasi tidak rusak saat dua benda sangat berdekatan. Sistem yang setimbang memenuhi teorema virial $2K + U = 0$.

**Kurva rotasi galaksi:** $v(r) = \sqrt{GM(<r)/r}$. Bintang yang terlihat memberi $v \propto r^{-1/2}$ di tepi, padahal pengamatan menunjukkan kurva hampir datar. Selisih ini adalah salah satu bukti materi gelap.

## Isi modul

| Berkas | Jenis | Isi |
| :--- | :--- | :--- |
| [`01_hukum_kepler.py`](Python/01_hukum_kepler.py) | Python | Hukum Kepler dan Persamaan Kepler |
| [`02_orbit_planet.py`](Python/02_orbit_planet.py) | Python | Orbit Planet dari syarat awal, elemen orbit, dan presesi perihelion Merkurius |
| [`03_orbit_biner.py`](Python/03_orbit_biner.py) | Python | Bintang Biner: dua bintang mengitari pusat massanya |
| [`04_n_body_simulation.py`](Python/04_n_body_simulation.py) | Python | Simulasi N-Benda gravitasi (penjumlahan langsung, integrator leapfrog) |
| [`05_kecepatan_lepas.py`](Python/05_kecepatan_lepas.py) | Python | Kecepatan Lepas (Escape Velocity) |
| [`06_kurva_rotasi_galaksi.py`](Python/06_kurva_rotasi_galaksi.py) | Python | Kurva Rotasi Galaksi dan Materi Gelap |
| [`02_orbit_planet.m`](MATLAB/02_orbit_planet.m) | MATLAB/Octave | Orbit mengelilingi Matahari dengan velocity Verlet (AU, tahun) |

## Menjalankan

```bash
cd "02_Fisika_Komputasi/06_Astrofisika_dan_Gravitasi"
python "Python/01_hukum_kepler.py"
```

Beberapa skrip menanyakan nilai masukan. Tekan Enter untuk memakai nilai bawaan yang tertulis di dalam kurung siku.

Cara menjalankan berkas MATLAB/Octave dijelaskan di [panduan instalasi](../../00_Pendahuluan/02_instalasi_matlab_octave.md#5-menjalankan-berkas-m-di-repositori-ini).

## Latihan

1. Ganti kecepatan awal planet dan cari batas antara orbit terikat dan orbit lepas.
2. Hapus halo dari model galaksi. Berapa kecepatan di jarak 30 kpc?
