# Daftar Metode

Metode numerik dan teknik komputasi yang tersedia di repositori ini. Teori setiap topik ada di README foldernya.

## Metode numerik

### [Sistem Persamaan Linier (SPL)](../01_Metode_Numerik/01_Sistem_Persamaan_Linier/README.md)

| Topik | Python | MATLAB/Octave | Excel |
| :--- | :---: | :---: | :---: |
| Eliminasi Gauss dengan pivot parsial | [lihat](../01_Metode_Numerik/01_Sistem_Persamaan_Linier/Python/01_eliminasi_gauss.py) | [lihat](../01_Metode_Numerik/01_Sistem_Persamaan_Linier/MATLAB/01_eliminasi_gauss.m) | - |
| Eliminasi Gauss-Jordan untuk Sistem Persamaan Linier (SPL) Ax = b | [lihat](../01_Metode_Numerik/01_Sistem_Persamaan_Linier/Python/02_eliminasi_gauss_jordan.py) | [lihat](../01_Metode_Numerik/01_Sistem_Persamaan_Linier/MATLAB/02_eliminasi_gauss_jordan.m) | - |
| Dekomposisi LU dengan partial pivoting: PA = LU | [lihat](../01_Metode_Numerik/01_Sistem_Persamaan_Linier/Python/03_dekomposisi_lu.py) | [lihat](../01_Metode_Numerik/01_Sistem_Persamaan_Linier/MATLAB/03_dekomposisi_lu.m) | - |
| Dekomposisi Cholesky: A = L L^T untuk matriks simetris positif definit (SPD) | [lihat](../01_Metode_Numerik/01_Sistem_Persamaan_Linier/Python/04_dekomposisi_cholesky.py) | - | - |
| Iterasi Jacobi untuk SPL Ax = b | [lihat](../01_Metode_Numerik/01_Sistem_Persamaan_Linier/Python/05_iterasi_jacobi.py) | [lihat](../01_Metode_Numerik/01_Sistem_Persamaan_Linier/MATLAB/05_iterasi_jacobi.m) | [lihat](../01_Metode_Numerik/01_Sistem_Persamaan_Linier/Excel/05_iterasi_jacobi.xlsx) |
| Iterasi Gauss-Seidel untuk SPL Ax = b | [lihat](../01_Metode_Numerik/01_Sistem_Persamaan_Linier/Python/06_iterasi_gauss_seidel.py) | [lihat](../01_Metode_Numerik/01_Sistem_Persamaan_Linier/MATLAB/06_iterasi_gauss_seidel.m) | [lihat](../01_Metode_Numerik/01_Sistem_Persamaan_Linier/Excel/06_iterasi_gauss_seidel.xlsx) |
| Successive Over-Relaxation (SOR) untuk SPL Ax = b | [lihat](../01_Metode_Numerik/01_Sistem_Persamaan_Linier/Python/07_sor.py) | - | - |
| Conjugate Gradient (CG) untuk SPL dengan A simetris positif definit | [lihat](../01_Metode_Numerik/01_Sistem_Persamaan_Linier/Python/08_conjugate_gradient.py) | - | - |
| GMRES (Generalized Minimal Residual) untuk SPL umum, termasuk nonsimetris | [lihat](../01_Metode_Numerik/01_Sistem_Persamaan_Linier/Python/09_gmres.py) | - | - |
| BiConjugate Gradient (BiCG) untuk SPL nonsimetris | [lihat](../01_Metode_Numerik/01_Sistem_Persamaan_Linier/Python/10_biconjugate_gradient.py) | - | - |
| Dekomposisi QR: A = QR, Q ortogonal (Q^T Q = I) dan R segitiga atas | [lihat](../01_Metode_Numerik/01_Sistem_Persamaan_Linier/Python/11_dekomposisi_qr.py) | - | - |
| Pseudoinverse Moore-Penrose lewat Singular Value Decomposition (SVD) | [lihat](../01_Metode_Numerik/01_Sistem_Persamaan_Linier/Python/12_pseudoinverse_svd.py) | - | - |

