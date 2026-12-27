function [x, k] = metode_newton_raphson(f, df, x0, tol, verbose)
    % METODE_NEWTON_RAPHSON Mencari akar f dengan x_baru = x - f(x)/f'(x).
    %
    % Sintaks:
    %   metode_newton_raphson()                      -> menjalankan contoh
    %   [x, k] = metode_newton_raphson(f, df, x0)    -> df = turunan f
    if nargin == 0
        fprintf('=== METODE NEWTON-RAPHSON: x^2 - 2 = 0 ===\n');
        [akar, n] = metode_newton_raphson(@(x) x^2 - 2, @(x) 2 * x, 1, 1e-12, true);
        fprintf('Akar = %.14f (%d iterasi), galat = %.2e\n', akar, n, abs(akar - sqrt(2)));
        return;
    end
    if nargin < 4, tol = 1e-12; end
    if nargin < 5, verbose = false; end
    x = x0;
    for k = 1:100
        turunan = df(x);
        if turunan == 0
            error('Turunan nol di x = %g. Coba tebakan awal lain.', x);
        end
        x_baru = x - f(x) / turunan;
        if verbose
            fprintf('%3d  x = %.14f  f(x) = %10.3e\n', k, x_baru, f(x_baru));
        end
        selesai = abs(x_baru - x) < tol * (1 + abs(x_baru));
        x = x_baru;
        if selesai
            return;
        end
    end
    error('Newton-Raphson tidak konvergen.');
end
