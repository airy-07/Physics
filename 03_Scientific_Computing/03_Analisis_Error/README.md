# Modul 03.03: Analisis Error

Hasil pengukuran tanpa ketidakpastian belum lengkap. Tulislah $x = \bar x \pm \Delta x$ beserta satuannya.

## Teori

**Galat acak** membuat hasil tersebar dan mengecil bila pengukuran diulang. **Galat sistematik** menggeser semua hasil ke arah yang sama dan tidak hilang dengan pengulangan.

$$s = \sqrt{\frac{\sum(x_i-\bar x)^2}{N-1}},\qquad SE = \frac{s}{\sqrt N}$$

Simpangan baku $s$ menyatakan sebaran satu pengukuran. Galat baku $SE$ menyatakan ketidakpastian rata-ratanya. Untuk data sedikit, selang kepercayaan memakai distribusi t.

**Perambatan galat** untuk $f(x, y, \dots)$ dengan galat yang tidak berkorelasi:

$$\sigma_f^2 = \left(\frac{\partial f}{\partial x}\right)^2\sigma_x^2 + \left(\frac{\partial f}{\partial y}\right)^2\sigma_y^2 + \dots$$

| Bentuk | Galat |
| :--- | :--- |
| $f = x \pm y$ | $\sigma_f^2 = \sigma_x^2 + \sigma_y^2$ |
| $f = xy$ atau $x/y$ | $(\sigma_f/f)^2 = (\sigma_x/x)^2 + (\sigma_y/y)^2$ |
| $f = x^n$ | $\sigma_f/\lvert f\rvert = \lvert n\rvert\thinspace \sigma_x/\lvert x\rvert$ |
| $f = \ln x$ | $\sigma_f = \sigma_x/x$ |

**Uji chi-kuadrat** $\chi^2 = \sum(O_i-E_i)^2/E_i$ membandingkan cacahan dengan harapan. Nilai $p$ yang sangat kecil berarti data sulit dijelaskan oleh model.

## Menulis hasil

Bulatkan galat ke 1 atau 2 angka penting, lalu bulatkan nilainya ke tempat desimal yang sama: $9{,}807 \pm 0{,}029$ m/s$^2$.

## Isi modul

| Berkas | Jenis | Isi |
| :--- | :--- | :--- |
| [`01_error_absolut_relatif.py`](Python/01_error_absolut_relatif.py) | Python | Galat Absolut dan Relatif, serta sumber galat numerik |
| [`02_propagasi_error.py`](Python/02_propagasi_error.py) | Python | Perambatan Galat (Propagasi Error) |
| [`03_standard_deviation.py`](Python/03_standard_deviation.py) | Python | Simpangan Baku (Standard Deviation) |
| [`04_standard_error.py`](Python/04_standard_error.py) | Python | Galat Baku Rata-rata (Standard Error) |
| [`05_chi_square.py`](Python/05_chi_square.py) | Python | Uji Chi-Kuadrat kesesuaian (goodness of fit) |
| [`06_uncertainty_plot.py`](Python/06_uncertainty_plot.py) | Python | Menampilkan Ketidakpastian: batang galat, pita kepercayaan, dan penulisan hasil |
| [`02_propagasi_error.xlsx`](Excel/02_propagasi_error.xlsx) | Excel | Lembar kerja dengan rumus hidup |

## Menjalankan

```bash
cd "03_Scientific_Computing/03_Analisis_Error"
python "Python/01_error_absolut_relatif.py"
```

Beberapa skrip menanyakan nilai masukan. Tekan Enter untuk memakai nilai bawaan yang tertulis di dalam kurung siku.

## Latihan

1. Pada pengukuran $g$ dengan bandul, mana yang lebih berpengaruh: galat panjang 0,5 persen atau galat periode 0,5 persen?
2. Berapa kali pengukuran harus diulang agar galat baku menjadi seperlima?