### [Pencarian Akar](../01_Metode_Numerik/02_Pencarian_Akar/README.md)

| Topik | Python | MATLAB/Octave | Excel |
| :--- | :---: | :---: | :---: |
| Metode Bisection (Bagi Dua) untuk mencari akar f(x) = 0 | [lihat](../01_Metode_Numerik/02_Pencarian_Akar/Python/01_metode_bisection.py) | [lihat](../01_Metode_Numerik/02_Pencarian_Akar/MATLAB/01_metode_bisection.m) | [lihat](../01_Metode_Numerik/02_Pencarian_Akar/Excel/01_metode_bisection.xlsx) |
| Metode Regula Falsi (Posisi Palsu) untuk mencari akar f(x) = 0 | [lihat](../01_Metode_Numerik/02_Pencarian_Akar/Python/02_metode_regula_falsi.py) | - | - |
| Metode Newton-Raphson untuk mencari akar f(x) = 0 | [lihat](../01_Metode_Numerik/02_Pencarian_Akar/Python/03_metode_newton_raphson.py) | [lihat](../01_Metode_Numerik/02_Pencarian_Akar/MATLAB/03_metode_newton_raphson.m) | [lihat](../01_Metode_Numerik/02_Pencarian_Akar/Excel/03_metode_newton_raphson.xlsx) |
| Metode Secant (Tali Busur) untuk mencari akar f(x) = 0 | [lihat](../01_Metode_Numerik/02_Pencarian_Akar/Python/04_metode_secant.py) | - | - |
| Iterasi Titik Tetap: menyelesaikan x = g(x) dengan x_(n+1) = g(x_n) | [lihat](../01_Metode_Numerik/02_Pencarian_Akar/Python/05_iterasi_titik_tetap.py) | - | - |
| Mencari SEMUA akar polinomial (real maupun kompleks) dengan metode Durand-Kerner | [lihat](../01_Metode_Numerik/02_Pencarian_Akar/Python/06_akar_polinomial.py) | - | - |

### [Interpolasi dan Aproksimasi](../01_Metode_Numerik/03_Interpolasi_dan_Aproksimasi/README.md)

| Topik | Python | MATLAB/Octave | Excel |
| :--- | :---: | :---: | :---: |
| Interpolasi Linier sepotong-sepotong | [lihat](../01_Metode_Numerik/03_Interpolasi_dan_Aproksimasi/Python/01_interpolasi_linier.py) | - | - |
| Interpolasi Polinomial dengan matriks Vandermonde, dan fenomena Runge | [lihat](../01_Metode_Numerik/03_Interpolasi_dan_Aproksimasi/Python/02_interpolasi_polinomial.py) | - | - |
| Interpolasi Lagrange | [lihat](../01_Metode_Numerik/03_Interpolasi_dan_Aproksimasi/Python/03_interpolasi_lagrange.py) | [lihat](../01_Metode_Numerik/03_Interpolasi_dan_Aproksimasi/MATLAB/03_interpolasi_lagrange.m) | - |
| Interpolasi Newton dengan Beda Terbagi (Divided Difference) | [lihat](../01_Metode_Numerik/03_Interpolasi_dan_Aproksimasi/Python/04_newton_divided_difference.py) | - | - |
| Spline Kubik Natural | [lihat](../01_Metode_Numerik/03_Interpolasi_dan_Aproksimasi/Python/05_spline_kubik.py) | - | - |
| Metode Kuadrat Terkecil (Least Squares) linier | [lihat](../01_Metode_Numerik/03_Interpolasi_dan_Aproksimasi/Python/06_least_square.py) | [lihat](../01_Metode_Numerik/03_Interpolasi_dan_Aproksimasi/MATLAB/06_least_square.m) | [lihat](../01_Metode_Numerik/03_Interpolasi_dan_Aproksimasi/Excel/06_least_square.xlsx) |
| Pencocokan Kurva Nonlinier dengan algoritma Levenberg-Marquardt (LM) | [lihat](../01_Metode_Numerik/03_Interpolasi_dan_Aproksimasi/Python/07_curve_fitting.py) | - | - |

