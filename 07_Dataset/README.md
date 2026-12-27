# Dataset

Data kecil untuk latihan membaca berkas, membuat grafik, dan mencocokkan kurva.

> [!IMPORTANT]
> Semua data di folder ini adalah **data contoh**, bukan hasil pengukuran. Jangan mengutipnya sebagai data ilmiah.

## Isi

| Berkas | Baris | Isi |
| :--- | :---: | :--- |
| [`data_intensitas_cahaya.csv`](data_intensitas_cahaya.csv) | 5 | Terang cahaya dari pagi sampai sore |
| [`data_osilator.csv`](data_osilator.csv) | 5 | Gerak osilator harmonik tanpa redaman |
| [`data_panel_surya.csv`](data_panel_surya.csv) | 5 | Daya panel surya pada beberapa kemiringan |
| [`data_suhu_harian.csv`](data_suhu_harian.csv) | 5 | Suhu harian selama lima hari |

## Kolom dan satuan

Berkas CSV tidak menyimpan satuan. Satuan di bawah ini ditafsirkan dari nama kolom dan besar nilainya.

| Berkas | Kolom | Arti | Satuan |
| :--- | :--- | :--- | :--- |
| Intensitas cahaya | `waktu` | jam pengamatan | jam:menit |
| | `lux` | iluminansi | lux |
| | `par` | cahaya untuk fotosintesis (400 sampai 700 nm) | µmol m⁻² s⁻¹ |
| Osilator | `waktu` | waktu | s |
| | `posisi` | simpangan | m |
| | `kecepatan` | kecepatan | m/s |
| | `energi` | energi total | J |
| Panel surya | `sudut` | kemiringan panel | derajat |
| | `radiasi` | radiasi yang diterima | W/m² |
| | `efisiensi` | efisiensi panel | tanpa satuan |
| | `daya` | daya keluaran per luas panel | W/m² |
| Suhu harian | `tanggal` | tanggal | tahun-bulan-hari |
| | `suhu_min`, `suhu_max`, `suhu_rata_rata` | suhu udara | °C |

## Hubungan antar-kolom

Hubungan ini dapat dipakai untuk memeriksa data setelah dibaca:

* **Cahaya:** `par` = 0,02 × `lux`. Angka 0,02 dekat dengan faktor cahaya Matahari, sekitar 0,0185.
* **Osilator:** `posisi` = cos t dan `kecepatan` = -sin t, sehingga `energi` = ½(x² + v²) = 0,5 untuk m = k = 1.
* **Panel surya:** `daya` = `radiasi` × `efisiensi`.
* **Suhu:** `suhu_rata_rata` adalah nilai tengah antara `suhu_min` dan `suhu_max`, dengan pembulatan.

## Contoh membaca

```python
import pandas as pd

data = pd.read_csv("07_Dataset/data_osilator.csv")
print(data.describe())
```

Contoh yang lebih lengkap ada di [Modul 03.05](../03_Scientific_Computing/05_Manajemen_Data_Ilmiah/README.md).
