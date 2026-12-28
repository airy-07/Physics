# Modul 03.02: Data Fitting dan Regresi

Pencocokan kurva mencari parameter model yang paling sesuai dengan data, beserta ketidakpastiannya.

## Teori

Bila setiap data memiliki galat $\sigma_i$, parameter terbaik meminimalkan

$$\chi^2 = \sum_i\left[\frac{y_i - f(x_i;\mathbf p)}{\sigma_i}\right]^2$$

Untuk garis lurus tanpa bobot, $m = S_{xy}/S_{xx}$, $c = \bar y - m\bar x$, dan $s_m = s/\sqrt{S_{xx}}$ dengan $s^2 = \sum r_i^2/(n-2)$.

Untuk model nonlinier, minimumnya dicari dengan iterasi. Algoritma **Levenberg-Marquardt** menyelesaikan

$$(J^TJ + \lambda\,\mathrm{diag}(J^TJ))\,\delta\mathbf p = J^T\mathbf r$$

Nilai $\lambda$ besar membuatnya hati-hati seperti penurunan gradien, sedangkan $\lambda$ kecil membuatnya cepat seperti Gauss-Newton.

## Menilai hasil

* **Plot sisa** harus acak di sekitar nol. Pola melengkung menandakan modelnya salah.
* **$\chi^2$ tereduksi** $\chi^2/(N-p)$ sebaiknya mendekati 1. Jauh di atas 1 berarti model salah atau galat terlalu kecil; jauh di bawah 1 berarti galat terlalu besar.
* **$R^2$** yang dekat dengan 1 tidak membuktikan modelnya benar.
* **Validasi silang** membantu memilih derajat polinomial tanpa mencocokkan derau.

## Kesalahan yang sering terjadi

* Mengambil logaritma data tanpa mengubah bobotnya. Gunakan $\sigma_{\ln y} = \sigma_y/y$.
* Tebakan awal yang buruk pada model berosilasi. Ambil frekuensi awal dari FFT.
* Memaksa garis melewati titik nol sehingga galat sistematik tersembunyi.

## Isi modul

| Berkas | Jenis | Isi |
| :--- | :--- | :--- |
| [`01_regresi_linier.py`](Python/01_regresi_linier.py) | Python | Regresi Linier y = m x + c beserta ketidakpastiannya |
| [`02_regresi_polinomial.py`](Python/02_regresi_polinomial.py) | Python | Regresi Polinomial dan pemilihan derajat |
| [`03_exponential_fit.py`](Python/03_exponential_fit.py) | Python | Pencocokan Eksponensial N = N0 exp(-lambda t) |
| [`04_gaussian_fit.py`](Python/04_gaussian_fit.py) | Python | Pencocokan Puncak Gauss dengan algoritma Gauss-Newton/Levenberg-Marquardt |
| [`05_curve_fit_scipy.py`](Python/05_curve_fit_scipy.py) | Python | Pencocokan Kurva Nonlinier dengan scipy.optimize.curve_fit |
| [`06_chi_square_fit.py`](Python/06_chi_square_fit.py) | Python | Pencocokan Chi-Kuadrat untuk garis lurus dengan galat berbeda-beda |
| [`07_fitting_data_eksperimen.py`](Python/07_fitting_data_eksperimen.py) | Python | Alur Lengkap Analisis Data Praktikum: mengukur g dengan bandul |
| [`01_regresi_linier.xlsx`](Excel/01_regresi_linier.xlsx) | Excel | Lembar kerja dengan rumus hidup |
| [`06_chi_square_fit.xlsx`](Excel/06_chi_square_fit.xlsx) | Excel | Lembar kerja dengan rumus hidup |

## Menjalankan

```bash
cd "03_Scientific_Computing/02_Data_Fitting_dan_Regresi"
python "Python/01_regresi_linier.py"
```

Beberapa skrip menanyakan nilai masukan. Tekan Enter untuk memakai nilai bawaan yang tertulis di dalam kurung siku.

## Latihan

1. Buang satu data dari regresi hukum Ohm. Seberapa besar hambatan berubah dibandingkan galatnya?
2. Cocokkan data bandulmu sendiri dengan `07_fitting_data_eksperimen.py`.