### [Diferensiasi Numerik](../01_Metode_Numerik/04_Diferensiasi_Numerik/README.md)

| Topik | Python | MATLAB/Octave | Excel |
| :--- | :---: | :---: | :---: |
| Beda Maju (Forward Difference) untuk turunan pertama | [lihat](../01_Metode_Numerik/04_Diferensiasi_Numerik/Python/01_forward_difference.py) | - | - |
| Beda Mundur (Backward Difference) untuk turunan pertama | [lihat](../01_Metode_Numerik/04_Diferensiasi_Numerik/Python/02_backward_difference.py) | - | - |
| Beda Pusat (Central Difference) untuk turunan pertama | [lihat](../01_Metode_Numerik/04_Diferensiasi_Numerik/Python/03_central_difference.py) | [lihat](../01_Metode_Numerik/04_Diferensiasi_Numerik/MATLAB/03_central_difference.m) | - |
| Turunan Kedua dengan beda pusat | [lihat](../01_Metode_Numerik/04_Diferensiasi_Numerik/Python/04_second_derivative.py) | - | - |
| Ekstrapolasi Richardson | [lihat](../01_Metode_Numerik/04_Diferensiasi_Numerik/Python/05_richardson_extrapolation.py) | - | - |

### [Integrasi Numerik](../01_Metode_Numerik/05_Integrasi_Numerik/README.md)

| Topik | Python | MATLAB/Octave | Excel |
| :--- | :---: | :---: | :---: |
| Aturan Trapesium Komposit | [lihat](../01_Metode_Numerik/05_Integrasi_Numerik/Python/01_aturan_trapesium.py) | [lihat](../01_Metode_Numerik/05_Integrasi_Numerik/MATLAB/01_aturan_trapesium.m) | [lihat](../01_Metode_Numerik/05_Integrasi_Numerik/Excel/01_aturan_trapesium.xlsx) |
| Aturan Simpson 1/3 Komposit | [lihat](../01_Metode_Numerik/05_Integrasi_Numerik/Python/02_aturan_simpson_1_3.py) | [lihat](../01_Metode_Numerik/05_Integrasi_Numerik/MATLAB/02_aturan_simpson_1_3.m) | [lihat](../01_Metode_Numerik/05_Integrasi_Numerik/Excel/02_aturan_simpson_1_3.xlsx) |
| Aturan Simpson 3/8 Komposit | [lihat](../01_Metode_Numerik/05_Integrasi_Numerik/Python/03_aturan_simpson_3_8.py) | - | - |
| Aturan Boole Komposit | [lihat](../01_Metode_Numerik/05_Integrasi_Numerik/Python/04_aturan_boole.py) | - | - |
| Integrasi Romberg: aturan trapesium + ekstrapolasi Richardson | [lihat](../01_Metode_Numerik/05_Integrasi_Numerik/Python/05_integrasi_romberg.py) | - | - |
| Kuadratur Gauss-Legendre | [lihat](../01_Metode_Numerik/05_Integrasi_Numerik/Python/06_kuadratur_gauss_legendre.py) | - | - |
| Integrasi Monte Carlo | [lihat](../01_Metode_Numerik/05_Integrasi_Numerik/Python/07_integrasi_monte_carlo.py) | - | - |
| Simpson Adaptif | [lihat](../01_Metode_Numerik/05_Integrasi_Numerik/Python/08_adaptive_simpson.py) | - | - |
| Kuadratur Gauss-Laguerre untuk integral setengah tak hingga | [lihat](../01_Metode_Numerik/05_Integrasi_Numerik/Python/09_gauss_laguerre.py) | - | - |
| Kuadratur Gauss-Hermite untuk integral dengan bobot Gauss | [lihat](../01_Metode_Numerik/05_Integrasi_Numerik/Python/10_gauss_hermite.py) | - | - |

### [Persamaan Diferensial Biasa (ODE)](../01_Metode_Numerik/06_Persamaan_Diferensial_Biasa_ODE/README.md)

