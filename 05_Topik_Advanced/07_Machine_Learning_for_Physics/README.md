# Modul 05.07: Machine Learning untuk Fisika

Modul ini menerapkan pembelajaran mesin pada persoalan fisika. Semua contoh ditulis dengan NumPy agar cara kerjanya terlihat, tanpa pustaka seperti PyTorch.

## Tiga pendekatan

**1. Jaringan saraf dari data.** Jaringan mempelajari percepatan dari pasangan (keadaan, percepatan):

$$\mathbf a_{l} = \tanh(\mathbf a_{l-1}W_l + \mathbf b_l),\qquad L = \frac1N\sum(\hat y - y)^2$$

Gradiennya dihitung dengan perambatan balik dan parameternya diperbarui dengan Adam. Selalu periksa gradien buatan sendiri terhadap beda hingga.

**2. PINN** (*Physics-Informed Neural Network*). Jaringan dilatih agar memenuhi persamaan diferensial, tanpa data solusi. Untuk osilator teredam:

$$L = \frac1N\sum_i\left[\ddot u(t_i) + 2\gamma\dot u(t_i) + \omega^2u(t_i)\right]^2,\qquad u(t) = 1 + t^2N(t)$$

Bentuk $u(t)$ dipilih supaya syarat awal terpenuhi dengan sendirinya.

**3. Menemukan persamaan** (SINDy). Turunan data dicocokkan dengan kombinasi fungsi calon, lalu koefisien kecil dihapus. Hasilnya berupa persamaan yang dapat dibaca manusia. Pada contoh ini, ketujuh koefisien sistem Lorenz ditemukan kembali.

## Batasnya

* Jaringan saraf tidak dapat dipercaya di luar daerah data latihnya. Skrip menunjukkan contohnya.
* Untuk persamaan sederhana, metode numerik biasa jauh lebih cepat dan teliti daripada PINN. PINN berguna untuk masalah balik dan data yang tidak lengkap.
* Ramalan sistem kacau tetap terbatas walaupun persamaannya hampir tepat.

## Isi modul

| Berkas | Jenis | Isi |
| :--- | :--- | :--- |
| [`neural_network_osilator.py`](Python/neural_network_osilator.py) | Python | Jaringan Saraf dari Nol: mempelajari dinamika bandul dari data |
| [`physics_informed_neural_network_pinn.py`](Python/physics_informed_neural_network_pinn.py) | Python | Physics-Informed Neural Network (PINN) dengan NumPy |
| [`regresi_data_fisika.py`](Python/regresi_data_fisika.py) | Python | Menemukan Persamaan dari Data (regresi renggang, metode SINDy) |

## Menjalankan

```bash
cd "05_Topik_Advanced/07_Machine_Learning_for_Physics"
python "Python/neural_network_osilator.py"
```

## Latihan

1. Kurangi data latih menjadi 100 titik. Seberapa buruk ramalannya?
2. Naikkan derau pada data Lorenz sampai SINDy gagal menemukan persamaannya.
