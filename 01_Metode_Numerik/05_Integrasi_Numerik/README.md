# Modul 01.05: Integrasi Numerik

Integral muncul sebagai usaha, fluks, muatan total, dan peluang. Banyak integral tidak memiliki bentuk tertutup, misalnya $\int e^{-x^2}dx$ atau periode bandul bersimpangan besar.

## Teori

Semua metode kuadratur berbentuk $\int_a^b f(x)\thinspace dx \approx \sum_i w_i f(x_i)$. Perbedaannya hanya pada letak titik $x_i$ dan bobot $w_i$.

$$\text{Trapesium:}\quad \frac{h}{2}\left[f_0 + 2f_1 + \dots + 2f_{n-1} + f_n\right],\qquad \text{galat } O(h^2)$$

$$\text{Simpson 1/3:}\quad \frac{h}{3}\left[f_0 + 4f_1 + 2f_2 + \dots + 4f_{n-1} + f_n\right],\qquad \text{galat } O(h^4)$$

$$\text{Simpson 3/8:}\quad \frac{3h}{8}\left[f_0 + 3f_1 + 3f_2 + 2f_3 + \dots + f_n\right],\qquad \text{galat } O(h^4)$$

$$\text{Boole:}\quad \frac{2h}{45}\left[7f_0 + 32f_1 + 12f_2 + 32f_3 + 7f_4\right]\ \text{tiap 4 selang},\qquad \text{galat } O(h^6)$$

**Simpson adaptif** membagi dua selang hanya di bagian yang galatnya masih besar, sehingga titiknya terkumpul di tempat fungsi berubah cepat.

**Romberg** menerapkan ekstrapolasi Richardson berulang kali pada aturan trapesium:

$$R_{k,j} = \frac{4^j R_{k,j-1} - R_{k-1,j-1}}{4^j - 1}$$

**Kuadratur Gauss-Legendre** memilih titik sekaligus bobotnya. Dengan $n$ titik, hasilnya tepat untuk semua polinomial sampai derajat $2n-1$. Variasinya menangani selang tak hingga: **Gauss-Laguerre** untuk $\int_0^\infty e^{-x}f(x)\thinspace dx$ dan **Gauss-Hermite** untuk $\int_{-\infty}^{\infty}e^{-x^2}f(x)\thinspace dx$.

**Monte Carlo** memakai rata-rata nilai fungsi di titik acak, $I \approx V\langle f\rangle$, dengan galat $V\sigma/\sqrt{N}$. Galat ini tidak bergantung pada dimensi, sehingga metode ini unggul untuk integral berdimensi tinggi.

## Kapan memakai yang mana

| Keadaan | Pilihan |
| :--- | :--- |
| Data tabel berjarak sama | Simpson, atau trapesium bila jumlah selang ganjil |
| Data tabel berjarak tidak sama | Trapesium |
| Fungsi mulus, titik bebas dipilih | Gauss-Legendre atau Romberg |
| Fungsi periodik, satu periode penuh | Trapesium (konvergen sangat cepat) |
| Dimensi 4 atau lebih | Monte Carlo |

## Isi modul

| Berkas | Jenis | Isi |
| :--- | :--- | :--- |
| [`01_aturan_trapesium.py`](Python/01_aturan_trapesium.py) | Python | Aturan Trapesium Komposit |
| [`02_aturan_simpson_1_3.py`](Python/02_aturan_simpson_1_3.py) | Python | Aturan Simpson 1/3 Komposit |
| [`03_aturan_simpson_3_8.py`](Python/03_aturan_simpson_3_8.py) | Python | Aturan Simpson 3/8 Komposit |
| [`04_aturan_boole.py`](Python/04_aturan_boole.py) | Python | Aturan Boole Komposit |
| [`05_integrasi_romberg.py`](Python/05_integrasi_romberg.py) | Python | Integrasi Romberg: aturan trapesium + ekstrapolasi Richardson |
| [`06_kuadratur_gauss_legendre.py`](Python/06_kuadratur_gauss_legendre.py) | Python | Kuadratur Gauss-Legendre |
| [`07_integrasi_monte_carlo.py`](Python/07_integrasi_monte_carlo.py) | Python | Integrasi Monte Carlo |
| [`08_adaptive_simpson.py`](Python/08_adaptive_simpson.py) | Python | Simpson Adaptif |
| [`09_gauss_laguerre.py`](Python/09_gauss_laguerre.py) | Python | Kuadratur Gauss-Laguerre untuk integral setengah tak hingga |
| [`10_gauss_hermite.py`](Python/10_gauss_hermite.py) | Python | Kuadratur Gauss-Hermite untuk integral dengan bobot Gauss |
| [`01_aturan_trapesium.m`](MATLAB/01_aturan_trapesium.m) | MATLAB/Octave | Integral f dari a ke b dengan n trapesium, galat O(h^2) |
| [`02_aturan_simpson_1_3.m`](MATLAB/02_aturan_simpson_1_3.m) | MATLAB/Octave | Integral f dari a ke b dengan Simpson 1/3, galat O(h^4) |
| [`01_aturan_trapesium.xlsx`](Excel/01_aturan_trapesium.xlsx) | Excel | Lembar kerja dengan rumus hidup |
| [`02_aturan_simpson_1_3.xlsx`](Excel/02_aturan_simpson_1_3.xlsx) | Excel | Lembar kerja dengan rumus hidup |

## Menjalankan

```bash
cd "01_Metode_Numerik/05_Integrasi_Numerik"
python "Python/01_aturan_trapesium.py"
```

Beberapa skrip menanyakan nilai masukan. Tekan Enter untuk memakai nilai bawaan yang tertulis di dalam kurung siku.

Cara menjalankan berkas MATLAB/Octave dijelaskan di [panduan instalasi](../../00_Pendahuluan/02_instalasi_matlab_octave.md#5-menjalankan-berkas-m-di-repositori-ini).

## Latihan

1. Bandingkan jumlah titik yang dibutuhkan setiap metode untuk $\int_0^\pi \sin x\thinspace dx$ dengan galat $10^{-8}$.
2. Mengapa orde Simpson turun untuk $\int_0^1\sqrt{x}\thinspace dx$?
