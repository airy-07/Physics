# Panduan Penamaan File

Dokumen ini merinci aturan di [struktur repositori](../00_Pendahuluan/04_struktur_repo.md).

## Aturan umum

1. Gunakan huruf kecil dan garis bawah (`snake_case`). Jangan memakai spasi, tanda hubung, atau huruf beraksen.
2. Awali dengan nomor urut dua digit sesuai urutan belajar: `05_iterasi_jacobi.py`.
3. Pakai nama yang menjelaskan isinya. `03_metode_newton_raphson.py` lebih baik daripada `newton.py`.
4. Versi Python, MATLAB, dan Excel dari metode yang sama memakai nama yang sama dan hanya berbeda ekstensi.

## Nama folder

| Tingkat | Pola | Contoh |
| :--- | :--- | :--- |
| Modul | `NN_Nama_Modul` | `01_Metode_Numerik` |
| Topik | `NN_Nama_Topik` | `02_Pencarian_Akar` |
| Bahasa | tetap | `Python`, `MATLAB`, `Excel` |
| Keluaran proyek | tetap | `hasil` |

Nama folder memakai huruf besar di awal setiap kata.

## Nama berkas

| Jenis | Pola | Contoh |
| :--- | :--- | :--- |
| Skrip materi | `NN_nama_metode.py` | `05_runge_kutta_4.py` |
| Skrip proyek dan topik lanjut | `nama_program.py` | `fdm_panas_1d.py` |
| Notebook | `NN_demo_topik.ipynb` | `01_demo_metode_numerik.ipynb` |
| Dataset | `data_nama.csv` | `data_osilator.csv` |
| Gambar hasil | `nama_hasil.png` | `transisi_fase.png` |

Skrip proyek dan topik lanjut tidak memakai nomor supaya dapat saling memanggil dengan `import`. Contohnya `visualisasi_orbit.py` mengimpor `simulasi_tata_surya.py`.

## Akibat nomor di depan nama

* **Python:** `import 05_runge_kutta_4` adalah kesalahan sintaks. Gunakan `runpy`:

  ```python
  import runpy
  rk4 = runpy.run_path("Python/05_runge_kutta_4.py")
  print([nama for nama in rk4 if not nama.startswith("_")])
  ```

* **MATLAB dan Octave:** lihat [cara menjalankan berkas `.m`](../00_Pendahuluan/02_instalasi_matlab_octave.md#5-menjalankan-berkas-m-di-repositori-ini).

## Nama di dalam kode

| Jenis | Gaya | Contoh |
| :--- | :--- | :--- |
| Fungsi dan variabel | `snake_case` | `hitung_energi` |
| Kelas | `PascalCase` | `SimulasiPendulum` |
| Konstanta | huruf besar | `SIGMA`, `G` |

Aturan lengkap gaya kode ada di [panduan kontribusi](../00_Pendahuluan/05_panduan_kontribusi.md).