| Topik | Python | MATLAB/Octave | Excel |
| :--- | :---: | :---: | :---: |
| Metode Euler untuk masalah nilai awal y' = f(t, y), y(t0) = y0 | [lihat](../01_Metode_Numerik/06_Persamaan_Diferensial_Biasa_ODE/Python/01_metode_euler.py) | [lihat](../01_Metode_Numerik/06_Persamaan_Diferensial_Biasa_ODE/MATLAB/01_metode_euler.m) | [lihat](../01_Metode_Numerik/06_Persamaan_Diferensial_Biasa_ODE/Excel/01_metode_euler.xlsx) |
| Metode Heun (Euler yang diperbaiki) untuk y' = f(t, y) | [lihat](../01_Metode_Numerik/06_Persamaan_Diferensial_Biasa_ODE/Python/02_metode_heun.py) | - | - |
| Metode Titik Tengah (Midpoint) untuk y' = f(t, y) | [lihat](../01_Metode_Numerik/06_Persamaan_Diferensial_Biasa_ODE/Python/03_metode_midpoint.py) | - | - |
| Keluarga Metode Runge-Kutta Orde 2 (RK2) | [lihat](../01_Metode_Numerik/06_Persamaan_Diferensial_Biasa_ODE/Python/04_runge_kutta_2.py) | - | - |
| Metode Runge-Kutta Orde 4 (RK4) klasik untuk y' = f(t, y) | [lihat](../01_Metode_Numerik/06_Persamaan_Diferensial_Biasa_ODE/Python/05_runge_kutta_4.py) | [lihat](../01_Metode_Numerik/06_Persamaan_Diferensial_Biasa_ODE/MATLAB/05_runge_kutta_4.m) | - |
| Runge-Kutta Adaptif RK45 (Dormand-Prince) | [lihat](../01_Metode_Numerik/06_Persamaan_Diferensial_Biasa_ODE/Python/06_adaptive_rk45.py) | - | - |
| Metode Prediktor-Korektor Adams-Bashforth-Moulton orde 4 (multistep) | [lihat](../01_Metode_Numerik/06_Persamaan_Diferensial_Biasa_ODE/Python/07_predictor_corrector.py) | - | - |
| Sistem ODE dan ODE Orde Tinggi | [lihat](../01_Metode_Numerik/06_Persamaan_Diferensial_Biasa_ODE/Python/08_sistem_ode.py) | - | - |

### [Persamaan Diferensial Parsial (PDE)](../01_Metode_Numerik/07_Persamaan_Diferensial_Parsial_PDE/README.md)

| Topik | Python | MATLAB/Octave | Excel |
| :--- | :---: | :---: | :---: |
| Persamaan Panas 1D: u_t = alpha u_xx | [lihat](../01_Metode_Numerik/07_Persamaan_Diferensial_Parsial_PDE/Python/01_persamaan_panas_1d.py) | [lihat](../01_Metode_Numerik/07_Persamaan_Diferensial_Parsial_PDE/MATLAB/01_persamaan_panas_1d.m) | - |
| Persamaan Panas 2D: u_t = alpha (u_xx + u_yy) | [lihat](../01_Metode_Numerik/07_Persamaan_Diferensial_Parsial_PDE/Python/02_persamaan_panas_2d.py) | - | - |
| Persamaan Gelombang 1D: u_tt = c^2 u_xx | [lihat](../01_Metode_Numerik/07_Persamaan_Diferensial_Parsial_PDE/Python/03_persamaan_gelombang_1d.py) | - | - |
| Persamaan Gelombang 2D: u_tt = c^2 (u_xx + u_yy) pada membran dengan tepi terikat | [lihat](../01_Metode_Numerik/07_Persamaan_Diferensial_Parsial_PDE/Python/04_persamaan_gelombang_2d.py) | - | - |
| Persamaan Laplace 2D: u_xx + u_yy = 0 (keadaan tunak panas, potensial listrik) | [lihat](../01_Metode_Numerik/07_Persamaan_Diferensial_Parsial_PDE/Python/05_persamaan_laplace.py) | [lihat](../01_Metode_Numerik/07_Persamaan_Diferensial_Parsial_PDE/MATLAB/05_persamaan_laplace.m) | - |
| Persamaan Poisson 2D: u_xx + u_yy = f(x, y) dengan u = 0 di tepi | [lihat](../01_Metode_Numerik/07_Persamaan_Diferensial_Parsial_PDE/Python/06_persamaan_poisson.py) | - | - |
| Persamaan Difusi dengan Syarat Batas Neumann: c_t = D c_xx, c_x = 0 di dinding | [lihat](../01_Metode_Numerik/07_Persamaan_Diferensial_Parsial_PDE/Python/07_diffusion_equation.py) | - | - |
| Persamaan Adveksi-Difusi 1D: c_t + v c_x = D c_xx dengan batas periodik | [lihat](../01_Metode_Numerik/07_Persamaan_Diferensial_Parsial_PDE/Python/08_advection_diffusion.py) | - | - |

