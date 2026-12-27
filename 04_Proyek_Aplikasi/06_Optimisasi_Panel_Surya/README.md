# Proyek 04.06: Optimisasi Panel Surya

Mencari kemiringan dan arah panel surya yang menghasilkan energi tahunan terbesar.

![Optimisasi panel](hasil/optimisasi_panel.png)

## Model

$$G = B\cos\theta + D\frac{1+\cos\beta}{2} + \rho_g(B\cos\theta_z + D)\frac{1-\cos\beta}{2}$$

$B$ radiasi langsung, $D$ radiasi baur, $\beta$ kemiringan panel, dan $\theta$ sudut datang. Posisi Matahari dihitung dari lintang, hari, dan jam. Kemiringan dan arah terbaik dicari dengan metode Nelder-Mead.

## Hasil untuk Jakarta (lintang -6,2 derajat)

* Kemiringan terbaik sekitar 8 derajat menghadap utara.
* Keuntungannya atas panel mendatar kurang dari 1 persen, karena Matahari hampir tegak lurus sepanjang tahun. Kemiringan sekitar 10 derajat tetap disarankan agar hujan membersihkan debu.
* Untuk langit cerah, kemiringan terbaik sedikit lebih kecil dari besar lintangnya.

Indeks kecerahan bulanan di dalam skrip adalah nilai contoh. Ganti dengan data setempat untuk perancangan nyata.

## Isi modul

| Berkas | Jenis | Isi |
| :--- | :--- | :--- |
| [`model_radiasi_matahari.py`](model_radiasi_matahari.py) | Python | Radiasi Matahari pada panel miring |
| [`optimisasi_sudut_panel.py`](optimisasi_sudut_panel.py) | Python | Optimisasi sudut panel surya |

## Menjalankan

```bash
cd "04_Proyek_Aplikasi/06_Optimisasi_Panel_Surya"
python "model_radiasi_matahari.py"
```

## Pengembangan

1. Hitung keuntungan panel yang sudutnya diatur setiap bulan.
2. Tambahkan pengaruh suhu panel dan bayangan bangunan.
