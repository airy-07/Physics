# Modul 02.07: Fisika Lingkungan

Modul ini menerapkan fisika pada cahaya, udara, tanah, dan energi Matahari.

## Teori

* **Cahaya:** iluminansi lampu titik turun sebagai $1/d^2$ dan bergantung pada sudut datang. Tanaman memanfaatkan panjang gelombang 400 sampai 700 nm, yang dinyatakan sebagai PPFD ($\mu\text{mol}\ \text{m}^{-2}\ \text{s}^{-1}$). Konversi dari lux bergantung pada jenis lampu.
* **Kepulan Gauss:** konsentrasi polutan dari cerobong dengan tinggi efektif $H$

$$C = \frac{Q}{2\pi u\sigma_y\sigma_z}e^{-y^2/2\sigma_y^2}\left[e^{-(z-H)^2/2\sigma_z^2} + e^{-(z+H)^2/2\sigma_z^2}\right]$$

* **Neraca energi permukaan:** $C\frac{dT}{dt} = (1-a)S + \varepsilon_a\sigma T_u^4 - \varepsilon\sigma T^4 - h(T - T_u)$. Penyimpanan panas membuat suhu tertinggi terjadi setelah tengah hari.
* **Panel surya:** $P = GA\eta[1 - \beta(T_{sel} - 25)]$. Panel yang lebih panas menghasilkan daya lebih kecil.
* **Model kotak kualitas udara:** $\frac{dC}{dt} = \frac EH + \frac uL(C_0 - C) - kC$.
* **Panas dalam tanah:** ayunan suhu meluruh sebagai $e^{-z/d}$ dengan kedalaman redaman $d = \sqrt{2\alpha/\omega}$.
* **Posisi Matahari:** $\cos\theta_z = \sin\phi\sin\delta + \cos\phi\cos\delta\cos\omega$.

## Batas model

Model-model ini sengaja disederhanakan untuk belajar. Kepulan Gauss, misalnya, hanya berlaku untuk medan datar dan angin tetap. Jangan memakainya untuk keputusan keselamatan tanpa data dan model yang sudah divalidasi.

## Isi modul

| Berkas | Jenis | Isi |
| :--- | :--- | :--- |
| [`01_model_distribusi_cahaya_lux_par.py`](Python/01_model_distribusi_cahaya_lux_par.py) | Python | Distribusi Cahaya: iluminansi (lux) dan PAR |
| [`02_model_penyebaran_polutan.py`](Python/02_model_penyebaran_polutan.py) | Python | Penyebaran Polutan dari Cerobong: Model Kepulan Gauss (Gaussian Plume) |
| [`03_model_suhu_harian.py`](Python/03_model_suhu_harian.py) | Python | Model Suhu Harian: neraca energi permukaan dan pencocokan data |
| [`04_model_energi_surya.py`](Python/04_model_energi_surya.py) | Python | Model Energi Surya: daya panel dan kurva arus-tegangan |
| [`05_model_kualitas_udara.py`](Python/05_model_kualitas_udara.py) | Python | Model Kualitas Udara Kotak (Box Model) dan indeks ISPU |
| [`06_model_difusi_panas_lingkungan.py`](Python/06_model_difusi_panas_lingkungan.py) | Python | Difusi Panas dalam Tanah |
| [`07_model_radiasi_matahari.py`](Python/07_model_radiasi_matahari.py) | Python | Model Radiasi Matahari pada permukaan horizontal, langit cerah |
| [`04_model_energi_surya.m`](MATLAB/04_model_energi_surya.m) | MATLAB/Octave | Daya panel P = G A eta [1 - beta (Tsel - 25)] |

## Menjalankan

```bash
cd "02_Fisika_Komputasi/07_Fisika_Lingkungan"
python "Python/01_model_distribusi_cahaya_lux_par.py"
```

Beberapa skrip menanyakan nilai masukan. Tekan Enter untuk memakai nilai bawaan yang tertulis di dalam kurung siku.

Cara menjalankan berkas MATLAB/Octave dijelaskan di [panduan instalasi](../../00_Pendahuluan/02_instalasi_matlab_octave.md#5-menjalankan-berkas-m-di-repositori-ini).

## Latihan

1. Berapa tinggi cerobong agar konsentrasi maksimum di tanah menjadi separuhnya?
2. Pada kedalaman berapa ayunan suhu harian tanah tinggal 1 persen?
