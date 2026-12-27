# Modul 05.06: FDTD Elektromagnetik

FDTD (*Finite-Difference Time-Domain*) menyelesaikan persamaan Maxwell langsung terhadap waktu. Metode ini dipakai untuk merancang antena, serat optik, dan lapisan antipantul.

## Teori

$$\frac{\partial\mathbf H}{\partial t} = -\frac1\mu\nabla\times\mathbf E,\qquad \frac{\partial\mathbf E}{\partial t} = \frac1\varepsilon\nabla\times\mathbf H$$

**Algoritma Yee** menaruh $\mathbf E$ dan $\mathbf H$ berselang setengah sel dan setengah langkah waktu. Semua turunannya menjadi beda pusat, sehingga ketelitiannya orde dua.

**Syarat Courant:** $c\Delta t \le \Delta x/\sqrt d$ dengan $d$ jumlah dimensi.

**Batas serap.** Tanpa perlakuan khusus, gelombang memantul di tepi kisi. **PML** adalah lapisan bahan buatan yang meredam gelombang tanpa memantulkannya. Konduktivitasnya dinaikkan perlahan ke arah tepi.

**Pantulan pada permukaan bahan** dengan indeks bias $n_1$ dan $n_2$:

$$r = \frac{n_1-n_2}{n_1+n_2},\qquad R = r^2$$

Lapisan setebal $\lambda/4$ dengan $n = \sqrt{n_1n_2}$ menghilangkan pantulan pada satu panjang gelombang. Prinsip ini dipakai pada lensa kacamata.

## Hal yang perlu diperhatikan

* Gunakan minimal 10 sampai 20 sel per panjang gelombang di dalam bahan, bukan di vakum.
* Fokus lensa berukuran beberapa panjang gelombang lebih dekat daripada ramalan optika geometri, karena difraksi.

## Isi modul

| Berkas | Jenis | Isi |
| :--- | :--- | :--- |
| [`fdtd_1d.py`](Python/fdtd_1d.py) | Python | FDTD 1D: perambatan pulsa elektromagnetik (algoritma Yee) |
| [`fdtd_2d.py`](Python/fdtd_2d.py) | Python | FDTD 2D ragam TMz (Ez, Hx, Hy) dengan lapisan serap PML |

## Menjalankan

```bash
cd "05_Topik_Advanced/06_FDTD_Elektromagnetik"
python "Python/fdtd_1d.py"
```

## Latihan

1. Ubah tebal lapisan antipantul menjadi $\lambda/2$. Apa yang terjadi?
2. Ganti lensa dengan pandu gelombang dan amati cahaya yang terperangkap.
