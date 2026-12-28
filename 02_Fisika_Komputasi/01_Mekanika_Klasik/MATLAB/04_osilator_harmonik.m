function [t, x, v] = osilator_harmonik(m, k, x0, v0, T, n)
    % OSILATOR_HARMONIK Simulasi m*x'' = -k*x dengan metode velocity Verlet.
    %
    % Sintaks:
    %   osilator_harmonik()                              -> menjalankan contoh
    %   [t, x, v] = osilator_harmonik(m, k, x0, v0, T, n)
    if nargin == 0
        fprintf('=== OSILATOR HARMONIK ===\n');
        m = 1; k = 4; A = 0.1;
        w = sqrt(k / m);
        [t, x, v] = osilator_harmonik(m, k, A, 0, 10, 1000);
        E = 0.5 * m * v.^2 + 0.5 * k * x.^2;
        fprintf('Periode teori           = %.4f s\n', 2 * pi / w);
        fprintf('Galat posisi maksimum   = %.2e m\n', max(abs(x - A * cos(w * t))));
        fprintf('Penyimpangan energi     = %.2e (relatif)\n', max(abs(E / E(1) - 1)));
        figure;
        subplot(2, 1, 1); plot(t, x); ylabel('x (m)'); grid on;
        subplot(2, 1, 2); plot(x, v); xlabel('x (m)'); ylabel('v (m/s)'); grid on;
        clear t x v;
        return;
    end
    dt = T / n;
    t = linspace(0, T, n + 1);
    x = zeros(1, n + 1); v = x;
    x(1) = x0; v(1) = v0;
    for i = 1:n
        a = -k / m * x(i);
        x(i + 1) = x(i) + v(i) * dt + 0.5 * a * dt^2;
        v(i + 1) = v(i) + 0.5 * (a - k / m * x(i + 1)) * dt;
    end
end
