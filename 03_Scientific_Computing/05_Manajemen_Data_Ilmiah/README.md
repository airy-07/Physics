# Modul 03.05: Manajemen Data Ilmiah

Data yang tersimpan rapi dapat dibaca ulang dan diperiksa orang lain, termasuk dirimu sendiri beberapa bulan kemudian.

## Memilih format

| Format | Cocok untuk | Catatan |
| :--- | :--- | :--- |
| CSV | tabel kecil sampai sedang | terbaca di mana saja, tidak menyimpan tipe data |
| Excel | tabel dengan rumus dan beberapa lembar | hindari untuk data sangat besar |
| JSON | parameter dan metadata | terstruktur, tidak efisien untuk array besar |
| NPZ | array NumPy | terkompresi dan tidak kehilangan ketelitian |

## Kebiasaan baik

1. **Jangan ubah data mentah.** Simpan hasil olahan di berkas lain.
2. **Simpan parameter bersama hasilnya**: nilai masukan, benih acak, versi program, dan waktu.
3. **Tulis satuan** pada nama kolom atau metadata, misalnya `durasi_s`.
4. **Periksa data sebelum analisis**: jumlah baris, tipe kolom, nilai kosong, dan nilai yang tidak masuk akal.
5. **Gunakan log** daripada `print` untuk percobaan yang panjang.
6. Perhatikan pemisah desimal. Excel berbahasa Indonesia menyimpan `1,5` dan memisahkan kolom dengan titik koma; di pandas pakai `sep=";", decimal=","`.

Folder [`Dataset_Contoh/`](Dataset_Contoh) berisi data kecil yang dipakai skrip di modul ini. Data tersebut adalah data contoh, bukan hasil pengukuran.

## Isi modul

| Berkas | Jenis | Isi |
| :--- | :--- | :--- |
| [`01_baca_csv.py`](Python/01_baca_csv.py) | Python | Membaca Data CSV |
| [`02_baca_excel.py`](Python/02_baca_excel.py) | Python | Membaca dan Menulis Excel dengan pandas dan openpyxl |
| [`03_baca_json.py`](Python/03_baca_json.py) | Python | Membaca dan Menulis JSON |
| [`04_simpan_hasil_simulasi.py`](Python/04_simpan_hasil_simulasi.py) | Python | Menyimpan Hasil Simulasi agar dapat diulang |
| [`05_logging_eksperimen.py`](Python/05_logging_eksperimen.py) | Python | Mencatat Eksperimen dengan modul logging |

## Menjalankan

```bash
cd "03_Scientific_Computing/05_Manajemen_Data_Ilmiah"
python "Python/01_baca_csv.py"
```

## Latihan

1. Simpan hasil simulasi bandul ke NPZ dan JSON, lalu jalankan ulang dari metadatanya.
2. Hapus satu nilai dari CSV dan lihat bagaimana pandas menandainya.
