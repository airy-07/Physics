# Modul 03.01: Visualisasi Data

Grafik yang baik membuat pola terlihat dalam beberapa detik. Modul ini membahas plot dasar sampai animasi dengan Matplotlib.

## Memilih jenis grafik

| Tujuan | Jenis |
| :--- | :--- |
| Perubahan terhadap waktu atau posisi | garis |
| Hasil pengukuran | titik dengan batang galat |
| Sebaran nilai | histogram |
| Hukum pangkat $y = Ax^m$ | log-log, kemiringannya $m$ |
| Peluruhan $y = Ae^{-kx}$ | semilog, kemiringannya $-k$ |
| Medan 2D | peta warna atau kontur |
| Medan vektor | garis arus atau panah |
| Gerak | animasi |

## Aturan praktis

1. Tulis nama besaran dan satuannya pada setiap sumbu.
2. Tampilkan data sebagai titik dan model sebagai garis.
3. Pakai peta warna berurutan (viridis, inferno) untuk besaran biasa, dan peta divergen (RdBu) yang berpusat di nol untuk besaran bertanda. Hindari *jet*.
4. Jangan bedakan data hanya dengan warna merah dan hijau, karena sebagian orang sulit membedakannya.
5. Simpan dengan `fig.savefig("nama.png", dpi=300)`, atau format PDF untuk laporan.

Untuk menyimpan animasi, ubah `SIMPAN = False` menjadi `SIMPAN = True` di awal skrip. Hasilnya berupa berkas GIF.

## Isi modul

| Berkas | Jenis | Isi |
| :--- | :--- | :--- |
| [`01_plot_dasar.py`](Python/01_plot_dasar.py) | Python | Plot Dasar dengan Matplotlib |
| [`02_subplot.py`](Python/02_subplot.py) | Python | Menyusun Banyak Plot: subplots, sumbu bersama, GridSpec, dan sumbu kembar |
| [`03_plot_3d.py`](Python/03_plot_3d.py) | Python | Plot 3D: permukaan, kontur, dan lintasan |
| [`04_heatmap_2d.py`](Python/04_heatmap_2d.py) | Python | Peta Warna (Heatmap) 2D |
| [`05_contour_plot.py`](Python/05_contour_plot.py) | Python | Plot Kontur, garis medan, dan medan vektor |
| [`06_animasi_pendulum.py`](Python/06_animasi_pendulum.py) | Python | Animasi Pendulum Sederhana dengan FuncAnimation |
| [`07_animasi_orbit.py`](Python/07_animasi_orbit.py) | Python | Animasi Orbit Planet bagian dalam tata surya |
| [`08_animasi_gelombang.py`](Python/08_animasi_gelombang.py) | Python | Animasi Gelombang: gelombang berjalan, gelombang berdiri, dan layangan |
| [`01_plot_dasar.m`](MATLAB/01_plot_dasar.m) | MATLAB/Octave | Plot garis, galat, histogram, dan skala log dalam satu gambar |
| [`03_plot_3d.m`](MATLAB/03_plot_3d.m) | MATLAB/Octave | Permukaan, kontur, dan lintasan tiga dimensi |

## Menjalankan

```bash
cd "03_Scientific_Computing/01_Visualisasi_Data"
python "Python/01_plot_dasar.py"
```

Cara menjalankan berkas MATLAB/Octave dijelaskan di [panduan instalasi](../../00_Pendahuluan/02_instalasi_matlab_octave.md#5-menjalankan-berkas-m-di-repositori-ini).

## Latihan

1. Gambar periode planet terhadap jaraknya pada skala log-log dan tentukan kemiringannya.
2. Buat animasi dua gelombang berlawanan arah yang membentuk gelombang berdiri.
