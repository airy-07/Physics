# Progres Pengerjaan & Migrasi (Physics_Dev -> Physics)

Dokumen ini digunakan untuk memantau progres pengerjaan berkas dan migrasi dari repositori privat (`Physics_Dev`) ke repositori publik (`Physics`).

### Petunjuk Penggunaan:
- `[ ]` : **Belum Dikerjakan** (Belum ada di privat maupun publik).
- `[x]` : **Selesai & Sinkron** (Sudah selesai di `Physics_Dev` dan isinya sama persis dengan `Physics` publik).
- `[~]` : **Sedang Direvisi / Belum Sinkron** (Sudah ada di repo publik, tetapi versi privat memiliki perubahan baru yang belum di-upload).

### Panduan Alur Kerja Sehari-hari (Git & Progress Cheat Sheet)

#### A. Saat Sedang Mengerjakan/Merevisi Kode (Repo Privat)
1. Anda bebas mengedit berkas di dalam `Physics_Dev`.
2. Jika ada berkas yang Anda ubah dan belum sempat di-upload ke publik, ubah statusnya di `PROGRES.md` menjadi `[~]` (Sedang Direvisi).
3. Simpan revisi Anda ke repo privat (GitHub `Physics_Dev`):
   ```bash
   git add .
   git commit -m "merevisi metode [nama_berkas]"
   git push origin main
   ```

#### B. Mengetahui Perbedaan Antara Privat dan Publik (Pelacakan Otomatis)
Jika Anda lupa berkas mana saja yang isinya berbeda antara repo privat (`Physics_Dev`) dan publik (`Physics`), Anda bisa mengetik perintah ini di terminal:
```bash
git fetch public
git diff public/main --name-only
```
*Perintah ini akan langsung memunculkan daftar nama berkas yang telah Anda revisi di privat namun belum ada di publik!*

#### C. Saat Hasil Revisi Sudah Sesuai Keinginan (Upload ke Publik)
Setelah hasil revisi stabil dan Anda ingin mempublikasikannya ke repo publik:
1. Tandai kembali berkas tersebut menjadi `[x]` di `PROGRES.md`.
2. Jalankan perintah push ke remote publik:
   ```bash
   git add PROGRES.md
   git commit -m "sinkronisasi progres ke publik"
   git push public main
   ```
   *(Atau Anda cukup memberi tahu AI: **"Tolong sinkronkan revisi terbaru ke repo publik"**, dan AI akan melakukannya untuk Anda.)*

---

## Daftar Checklist Progres

