function [t, y] = runge_kutta_4(f, t0, y0, t_akhir, n)
    % RUNGE_KUTTA_4 Menyelesaikan y' = f(t, y) dengan RK4, galat O(h^4).
    %
    % Sintaks:
    %   runge_kutta_4()                                -> menjalankan contoh
    %   [t, y] = runge_kutta_4(f, t0, y0, t_akhir, n)  -> y(i,:) = keadaan pada t(i)
    if nargin == 0
        fprintf('=== RK4: rangkaian RC, V'' = 10 - V, V(0) = 0 ===\n');
        lama = NaN;
        for n = [5 10 20 40 80 160]
            [t1, V] = runge_kutta_4(@(t, V) 10 - V, 0, 0, 5, n);
            galat = max(abs(V - 10 * (1 - exp(-t1))));
            fprintf('n = %3d  galat = %.3e  rasio = %.1f\n', n, galat, lama / galat);
            lama = galat;
        end
        return;
    end
    h = (t_akhir - t0) / n;
    t = linspace(t0, t_akhir, n + 1)';
    y = zeros(n + 1, length(y0));
    y(1, :) = y0(:)';
    for i = 1:n
        u = y(i, :)';
        k1 = f(t(i), u);
        k2 = f(t(i) + h/2, u + h/2 * k1);
        k3 = f(t(i) + h/2, u + h/2 * k2);
        k4 = f(t(i) + h, u + h * k3);
        y(i + 1, :) = (u + h/6 * (k1 + 2*k2 + 2*k3 + k4))';
    end
end
