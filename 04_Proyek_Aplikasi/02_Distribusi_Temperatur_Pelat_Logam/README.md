# Proyek 04.02: Distribusi Temperatur Pelat Logam

Simulasi pemanasan pelat logam 20 x 20 cm yang salah satu sisinya bersuhu 100 °C.

![Peta suhu](hasil/peta_suhu.png)

## Model

$$\frac{\partial T}{\partial t} = \alpha\left(\frac{\partial^2T}{\partial x^2} + \frac{\partial^2T}{\partial y^2}\right) + \frac{q}{\rho c}$$

Metode **ADI** (Peaceman-Rachford) membagi satu langkah waktu menjadi dua. Setengah langkah pertama implisit pada arah x, setengah berikutnya pada arah y. Setiap langkah hanya memerlukan SPL tridiagonal dan stabil untuk semua $\Delta t$.

## Hasil

* Suhu tunak di pusat pelat tepat 40 °C, sama dengan rata-rata suhu keempat sisinya untuk pelat persegi.
* Keadaan tunak cocok dengan deret Fourier dengan selisih di bawah 0,1 °C di bagian dalam.
* Tembaga dan aluminium mencapai keadaan tunak sekitar delapan kali lebih cepat daripada baja, sesuai perbandingan difusivitasnya.

## Isi modul

| Berkas | Jenis | Isi |
| :--- | :--- | :--- |
| [`heat_equation_2d.py`](heat_equation_2d.py) | Python | Distribusi Temperatur Pelat Logam |
| [`visualisasi_heatmap.py`](visualisasi_heatmap.py) | Python | Peta suhu pelat logam pada beberapa waktu, isoterm, dan suhu pusat |

## Menjalankan

```bash
cd "04_Proyek_Aplikasi/02_Distribusi_Temperatur_Pelat_Logam"
python "heat_equation_2d.py"
```

## Pengembangan

1. Ganti salah satu sisi menjadi terisolasi, $\partial T/\partial n = 0$.
2. Tambahkan pendinginan udara di permukaan pelat.
