# Modul 01.02: Pencarian Akar

Mencari akar berarti mencari $x$ yang memenuhi $f(x) = 0$. Banyak persoalan fisika berujung di sini: tingkat energi sumur potensial berhingga, titik setimbang gaya, persamaan Kepler $M = E - e\sin E$, atau suhu saat dua laju reaksi sama. Sebagian besar persamaan ini tidak memiliki rumus akar, sehingga dibutuhkan iterasi.

## Teori

**Metode pengapit** (bagi dua, regula falsi) dimulai dari selang $[a, b]$ dengan $f(a)f(b) < 0$. Menurut teorema nilai antara, fungsi kontinu pasti memiliki akar di dalamnya. Bagi dua memotong selang menjadi separuh setiap langkah, jadi jumlah langkah untuk ketelitian $\varepsilon$ sudah diketahui sejak awal:

$$n \ge \log_2\frac{b-a}{\varepsilon}$$

**Metode terbuka** (Newton-Raphson, sekan, titik tetap) hanya memerlukan tebakan awal. Newton-Raphson memakai garis singgung:

$$x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}$$

Bila galat ditulis $e_n = x_n - x^{\ast}$, orde konvergensi $p$ didefinisikan oleh $|e_{n+1}| \approx C|e_n|^p$. Semakin besar $p$, semakin cepat angka yang benar bertambah.

| Metode | Orde $p$ | Perlu turunan | Pasti konvergen |
| :--- | :---: | :---: | :--- |
| Bagi dua | 1 | tidak | ya, bila akar terapit |
| Regula falsi | 1 | tidak | ya, tetapi bisa lambat |
| Newton-Raphson | 2 | ya | hanya bila tebakan cukup dekat |
| Sekan | 1,618 | tidak | hanya bila tebakan cukup dekat |
| Titik tetap $x = g(x)$ | 1 | tidak | bila $\lvert g'(x^{\ast})\rvert < 1$ |
| Durand-Kerner (polinomial) | 2 | tidak | hampir selalu; mencari semua akar sekaligus |

## Kapan memakai yang mana

* Mulailah dengan bagi dua bila selang pengapit mudah ditemukan, lalu percepat dengan Newton-Raphson.
* Newton-Raphson gagal bila $f'(x_n)$ mendekati nol, dan melambat menjadi orde satu pada akar ganda.
* Untuk polinomial, metode Durand-Kerner memberi semua akar sekaligus, termasuk akar kompleks.

## Isi modul

| Berkas | Jenis | Isi |
| :--- | :--- | :--- |
| [`01_metode_bisection.py`](Python/01_metode_bisection.py) | Python | Metode Bisection (Bagi Dua) untuk mencari akar f(x) = 0 |
| [`02_metode_regula_falsi.py`](Python/02_metode_regula_falsi.py) | Python | Metode Regula Falsi (Posisi Palsu) untuk mencari akar f(x) = 0 |
| [`03_metode_newton_raphson.py`](Python/03_metode_newton_raphson.py) | Python | Metode Newton-Raphson untuk mencari akar f(x) = 0 |
| [`04_metode_secant.py`](Python/04_metode_secant.py) | Python | Metode Secant (Tali Busur) untuk mencari akar f(x) = 0 |
| [`05_iterasi_titik_tetap.py`](Python/05_iterasi_titik_tetap.py) | Python | Iterasi Titik Tetap: menyelesaikan x = g(x) dengan x_(n+1) = g(x_n) |
| [`06_akar_polinomial.py`](Python/06_akar_polinomial.py) | Python | Mencari SEMUA akar polinomial (real maupun kompleks) dengan metode Durand-Kerner |
| [`01_metode_bisection.m`](MATLAB/01_metode_bisection.m) | MATLAB/Octave | Mencari akar f pada [a, b] dengan membagi dua interval |
| [`03_metode_newton_raphson.m`](MATLAB/03_metode_newton_raphson.m) | MATLAB/Octave | Mencari akar f dengan x_baru = x - f(x)/f'(x) |
| [`01_metode_bisection.xlsx`](Excel/01_metode_bisection.xlsx) | Excel | Lembar kerja dengan rumus hidup |
| [`03_metode_newton_raphson.xlsx`](Excel/03_metode_newton_raphson.xlsx) | Excel | Lembar kerja dengan rumus hidup |

## Menjalankan

```bash
cd "01_Metode_Numerik/02_Pencarian_Akar"
python "Python/01_metode_bisection.py"
```

Beberapa skrip menanyakan nilai masukan. Tekan Enter untuk memakai nilai bawaan yang tertulis di dalam kurung siku.

Cara menjalankan berkas MATLAB/Octave dijelaskan di [panduan instalasi](../../00_Pendahuluan/02_instalasi_matlab_octave.md#5-menjalankan-berkas-m-di-repositori-ini).

## Latihan

1. Cari akar $\cos x = x$ dengan semua metode dan bandingkan jumlah iterasinya.
2. Coba Newton-Raphson untuk $f(x) = x^{1/3}$ dari $x_0 = 1$. Mengapa hasilnya menjauh?
