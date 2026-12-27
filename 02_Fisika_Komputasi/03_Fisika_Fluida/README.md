# Modul 02.03: Fisika Fluida

Modul ini membahas aliran ideal, aliran kental di dalam pipa dan saluran, penyebaran zat, serta simulasi fluida dengan metode Lattice Boltzmann.

## Teori

$$\text{Kontinuitas:}\quad A_1v_1 = A_2v_2$$

$$\text{Bernoulli:}\quad P + \tfrac12\rho v^2 + \rho gh = \text{tetap}$$

$$\text{Navier-Stokes:}\quad \rho\left(\frac{\partial\mathbf u}{\partial t} + \mathbf u\cdot\nabla\mathbf u\right) = -\nabla P + \mu\nabla^2\mathbf u + \mathbf f,\qquad \nabla\cdot\mathbf u = 0$$

Bernoulli hanya berlaku di sepanjang garis arus untuk aliran tunak, tak termampatkan, dan tanpa gesekan.

**Bilangan Reynolds** $Re = \rho vD/\mu$ membandingkan inersia dengan kekentalan. Di dalam pipa, aliran umumnya laminar untuk $Re < 2300$ dan turbulen untuk $Re > 4000$.

**Aliran Poiseuille** di pipa berjari-jari $R$ memiliki profil parabola dan debit

$$v(r) = \frac{\Delta P}{4\mu L}(R^2 - r^2),\qquad Q = \frac{\pi R^4\Delta P}{8\mu L}$$

Debit sebanding dengan pangkat empat jari-jari, sehingga penyempitan kecil sangat berpengaruh.

**Kehilangan tekanan** pada pipa panjang mengikuti Darcy-Weisbach, $\Delta P = f\frac LD\frac{\rho v^2}{2}$. Untuk aliran laminar $f = 64/Re$; untuk aliran turbulen $f$ bergantung pada kekasaran pipa.

**Difusi dan dispersi.** Hukum Fick $J = -D\thinspace \partial_xC$ membuat zat menyebar sejauh $\sqrt{2Dt}$. Di dalam aliran geser antara dua pelat, penyebarannya jauh lebih cepat: $D_{eff} = D(1 + Pe^2/210)$ dengan $Pe = UH/D$. Gejala ini disebut dispersi Taylor.

**Lattice Boltzmann** mensimulasikan populasi partikel pada kisi dan menghasilkan aliran Navier-Stokes. Teorinya dibahas di [Modul 05.04](../../05_Topik_Advanced/04_Lattice_Boltzmann_Method/README.md).

## Isi modul

| Berkas | Jenis | Isi |
| :--- | :--- | :--- |
| [`01_hukum_bernoulli.py`](Python/01_hukum_bernoulli.py) | Python | Hukum Bernoulli untuk fluida ideal (tak termampatkan, tanpa gesekan, tunak) |
| [`02_aliran_pipa.py`](Python/02_aliran_pipa.py) | Python | Aliran Pipa: bilangan Reynolds, faktor gesek, dan kehilangan tekanan |
| [`03_profil_poiseuille.py`](Python/03_profil_poiseuille.py) | Python | Profil Aliran Poiseuille dalam pipa, tunak dan saat mulai mengalir |
| [`04_persamaan_kontinuitas.py`](Python/04_persamaan_kontinuitas.py) | Python | Persamaan Kontinuitas: kekekalan massa fluida |
| [`05_difusi_zat_cair.py`](Python/05_difusi_zat_cair.py) | Python | Difusi Zat dalam Cairan (Hukum Fick) |
| [`06_advection_diffusion_fluid.py`](Python/06_advection_diffusion_fluid.py) | Python | Adveksi-Difusi Zat dalam Aliran Geser (dispersi Taylor) |
| [`07_lattice_boltzmann_2d.py`](Python/07_lattice_boltzmann_2d.py) | Python | Lattice Boltzmann 2D (D2Q9) untuk aliran antara dua pelat |
| [`profil_kecepatan_aliran.m`](MATLAB/profil_kecepatan_aliran.m) | MATLAB/Octave | Aliran Hagen-Poiseuille: v(r) = dpdx (R^2 - r^2)/(4 mu) |

## Menjalankan

```bash
cd "02_Fisika_Komputasi/03_Fisika_Fluida"
python "Python/01_hukum_bernoulli.py"
```

Beberapa skrip menanyakan nilai masukan. Tekan Enter untuk memakai nilai bawaan yang tertulis di dalam kurung siku.

Cara menjalankan berkas MATLAB/Octave dijelaskan di [panduan instalasi](../../00_Pendahuluan/02_instalasi_matlab_octave.md#5-menjalankan-berkas-m-di-repositori-ini).

## Latihan

1. Berapa perubahan debit bila jari-jari pipa berkurang 10 persen?
2. Hitung selisih tekanan untuk mengalirkan air 1 m/s di pipa 100 m berdiameter 5 cm.