### [Optimisasi Numerik](../01_Metode_Numerik/08_Optimisasi_Numerik/README.md)

| Topik | Python | MATLAB/Octave | Excel |
| :--- | :---: | :---: | :---: |
| Gradient Descent dengan pencarian garis Armijo | [lihat](../01_Metode_Numerik/08_Optimisasi_Numerik/Python/01_gradient_descent.py) | [lihat](../01_Metode_Numerik/08_Optimisasi_Numerik/MATLAB/01_gradient_descent.m) | - |
| Metode Newton untuk Optimisasi | [lihat](../01_Metode_Numerik/08_Optimisasi_Numerik/Python/02_newton_optimization.py) | - | - |
| Conjugate Gradient Nonlinier (Polak-Ribiere+) | [lihat](../01_Metode_Numerik/08_Optimisasi_Numerik/Python/03_conjugate_gradient_optimization.py) | - | - |
| Pencarian Rasio Emas (Golden Section Search) untuk minimum fungsi satu variabel | [lihat](../01_Metode_Numerik/08_Optimisasi_Numerik/Python/04_golden_section_search.py) | - | - |
| Simulated Annealing (Pendinginan Tersimulasi) untuk optimisasi global | [lihat](../01_Metode_Numerik/08_Optimisasi_Numerik/Python/05_simulated_annealing.py) | - | - |
| Algoritma Genetika (kode bilangan real) | [lihat](../01_Metode_Numerik/08_Optimisasi_Numerik/Python/06_genetic_algorithm.py) | - | - |

## Scientific computing

### [Visualisasi Data](../03_Scientific_Computing/01_Visualisasi_Data/README.md)

| Topik | Python | MATLAB/Octave | Excel |
| :--- | :---: | :---: | :---: |
| Plot Dasar dengan Matplotlib | [lihat](../03_Scientific_Computing/01_Visualisasi_Data/Python/01_plot_dasar.py) | [lihat](../03_Scientific_Computing/01_Visualisasi_Data/MATLAB/01_plot_dasar.m) | - |
| Menyusun Banyak Plot: subplots, sumbu bersama, GridSpec, dan sumbu kembar | [lihat](../03_Scientific_Computing/01_Visualisasi_Data/Python/02_subplot.py) | - | - |
| Plot 3D: permukaan, kontur, dan lintasan | [lihat](../03_Scientific_Computing/01_Visualisasi_Data/Python/03_plot_3d.py) | [lihat](../03_Scientific_Computing/01_Visualisasi_Data/MATLAB/03_plot_3d.m) | - |
| Peta Warna (Heatmap) 2D | [lihat](../03_Scientific_Computing/01_Visualisasi_Data/Python/04_heatmap_2d.py) | - | - |
| Plot Kontur, garis medan, dan medan vektor | [lihat](../03_Scientific_Computing/01_Visualisasi_Data/Python/05_contour_plot.py) | - | - |
| Animasi Pendulum Sederhana dengan FuncAnimation | [lihat](../03_Scientific_Computing/01_Visualisasi_Data/Python/06_animasi_pendulum.py) | - | - |
| Animasi Orbit Planet bagian dalam tata surya | [lihat](../03_Scientific_Computing/01_Visualisasi_Data/Python/07_animasi_orbit.py) | - | - |
| Animasi Gelombang: gelombang berjalan, gelombang berdiri, dan layangan | [lihat](../03_Scientific_Computing/01_Visualisasi_Data/Python/08_animasi_gelombang.py) | - | - |

