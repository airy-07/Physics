function plot_dasar()
    % PLOT_DASAR Plot garis, galat, histogram, dan skala log dalam satu gambar.
    fprintf('=== PLOT DASAR ===\n');
    t = linspace(0, 10, 200);
    figure;
    subplot(2, 2, 1);
    plot(t, cos(t), 'b-', t, exp(-0.2 * t) .* cos(t), 'r--', 'LineWidth', 1.5);
    xlabel('t (s)'); ylabel('x (m)'); title('Osilator'); legend('Ideal', 'Teredam'); grid on;

    subplot(2, 2, 2);
    x = 1:6;
    errorbar(x, 2 * x + 0.3 * sin(5 * x), 0.5 * ones(1, 6), 'o');
    xlabel('x'); ylabel('y'); title('Data dengan galat'); grid on;

    subplot(2, 2, 3);
    hist(randn(1, 5000), 30);
    xlabel('Nilai'); ylabel('Jumlah'); title('Histogram');

    subplot(2, 2, 4);
    a = [0.387 0.723 1 1.524 5.203 9.537];      % jarak planet (AU)
    loglog(a, a.^1.5, 'o-');
    xlabel('a (AU)'); ylabel('T (tahun)'); title('Hukum III Kepler'); grid on;
    fprintf('Empat plot dibuat. Simpan dengan: print(''plot_dasar.png'', ''-dpng'')\n');
end
