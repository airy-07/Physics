function [t, y] = metode_euler(f, t0, y0, t_akhir, n)
    % METODE_EULER Menyelesaikan y' = f(t, y) dengan Euler maju, galat O(h).
    %
    % Sintaks:
    %   metode_euler()                                -> menjalankan contoh
    %   [t, y] = metode_euler(f, t0, y0, t_akhir, n)  -> y(i,:) = keadaan pada t(i)
    if nargin == 0
        fprintf('=== METODE EULER: peluruhan N'' = -N, N(0) = 1 ===\n');
        for n = [10 20 40 80 160]
            [t1, N] = metode_euler(@(t, y) -y, 0, 1, 5, n);
            fprintf('n = %3d  galat maksimum = %.4e\n', n, max(abs(N - exp(-t1))));
        end
        [t1, N] = metode_euler(@(t, y) -y, 0, 1, 5, 15);
        figure;
        plot(t1, N, 'bo--', linspace(0, 5), exp(-linspace(0, 5)), 'k-');
        legend('Euler', 'Eksak'); xlabel('t (s)'); ylabel('N/N_0'); grid on;
        return;
    end
    h = (t_akhir - t0) / n;
    t = linspace(t0, t_akhir, n + 1)';
    y = zeros(n + 1, length(y0));
    y(1, :) = y0(:)';
    for i = 1:n
        k = f(t(i), y(i, :)');
        y(i + 1, :) = y(i, :) + h * k(:)';
    end
end