### [Data Fitting dan Regresi](../03_Scientific_Computing/02_Data_Fitting_dan_Regresi/README.md)

| Topik | Python | MATLAB/Octave | Excel |
| :--- | :---: | :---: | :---: |
| Regresi Linier y = m x + c beserta ketidakpastiannya | [lihat](../03_Scientific_Computing/02_Data_Fitting_dan_Regresi/Python/01_regresi_linier.py) | - | [lihat](../03_Scientific_Computing/02_Data_Fitting_dan_Regresi/Excel/01_regresi_linier.xlsx) |
| Regresi Polinomial dan pemilihan derajat | [lihat](../03_Scientific_Computing/02_Data_Fitting_dan_Regresi/Python/02_regresi_polinomial.py) | - | - |
| Pencocokan Eksponensial N = N0 exp(-lambda t) | [lihat](../03_Scientific_Computing/02_Data_Fitting_dan_Regresi/Python/03_exponential_fit.py) | - | - |
| Pencocokan Puncak Gauss dengan algoritma Gauss-Newton/Levenberg-Marquardt | [lihat](../03_Scientific_Computing/02_Data_Fitting_dan_Regresi/Python/04_gaussian_fit.py) | - | - |
| Pencocokan Kurva Nonlinier dengan scipy.optimize.curve_fit | [lihat](../03_Scientific_Computing/02_Data_Fitting_dan_Regresi/Python/05_curve_fit_scipy.py) | - | - |
| Pencocokan Chi-Kuadrat untuk garis lurus dengan galat berbeda-beda | [lihat](../03_Scientific_Computing/02_Data_Fitting_dan_Regresi/Python/06_chi_square_fit.py) | - | [lihat](../03_Scientific_Computing/02_Data_Fitting_dan_Regresi/Excel/06_chi_square_fit.xlsx) |
| Alur Lengkap Analisis Data Praktikum: mengukur g dengan bandul | [lihat](../03_Scientific_Computing/02_Data_Fitting_dan_Regresi/Python/07_fitting_data_eksperimen.py) | - | - |

### [Analisis Error](../03_Scientific_Computing/03_Analisis_Error/README.md)

| Topik | Python | MATLAB/Octave | Excel |
| :--- | :---: | :---: | :---: |
| Galat Absolut dan Relatif, serta sumber galat numerik | [lihat](../03_Scientific_Computing/03_Analisis_Error/Python/01_error_absolut_relatif.py) | - | - |
| Perambatan Galat (Propagasi Error) | [lihat](../03_Scientific_Computing/03_Analisis_Error/Python/02_propagasi_error.py) | - | [lihat](../03_Scientific_Computing/03_Analisis_Error/Excel/02_propagasi_error.xlsx) |
| Simpangan Baku (Standard Deviation) | [lihat](../03_Scientific_Computing/03_Analisis_Error/Python/03_standard_deviation.py) | - | - |
| Galat Baku Rata-rata (Standard Error) | [lihat](../03_Scientific_Computing/03_Analisis_Error/Python/04_standard_error.py) | - | - |
| Uji Chi-Kuadrat kesesuaian (goodness of fit) | [lihat](../03_Scientific_Computing/03_Analisis_Error/Python/05_chi_square.py) | - | - |
| Menampilkan Ketidakpastian: batang galat, pita kepercayaan, dan penulisan hasil | [lihat](../03_Scientific_Computing/03_Analisis_Error/Python/06_uncertainty_plot.py) | - | - |

### [Komputasi Paralel dan Percepatan Kode](../03_Scientific_Computing/04_Komputasi_Paralel/README.md)

