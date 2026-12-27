# Proyek 04.05: Model Penyebaran Polutan

Simulasi asap dua cerobong di kawasan 20 x 14 km dengan arah angin yang berubah.

![Peta polutan](hasil/peta_polutan.png)

## Model

$$\frac{\partial C}{\partial t} + u\frac{\partial C}{\partial x} + v\frac{\partial C}{\partial y} = K\nabla^2C - kC + S$$

Metode volume hingga menjaga massa total. Fluks adveksi memakai pembatas van Leer agar orde dua tetapi tidak menghasilkan konsentrasi negatif.

## Hasil

* Uji terhadap kepulan Gauss yang memiliki solusi eksak memberi orde sekitar 2, massa kekal, dan konsentrasi tidak pernah negatif.
* Paparan di satu lokasi sangat bergantung pada arah angin. Lokasi yang sama dapat bersih selama satu jam lalu terpapar.

Lokasi, emisi, dan angin pada proyek ini adalah contoh, bukan data kota nyata.

## Isi modul

| Berkas | Jenis | Isi |
| :--- | :--- | :--- |
| [`advection_diffusion_pollutant.py`](advection_diffusion_pollutant.py) | Python | Penyebaran Polutan 2D (adveksi-difusi dengan volume hingga) |
| [`visualisasi_peta_polutan.py`](visualisasi_peta_polutan.py) | Python | Peta konsentrasi polutan dan paparan di beberapa lokasi |

## Menjalankan

```bash
cd "04_Proyek_Aplikasi/05_Model_Penyebaran_Polutan"
python "advection_diffusion_pollutant.py"
```

## Pengembangan

1. Tambahkan cerobong ketiga dan hitung paparan kumulatif.
2. Cari letak cerobong yang memberi paparan terkecil pada ketiga lokasi.
