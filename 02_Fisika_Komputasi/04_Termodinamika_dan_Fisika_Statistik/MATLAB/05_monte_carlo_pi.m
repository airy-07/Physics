function [p, galat] = monte_carlo_pi(N)
    % MONTE_CARLO_PI Menaksir pi dari peluang titik acak jatuh di seperempat lingkaran.
    %
    % Sintaks:
    %   monte_carlo_pi()              -> menjalankan contoh
    %   [p, galat] = monte_carlo_pi(N) -> galat = galat baku statistik
    if nargin == 0
        fprintf('=== MONTE CARLO PI ===\n');
        rand('seed', 42);
        for N = 10.^(2:6)
            [p1, s] = monte_carlo_pi(N);
            fprintf('N = %8d: pi = %.5f +/- %.5f (galat nyata %.5f)\n', N, p1, s, abs(p1 - pi));
        end
        return;
    end
    f = mean(rand(N, 1).^2 + rand(N, 1).^2 <= 1);
    p = 4 * f;
    galat = 4 * sqrt(f * (1 - f) / N);
end