| Topik | Python | MATLAB/Octave | Excel |
| :--- | :---: | :---: | :---: |
| Dasar Multiprocessing | [lihat](../03_Scientific_Computing/04_Komputasi_Paralel/Python/01_multiprocessing_dasar.py) | - | - |
| Monte Carlo Paralel | [lihat](../03_Scientific_Computing/04_Komputasi_Paralel/Python/02_parallel_monte_carlo.py) | - | - |
| Percepatan dengan Numba | [lihat](../03_Scientific_Computing/04_Komputasi_Paralel/Python/03_numba_acceleration.py) | - | - |
| Vektorisasi NumPy | [lihat](../03_Scientific_Computing/04_Komputasi_Paralel/Python/04_vectorization_numpy.py) | - | - |
| Komputasi GPU dengan CuPy | [lihat](../03_Scientific_Computing/04_Komputasi_Paralel/Python/05_gpu_cupy.py) | - | - |
| Mengukur Kecepatan Program (Benchmark) | [lihat](../03_Scientific_Computing/04_Komputasi_Paralel/Python/06_benchmark_runtime.py) | - | - |
| Contoh parfor: menaksir pi dengan beberapa tugas mandiri | - | [lihat](../03_Scientific_Computing/04_Komputasi_Paralel/MATLAB/01_parallel_loop.m) | - |

### [Manajemen Data Ilmiah](../03_Scientific_Computing/05_Manajemen_Data_Ilmiah/README.md)

| Topik | Python | MATLAB/Octave | Excel |
| :--- | :---: | :---: | :---: |
| Membaca Data CSV | [lihat](../03_Scientific_Computing/05_Manajemen_Data_Ilmiah/Python/01_baca_csv.py) | - | - |
| Membaca dan Menulis Excel dengan pandas dan openpyxl | [lihat](../03_Scientific_Computing/05_Manajemen_Data_Ilmiah/Python/02_baca_excel.py) | - | - |
| Membaca dan Menulis JSON | [lihat](../03_Scientific_Computing/05_Manajemen_Data_Ilmiah/Python/03_baca_json.py) | - | - |
| Menyimpan Hasil Simulasi agar dapat diulang | [lihat](../03_Scientific_Computing/05_Manajemen_Data_Ilmiah/Python/04_simpan_hasil_simulasi.py) | - | - |
| Mencatat Eksperimen dengan modul logging | [lihat](../03_Scientific_Computing/05_Manajemen_Data_Ilmiah/Python/05_logging_eksperimen.py) | - | - |

## Topik lanjut

### [Metode Beda Hingga (FDM)](../05_Topik_Advanced/01_Finite_Difference_Method/README.md)

| Topik | Python | MATLAB/Octave | Excel |
| :--- | :---: | :---: | :---: |
| FDM: persamaan Laplace dan Poisson 2D dengan matriks renggang | [lihat](../05_Topik_Advanced/01_Finite_Difference_Method/Python/fdm_laplace_2d.py) | - | - |
| FDM: persamaan panas 1D dengan skema theta | [lihat](../05_Topik_Advanced/01_Finite_Difference_Method/Python/fdm_panas_1d.py) | - | - |
| FDM: persamaan gelombang 1D dan dispersi numerik | [lihat](../05_Topik_Advanced/01_Finite_Difference_Method/Python/fdm_wave_1d.py) | - | - |

### [Metode Elemen Hingga (FEM)](../05_Topik_Advanced/02_Finite_Element_Method/README.md)

| Topik | Python | MATLAB/Octave | Excel |
| :--- | :---: | :---: | :---: |
| FEM 1D: persamaan Poisson dengan elemen linier dan kuadratik | [lihat](../05_Topik_Advanced/02_Finite_Element_Method/Python/fem_1d_poisson.py) | - | - |
| FEM: Balok Euler-Bernoulli | [lihat](../05_Topik_Advanced/02_Finite_Element_Method/Python/fem_beam_sederhana.py) | - | - |

### [Metode Volume Hingga (FVM)](../05_Topik_Advanced/03_Finite_Volume_Method/README.md)

