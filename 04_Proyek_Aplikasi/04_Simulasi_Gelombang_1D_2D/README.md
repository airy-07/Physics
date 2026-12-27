# Proyek 04.04: Simulasi Gelombang 1D dan 2D

Pantulan gelombang di sambungan dua tali, bunyi tali gitar, serta difraksi dua celah.

![Difraksi dua celah](hasil/gelombang_2d.gif)

![Pola intensitas](hasil/dua_celah.png)

![Pantulan pada sambungan tali](hasil/gelombang_1d.png)

## Model

$$\frac{\partial^2u}{\partial t^2} = c^2\nabla^2u$$

Skema leapfrog stabil bila $c\Delta t/\Delta x \le 1$ di satu dimensi dan $\le 1/\sqrt2$ di dua dimensi. Lapisan peredam di tepi mencegah pantulan yang tidak diinginkan.

Pada sambungan dua tali bertegangan sama:

$$r = \frac{c_2 - c_1}{c_2 + c_1},\qquad t = \frac{2c_2}{c_1 + c_2}$$

Maksimum difraksi dua celah terjadi pada $d\sin\theta = m\lambda$.

## Hasil

* Koefisien pantul dan terus cocok dengan teori sampai tiga angka desimal. Pulsa terbalik saat memasuki tali yang lebih berat.
* Frekuensi tali gitar adalah 110, 220, dan 330 Hz.
* Sudut maksimum orde 1 dan 2 cocok dalam 0,5 derajat.

## Isi modul

| Berkas | Jenis | Isi |
| :--- | :--- | :--- |
| [`animasi_gelombang.py`](animasi_gelombang.py) | Python | Animasi gelombang air dari dua celah |
| [`gelombang_1d.py`](gelombang_1d.py) | Python | Gelombang 1D pada tali tak homogen |
| [`gelombang_2d.py`](gelombang_2d.py) | Python | Gelombang 2D, difraksi dan interferensi dua celah |

## Menjalankan

```bash
cd "04_Proyek_Aplikasi/04_Simulasi_Gelombang_1D_2D"
python "animasi_gelombang.py"
```

## Pengembangan

1. Ubah menjadi satu celah dan cari sudut minimum pertamanya.
2. Tambahkan daerah dengan cepat rambat berbeda untuk melihat pembiasan.
