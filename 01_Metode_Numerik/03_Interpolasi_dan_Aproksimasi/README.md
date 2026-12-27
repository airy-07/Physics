# Modul 01.03: Interpolasi dan Aproksimasi

Data pengukuran hanya tersedia di titik-titik tertentu. **Interpolasi** membuat kurva yang tepat melewati semua titik, sedangkan **aproksimasi** mencari kurva sederhana yang mendekati data berderau.

## Teori

Untuk $n+1$ titik dengan $x_i$ berbeda, hanya ada satu polinomial berderajat paling tinggi $n$ yang melewati semuanya. Bentuk Lagrange:

$$P(x) = \sum_{i=0}^{n} y_i \prod_{j\ne i}\frac{x - x_j}{x_i - x_j}$$

Bentuk Newton memakai selisih terbagi dan memudahkan penambahan titik baru. Keduanya menghasilkan polinomial yang sama. Galat interpolasi adalah

$$f(x) - P(x) = \frac{f^{(n+1)}(\xi)}{(n+1)!}\prod_{i=0}^{n}(x - x_i)$$

Suku hasil kali membesar di dekat ujung selang bila titiknya berjarak sama. Akibatnya polinomial berderajat tinggi berayun liar di tepi, yang dikenal sebagai **fenomena Runge**. Dua cara mengatasinya:

1. **Spline kubik**: polinomial derajat 3 di tiap selang, dengan $S$, $S'$, dan $S''$ kontinu. Koefisiennya diperoleh dari SPL tridiagonal, dan galatnya $O(h^4)$.
2. **Titik Chebyshev**: titik dirapatkan ke tepi, $x_k = \cos\frac{(2k+1)\pi}{2(n+1)}$.

**Kuadrat terkecil** meminimalkan $S = \sum_i [y_i - f(x_i)]^2$. Untuk model linier terhadap parameter, syarat minimumnya adalah persamaan normal $X^TX\thinspace c = X^Ty$. Untuk model nonlinier dipakai iterasi Levenberg-Marquardt, yang dibahas lebih jauh di [Modul 03.02](../../03_Scientific_Computing/02_Data_Fitting_dan_Regresi/README.md).

## Kapan memakai yang mana

| Keadaan | Pilihan |
| :--- | :--- |
| Data tepat, titik sedikit | Lagrange atau Newton |
| Data tepat, titik banyak | Spline kubik |
| Fungsi dapat dihitung di titik mana pun | Chebyshev |
| Data berderau | Kuadrat terkecil |

## Isi modul

| Berkas | Jenis | Isi |
| :--- | :--- | :--- |
| [`01_interpolasi_linier.py`](Python/01_interpolasi_linier.py) | Python | Interpolasi Linier sepotong-sepotong |
| [`02_interpolasi_polinomial.py`](Python/02_interpolasi_polinomial.py) | Python | Interpolasi Polinomial dengan matriks Vandermonde, dan fenomena Runge |
| [`03_interpolasi_lagrange.py`](Python/03_interpolasi_lagrange.py) | Python | Interpolasi Lagrange |
| [`04_newton_divided_difference.py`](Python/04_newton_divided_difference.py) | Python | Interpolasi Newton dengan Beda Terbagi (Divided Difference) |
| [`05_spline_kubik.py`](Python/05_spline_kubik.py) | Python | Spline Kubik Natural |
| [`06_least_square.py`](Python/06_least_square.py) | Python | Metode Kuadrat Terkecil (Least Squares) linier |
| [`07_curve_fitting.py`](Python/07_curve_fitting.py) | Python | Pencocokan Kurva Nonlinier dengan algoritma Levenberg-Marquardt (LM) |
| [`03_interpolasi_lagrange.m`](MATLAB/03_interpolasi_lagrange.m) | MATLAB/Octave | Nilai polinomial Lagrange melalui (xd, yd) di titik x |
| [`06_least_square.m`](MATLAB/06_least_square.m) | MATLAB/Octave | Kuadrat terkecil polinomial lewat persamaan normal |
| [`06_least_square.xlsx`](Excel/06_least_square.xlsx) | Excel | Lembar kerja dengan rumus hidup |

## Menjalankan

```bash
cd "01_Metode_Numerik/03_Interpolasi_dan_Aproksimasi"
python "Python/01_interpolasi_linier.py"
```

Beberapa skrip menanyakan nilai masukan. Tekan Enter untuk memakai nilai bawaan yang tertulis di dalam kurung siku.

Cara menjalankan berkas MATLAB/Octave dijelaskan di [panduan instalasi](../../00_Pendahuluan/02_instalasi_matlab_octave.md#5-menjalankan-berkas-m-di-repositori-ini).

## Latihan

1. Interpolasi $f(x) = 1/(1+25x^2)$ dengan 11 titik berjarak sama, lalu dengan titik Chebyshev. Bandingkan galatnya.
2. Tambahkan satu titik yang salah pada data. Metode mana yang paling terpengaruh?