| Topik | Python | MATLAB/Octave | Excel |
| :--- | :---: | :---: | :---: |
| FVM: adveksi 1D dengan pembatas fluks (flux limiter) | [lihat](../05_Topik_Advanced/03_Finite_Volume_Method/Python/fvm_advection_1d.py) | - | - |
| FVM: difusi 1D dengan bahan berlapis | [lihat](../05_Topik_Advanced/03_Finite_Volume_Method/Python/fvm_diffusion_1d.py) | - | - |

### [Metode Lattice Boltzmann (LBM)](../05_Topik_Advanced/04_Lattice_Boltzmann_Method/README.md)

| Topik | Python | MATLAB/Octave | Excel |
| :--- | :---: | :---: | :---: |
| LBM: aliran rongga berpenutup geser (lid-driven cavity) dengan D2Q9-BGK | [lihat](../05_Topik_Advanced/04_Lattice_Boltzmann_Method/Python/lbm_cavity_flow_2d.py) | - | - |

### [Dinamika Molekul (MD)](../05_Topik_Advanced/05_Molecular_Dynamics/README.md)

| Topik | Python | MATLAB/Octave | Excel |
| :--- | :---: | :---: | :---: |
| Potensial Lennard-Jones | [lihat](../05_Topik_Advanced/05_Molecular_Dynamics/Python/lennard_jones.py) | - | - |
| Dinamika Molekul 2D: cairan Lennard-Jones dengan batas periodik | [lihat](../05_Topik_Advanced/05_Molecular_Dynamics/Python/molecular_dynamics_2d.py) | - | - |

### [FDTD Elektromagnetik](../05_Topik_Advanced/06_FDTD_Elektromagnetik/README.md)

| Topik | Python | MATLAB/Octave | Excel |
| :--- | :---: | :---: | :---: |
| FDTD 1D: perambatan pulsa elektromagnetik (algoritma Yee) | [lihat](../05_Topik_Advanced/06_FDTD_Elektromagnetik/Python/fdtd_1d.py) | - | - |
| FDTD 2D ragam TMz (Ez, Hx, Hy) dengan lapisan serap PML | [lihat](../05_Topik_Advanced/06_FDTD_Elektromagnetik/Python/fdtd_2d.py) | - | - |

### [Machine Learning untuk Fisika](../05_Topik_Advanced/07_Machine_Learning_for_Physics/README.md)

| Topik | Python | MATLAB/Octave | Excel |
| :--- | :---: | :---: | :---: |
| Jaringan Saraf dari Nol: mempelajari dinamika bandul dari data | [lihat](../05_Topik_Advanced/07_Machine_Learning_for_Physics/Python/neural_network_osilator.py) | - | - |
| Physics-Informed Neural Network (PINN) dengan NumPy | [lihat](../05_Topik_Advanced/07_Machine_Learning_for_Physics/Python/physics_informed_neural_network_pinn.py) | - | - |
| Menemukan Persamaan dari Data (regresi renggang, metode SINDy) | [lihat](../05_Topik_Advanced/07_Machine_Learning_for_Physics/Python/regresi_data_fisika.py) | - | - |

## Ringkasan ketelitian

| Metode | Orde galat |
| :--- | :---: |
| Beda maju, beda mundur | $O(h)$ |
| Beda pusat | $O(h^2)$ |
| Trapesium | $O(h^2)$ |
| Simpson 1/3 dan 3/8 | $O(h^4)$ |
| Boole | $O(h^6)$ |
| Euler | $O(h)$ |
| Heun, titik tengah, RK2 | $O(h^2)$ |
| RK4, Adams-Bashforth-Moulton 4 | $O(h^4)$ |
| FTCS dan BTCS | $O(\Delta t) + O(\Delta x^2)$ |
| Crank-Nicolson, leapfrog | $O(\Delta t^2) + O(\Delta x^2)$ |
| FEM linier, FEM kuadratik | $O(h^2)$, $O(h^3)$ |
| Monte Carlo | $O(N^{-1/2})$ |
