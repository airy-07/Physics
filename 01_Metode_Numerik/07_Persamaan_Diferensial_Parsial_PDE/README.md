# Modul 01.07: Persamaan Diferensial Parsial (PDE)

PDE menggambarkan besaran yang berubah terhadap ruang dan waktu: suhu, gelombang, potensial listrik, dan aliran.

## Tiga jenis PDE

| Jenis | Contoh | Sifat | Yang dibutuhkan |
| :--- | :--- | :--- | :--- |
| Parabolik | panas: $u_t = \alpha u_{xx}$ | menghaluskan | syarat awal dan syarat batas |
| Hiperbolik | gelombang: $u_{tt} = c^2u_{xx}$ | merambat | dua syarat awal dan syarat batas |
| Eliptik | Laplace, Poisson: $\nabla^2u = f$ | setimbang | syarat batas saja |

## Skema numerik

**Panas, FTCS (eksplisit):**

$$u_i^{n+1} = u_i^n + r(u_{i+1}^n - 2u_i^n + u_{i-1}^n),\qquad r = \frac{\alpha\Delta t}{\Delta x^2} \le \frac12$$

Skema BTCS dan Crank-Nicolson bersifat implisit, stabil untuk semua $r$, dan memerlukan penyelesaian SPL tridiagonal tiap langkah. Crank-Nicolson berorde dua terhadap waktu.

**Gelombang, leapfrog:**

$$u_i^{n+1} = 2u_i^n - u_i^{n-1} + S^2(u_{i+1}^n - 2u_i^n + u_{i-1}^n),\qquad S = \frac{c\Delta t}{\Delta x}\le 1$$

Syarat terakhir adalah **syarat CFL**: gelombang tidak boleh menempuh lebih dari satu sel dalam satu langkah.

**Laplace:** nilai setiap titik adalah rata-rata empat tetangganya. Persamaan ini diselesaikan dengan iterasi, dan SOR mempercepatnya dari $O(N^2)$ menjadi $O(N)$ iterasi.

**Adveksi-difusi:** $u_t + a u_x = D u_{xx}$. Beda pusat berosilasi bila bilangan Peclet sel $|a|\Delta x/D > 2$; skema upwind mencegahnya tetapi menambah difusi semu.

**Syarat batas.** Dirichlet menetapkan nilainya, misalnya suhu di tepi. Neumann menetapkan turunannya: dinding kedap zat memiliki $c_x = 0$, sehingga jumlah zat tetap. Batas periodik menyambungkan ujung kanan dengan ujung kiri.

Analisis kestabilan dan pembatas fluks dibahas lebih dalam di [Modul 05.01](../../05_Topik_Advanced/01_Finite_Difference_Method/README.md) dan [Modul 05.03](../../05_Topik_Advanced/03_Finite_Volume_Method/README.md).

## Isi modul

| Berkas | Jenis | Isi |
| :--- | :--- | :--- |
| [`01_persamaan_panas_1d.py`](Python/01_persamaan_panas_1d.py) | Python | Persamaan Panas 1D: u_t = alpha u_xx |
| [`02_persamaan_panas_2d.py`](Python/02_persamaan_panas_2d.py) | Python | Persamaan Panas 2D: u_t = alpha (u_xx + u_yy) |
| [`03_persamaan_gelombang_1d.py`](Python/03_persamaan_gelombang_1d.py) | Python | Persamaan Gelombang 1D: u_tt = c^2 u_xx |
| [`04_persamaan_gelombang_2d.py`](Python/04_persamaan_gelombang_2d.py) | Python | Persamaan Gelombang 2D: u_tt = c^2 (u_xx + u_yy) pada membran dengan tepi terikat |
| [`05_persamaan_laplace.py`](Python/05_persamaan_laplace.py) | Python | Persamaan Laplace 2D: u_xx + u_yy = 0 (keadaan tunak panas, potensial listrik) |
| [`06_persamaan_poisson.py`](Python/06_persamaan_poisson.py) | Python | Persamaan Poisson 2D: u_xx + u_yy = f(x, y) dengan u = 0 di tepi |
| [`07_diffusion_equation.py`](Python/07_diffusion_equation.py) | Python | Persamaan Difusi dengan Syarat Batas Neumann: c_t = D c_xx, c_x = 0 di dinding |
| [`08_advection_diffusion.py`](Python/08_advection_diffusion.py) | Python | Persamaan Adveksi-Difusi 1D: c_t + v c_x = D c_xx dengan batas periodik |
| [`01_persamaan_panas_1d.m`](MATLAB/01_persamaan_panas_1d.m) | MATLAB/Octave | u_t = alpha*u_xx dengan suhu ujung tetap |
| [`05_persamaan_laplace.m`](MATLAB/05_persamaan_laplace.m) | MATLAB/Octave | Menyelesaikan u_xx + u_yy = 0 dengan SOR; tepi u = syarat batas |

## Menjalankan

```bash
cd "01_Metode_Numerik/07_Persamaan_Diferensial_Parsial_PDE"
python "Python/01_persamaan_panas_1d.py"
```

Beberapa skrip menanyakan nilai masukan. Tekan Enter untuk memakai nilai bawaan yang tertulis di dalam kurung siku.

Cara menjalankan berkas MATLAB/Octave dijelaskan di [panduan instalasi](../../00_Pendahuluan/02_instalasi_matlab_octave.md#5-menjalankan-berkas-m-di-repositori-ini).

## Latihan

1. Jalankan FTCS dengan $r = 0{,}49$ dan $r = 0{,}51$. Apa yang terjadi?
2. Bandingkan jumlah iterasi Jacobi, Gauss-Seidel, dan SOR untuk persamaan Laplace.