- [x] **📁 00_Pendahuluan/**
  - [x] 01_instalasi_python.md
  - [x] 02_instalasi_matlab_octave.md
  - [x] 03_penggunaan_jupyter.md
  - [x] 04_struktur_repo.md
  - [x] 05_panduan_kontribusi.md
- [x] **📁 01_Metode_Numerik/**
  - [x] **📁 01_Sistem_Persamaan_Linier/**
    - [x] **📁 Excel/**
      - [x] 05_iterasi_jacobi.xlsx
      - [x] 06_iterasi_gauss_seidel.xlsx
    - [x] **📁 MATLAB/**
      - [x] 01_eliminasi_gauss.m
      - [x] 02_eliminasi_gauss_jordan.m
      - [x] 03_dekomposisi_lu.m
      - [x] 05_iterasi_jacobi.m
      - [x] 06_iterasi_gauss_seidel.m
    - [x] **📁 Python/**
      - [x] 01_eliminasi_gauss.py
      - [x] 02_eliminasi_gauss_jordan.py
      - [x] 03_dekomposisi_lu.py
      - [x] 04_dekomposisi_cholesky.py
      - [x] 05_iterasi_jacobi.py
      - [x] 06_iterasi_gauss_seidel.py
      - [x] 07_sor.py
      - [x] 08_conjugate_gradient.py
      - [x] 09_gmres.py
      - [x] 10_biconjugate_gradient.py
      - [x] 11_dekomposisi_qr.py
      - [x] 12_pseudoinverse_svd.py
  - [x] **📁 02_Pencarian_Akar/**
    - [x] **📁 Excel/**
      - [x] 01_metode_bisection.xlsx
      - [x] 03_metode_newton_raphson.xlsx
    - [x] **📁 MATLAB/**
      - [x] 01_metode_bisection.m
      - [x] 03_metode_newton_raphson.m
    - [x] **📁 Python/**
      - [x] 01_metode_bisection.py
      - [x] 02_metode_regula_falsi.py
      - [x] 03_metode_newton_raphson.py
      - [x] 04_metode_secant.py
      - [x] 05_iterasi_titik_tetap.py
      - [x] 06_akar_polinomial.py
  - [x] **📁 03_Interpolasi_dan_Aproksimasi/**
    - [x] **📁 Excel/**
      - [x] 06_least_square.xlsx
    - [x] **📁 MATLAB/**
      - [x] 03_interpolasi_lagrange.m
      - [x] 06_least_square.m
    - [x] **📁 Python/**
      - [x] 01_interpolasi_linier.py
      - [x] 02_interpolasi_polinomial.py
      - [x] 03_interpolasi_lagrange.py
      - [x] 04_newton_divided_difference.py
      - [x] 05_spline_kubik.py
      - [x] 06_least_square.py
      - [x] 07_curve_fitting.py
  - [x] **📁 04_Diferensiasi_Numerik/**
    - [x] **📁 MATLAB/**
      - [x] 03_central_difference.m
    - [x] **📁 Python/**
      - [x] 01_forward_difference.py
      - [x] 02_backward_difference.py
      - [x] 03_central_difference.py
      - [x] 04_second_derivative.py
      - [x] 05_richardson_extrapolation.py
  - [x] **📁 05_Integrasi_Numerik/**
    - [x] **📁 Excel/**
      - [x] 01_aturan_trapesium.xlsx
      - [x] 02_aturan_simpson_1_3.xlsx
    - [x] **📁 MATLAB/**
      - [x] 01_aturan_trapesium.m
      - [x] 02_aturan_simpson_1_3.m
    - [x] **📁 Python/**
      - [x] 01_aturan_trapesium.py
      - [x] 02_aturan_simpson_1_3.py
      - [x] 03_aturan_simpson_3_8.py
      - [x] 04_aturan_boole.py
      - [x] 05_integrasi_romberg.py
      - [x] 06_kuadratur_gauss_legendre.py
      - [x] 07_integrasi_monte_carlo.py
      - [x] 08_adaptive_simpson.py
      - [x] 09_gauss_laguerre.py
      - [x] 10_gauss_hermite.py
  - [x] **📁 06_Persamaan_Diferensial_Biasa_ODE/**
    - [x] **📁 Excel/**
      - [x] 01_metode_euler.xlsx
    - [x] **📁 MATLAB/**
      - [x] 01_metode_euler.m
      - [x] 05_runge_kutta_4.m
    - [x] **📁 Python/**
      - [x] 01_metode_euler.py
      - [x] 02_metode_heun.py
      - [x] 03_metode_midpoint.py
      - [x] 04_runge_kutta_2.py
      - [x] 05_runge_kutta_4.py
      - [x] 06_adaptive_rk45.py
      - [x] 07_predictor_corrector.py
      - [x] 08_sistem_ode.py
  - [x] **📁 07_Persamaan_Diferensial_Parsial_PDE/**
    - [x] **📁 MATLAB/**
      - [x] 01_persamaan_panas_1d.m
      - [x] 05_persamaan_laplace.m
    - [x] **📁 Python/**
      - [x] 01_persamaan_panas_1d.py
      - [x] 02_persamaan_panas_2d.py
      - [x] 03_persamaan_gelombang_1d.py
      - [x] 04_persamaan_gelombang_2d.py
      - [x] 05_persamaan_laplace.py
      - [x] 06_persamaan_poisson.py
      - [x] 07_diffusion_equation.py
      - [x] 08_advection_diffusion.py
  - [x] **📁 08_Optimisasi_Numerik/**
    - [x] **📁 MATLAB/**
      - [x] 01_gradient_descent.m
    - [x] **📁 Python/**
      - [x] 01_gradient_descent.py
      - [x] 02_newton_optimization.py
      - [x] 03_conjugate_gradient_optimization.py
      - [x] 04_golden_section_search.py
      - [x] 05_simulated_annealing.py
      - [x] 06_genetic_algorithm.py
- [x] **📁 02_Fisika_Komputasi/**
  - [x] **📁 01_Mekanika_Klasik/**
    - [x] **📁 MATLAB/**
      - [x] 04_osilator_harmonik.m
      - [x] 06_pendulum_sederhana.m
    - [x] **📁 Python/**
      - [x] 01_gerak_lurus.py
      - [x] 02_gerak_jatuh_bebas.py
      - [x] 03_gerak_parabola.py
      - [x] 04_osilator_harmonik.py
      - [x] 05_osilator_teredam.py
      - [x] 06_pendulum_sederhana.py
      - [x] 07_pendulum_ganda.py
      - [x] 08_gerak_planet.py
      - [x] 09_three_body_problem.py
      - [x] 10_energi_potensial.py
      - [x] 11_analisis_gaya_mekanik.py
      - [x] 12_perhitungan_torsi_motor.py
  - [x] **📁 02_Elektromagnetisme/**
    - [x] **📁 MATLAB/**
      - [x] 01_medan_listrik_muatan_titik.m
      - [x] 08_persamaan_poisson_listrik.m
    - [x] **📁 Python/**
      - [x] 01_medan_listrik_muatan_titik.py
      - [x] 02_potensial_listrik.py
      - [x] 03_medan_dipol_listrik.py
      - [x] 04_hukum_gauss.py
      - [x] 05_kapasitor_pelat_sejajar.py
      - [x] 06_medan_magnet_kawat_lurus.py
      - [x] 07_hukum_biot_savart.py
      - [x] 08_persamaan_poisson_listrik.py
      - [x] 09_gelombang_elektromagnetik.py
  - [x] **📁 03_Fisika_Fluida/**
    - [x] **📁 MATLAB/**
      - [x] profil_kecepatan_aliran.m
    - [x] **📁 Python/**
      - [x] 01_hukum_bernoulli.py
      - [x] 02_aliran_pipa.py
      - [x] 03_profil_poiseuille.py
      - [x] 04_persamaan_kontinuitas.py
      - [x] 05_difusi_zat_cair.py
      - [x] 06_advection_diffusion_fluid.py
      - [x] 07_lattice_boltzmann_2d.py
  - [x] **📁 04_Termodinamika_dan_Fisika_Statistik/**
    - [x] **📁 MATLAB/**
      - [x] 05_monte_carlo_pi.m
    - [x] **📁 Python/**
      - [x] 01_hukum_gas_ideal.py
      - [x] 02_distribusi_maxwell_boltzmann.py
      - [x] 03_random_walk_1d.py
      - [x] 04_random_walk_2d.py
      - [x] 05_monte_carlo_pi.py
      - [x] 06_model_ising_1d.py
      - [x] 07_model_ising_2d.py
      - [x] 08_simulated_annealing_fisika.py
  - [x] **📁 05_Mekanika_Kuantum/**
    - [x] **📁 MATLAB/**
      - [x] 04_schrodinger_finite_difference.m
    - [x] **📁 Python/**
      - [x] 01_partikel_dalam_kotak_1d.py
      - [x] 02_osilator_harmonik_kuantum.py
      - [x] 03_tunneling_effect.py
      - [x] 04_schrodinger_finite_difference.py
      - [x] 05_potensial_sumur_hingga.py
      - [x] 06_metode_variational.py
      - [x] 07_wave_packet_evolution.py
  - [x] **📁 06_Astrofisika_dan_Gravitasi/**
    - [x] **📁 MATLAB/**
      - [x] 02_orbit_planet.m
    - [x] **📁 Python/**
      - [x] 01_hukum_kepler.py
      - [x] 02_orbit_planet.py
      - [x] 03_orbit_biner.py
      - [x] 04_n_body_simulation.py
      - [x] 05_kecepatan_lepas.py
      - [x] 06_kurva_rotasi_galaksi.py
  - [x] **📁 07_Fisika_Lingkungan/**
    - [x] **📁 MATLAB/**
      - [x] 04_model_energi_surya.m
    - [x] **📁 Python/**
      - [x] 01_model_distribusi_cahaya_lux_par.py
      - [x] 02_model_penyebaran_polutan.py
      - [x] 03_model_suhu_harian.py
      - [x] 04_model_energi_surya.py
      - [x] 05_model_kualitas_udara.py
      - [x] 06_model_difusi_panas_lingkungan.py
      - [x] 07_model_radiasi_matahari.py
  - [x] **📁 08_Fisika_Modern_dan_Relativitas/**
    - [x] **📁 MATLAB/**
      - [x] 05_radiasi_benda_hitam.m
    - [x] **📁 Python/**
      - [x] 01_dilatasi_waktu.py
      - [x] 02_kontraksi_panjang.py
      - [x] 03_energi_relativistik.py
      - [x] 04_efek_fotolistrik.py
      - [x] 05_radiasi_benda_hitam.py
      - [x] 06_distribusi_planck.py
- [x] **📁 03_Scientific_Computing/**
  - [x] **📁 01_Visualisasi_Data/**
    - [x] **📁 MATLAB/**
      - [x] 01_plot_dasar.m
      - [x] 03_plot_3d.m
    - [x] **📁 Python/**
      - [x] 01_plot_dasar.py
      - [x] 02_subplot.py
      - [x] 03_plot_3d.py
      - [x] 04_heatmap_2d.py
      - [x] 05_contour_plot.py
      - [x] 06_animasi_pendulum.py
      - [x] 07_animasi_orbit.py
      - [x] 08_animasi_gelombang.py
  - [x] **📁 02_Data_Fitting_dan_Regresi/**
    - [x] **📁 Excel/**
      - [x] 01_regresi_linier.xlsx
      - [x] 06_chi_square_fit.xlsx
    - [x] **📁 Python/**
      - [x] 01_regresi_linier.py
      - [x] 02_regresi_polinomial.py
      - [x] 03_exponential_fit.py
      - [x] 04_gaussian_fit.py
      - [x] 05_curve_fit_scipy.py
      - [x] 06_chi_square_fit.py
      - [x] 07_fitting_data_eksperimen.py
  - [x] **📁 03_Analisis_Error/**
    - [x] **📁 Excel/**
      - [x] 02_propagasi_error.xlsx
    - [x] **📁 Python/**
      - [x] 01_error_absolut_relatif.py
      - [x] 02_propagasi_error.py
      - [x] 03_standard_deviation.py
      - [x] 04_standard_error.py
      - [x] 05_chi_square.py
      - [x] 06_uncertainty_plot.py
  - [x] **📁 04_Komputasi_Paralel/**
    - [x] **📁 MATLAB/**
      - [x] 01_parallel_loop.m
    - [x] **📁 Python/**
      - [x] 01_multiprocessing_dasar.py
      - [x] 02_parallel_monte_carlo.py
      - [x] 03_numba_acceleration.py
      - [x] 04_vectorization_numpy.py
      - [x] 05_gpu_cupy.py
      - [x] 06_benchmark_runtime.py
  - [x] **📁 05_Manajemen_Data_Ilmiah/**
    - [x] **📁 Dataset_Contoh/**
      - [x] data_intensitas_cahaya.csv
      - [x] data_osilator.csv
      - [x] data_suhu_harian.csv
    - [x] **📁 Python/**
      - [x] 01_baca_csv.py
      - [x] 02_baca_excel.py
      - [x] 03_baca_json.py
      - [x] 04_simpan_hasil_simulasi.py
      - [x] 05_logging_eksperimen.py
- [x] **📁 04_Proyek_Aplikasi/**
  - [x] **📁 01_Simulasi_Tata_Surya/**
    - [x] simulasi_tata_surya.py
    - [x] visualisasi_orbit.py
    - [x] **📁 hasil/**
  - [x] **📁 02_Distribusi_Temperatur_Pelat_Logam/**
    - [x] heat_equation_2d.py
    - [x] visualisasi_heatmap.py
    - [x] **📁 hasil/**
  - [x] **📁 03_Model_Ising_2D/**
    - [x] analisis_magnetisasi.py
    - [x] model_ising_2d.py
    - [x] **📁 hasil/**
  - [x] **📁 04_Simulasi_Gelombang_1D_2D/**
    - [x] animasi_gelombang.py
    - [x] gelombang_1d.py
    - [x] gelombang_2d.py
    - [x] **📁 hasil/**
  - [x] **📁 05_Model_Penyebaran_Polutan/**
    - [x] advection_diffusion_pollutant.py
    - [x] visualisasi_peta_polutan.py
    - [x] **📁 hasil/**
  - [x] **📁 06_Optimisasi_Panel_Surya/**
    - [x] model_radiasi_matahari.py
    - [x] optimisasi_sudut_panel.py
    - [x] **📁 hasil/**
  - [x] **📁 07_Simulasi_Pendulum_Ganda/**
    - [x] animasi_pendulum.py
    - [x] pendulum_ganda.py
    - [x] **📁 hasil/**
- [x] **📁 05_Topik_Advanced/**
  - [x] **📁 01_Finite_Difference_Method/**
    - [x] **📁 Python/**
      - [x] fdm_laplace_2d.py
      - [x] fdm_panas_1d.py
      - [x] fdm_wave_1d.py
  - [x] **📁 02_Finite_Element_Method/**
    - [x] **📁 Python/**
      - [x] fem_1d_poisson.py
      - [x] fem_beam_sederhana.py
  - [x] **📁 03_Finite_Volume_Method/**
    - [x] **📁 Python/**
      - [x] fvm_advection_1d.py
      - [x] fvm_diffusion_1d.py
  - [x] **📁 04_Lattice_Boltzmann_Method/**
    - [x] **📁 Python/**
      - [x] lbm_cavity_flow_2d.py
  - [x] **📁 05_Molecular_Dynamics/**
    - [x] **📁 Python/**
      - [x] lennard_jones.py
      - [x] molecular_dynamics_2d.py
  - [x] **📁 06_FDTD_Elektromagnetik/**
    - [x] **📁 Python/**
      - [x] fdtd_1d.py
      - [x] fdtd_2d.py
  - [x] **📁 07_Machine_Learning_for_Physics/**
    - [x] **📁 Python/**
      - [x] neural_network_osilator.py
      - [x] physics_informed_neural_network_pinn.py
      - [x] regresi_data_fisika.py
- [x] **📁 06_Notebooks/**
  - [x] 01_demo_metode_numerik.ipynb
  - [x] 02_demo_osilator_harmonik.ipynb
  - [x] 03_demo_persamaan_panas.ipynb
  - [x] 04_demo_model_ising.ipynb
  - [x] 05_demo_visualisasi_fisika.ipynb
- [x] **📁 07_Dataset/**
  - [x] data_intensitas_cahaya.csv
  - [x] data_osilator.csv
  - [x] data_panel_surya.csv
  - [x] data_suhu_harian.csv
- [x] **📁 08_Dokumentasi/**
  - [x] daftar_aplikasi_fisika.md
  - [x] daftar_metode.md
  - [x] panduan_penamaan_file.md
  - [x] referensi_buku_dan_paper.md
  - [x] roadmap.md
