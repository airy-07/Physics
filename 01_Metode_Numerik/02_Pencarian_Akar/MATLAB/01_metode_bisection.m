function [c, k] = metode_bisection(f, a, b, tol, verbose)
    % METODE_BISECTION Mencari akar f pada [a, b] dengan membagi dua interval.
    %
    % Sintaks:
    %   metode_bisection()                       -> menjalankan contoh
    %   [c, k] = metode_bisection(f, a, b, tol)  -> c = akar, k = jumlah iterasi
    if nargin == 0
        f = @(x) x.^3 - x - 2;
        fprintf('=== METODE BISECTION: x^3 - x - 2 = 0 ===\n');
        [akar, n] = metode_bisection(f, 1, 2, 1e-8, true);
        fprintf('Akar = %.10f (%d iterasi), fzero = %.10f\n', akar, n, fzero(f, [1 2]));
        return;
    end
    if nargin < 4, tol = 1e-10; end
    if nargin < 5, verbose = false; end
    fa = f(a);
    fb = f(b);
    k = 0;
    if fa == 0, c = a; return; end
    if fb == 0, c = b; return; end
    if fa * fb > 0
        error('f(a) dan f(b) harus berlawanan tanda.');
    end
    for k = 1:200
        c = a + (b - a) / 2;
        fc = f(c);
        if verbose
            fprintf('%3d  a = %.9f  b = %.9f  c = %.9f  f(c) = %10.3e\n', k, a, b, c, fc);
        end
        if fc == 0 || abs(b - a) / 2 < tol
            return;
        end
        if fa * fc < 0
            b = c;
        else
            a = c;
            fa = fc;
        end
    end
    error('Belum mencapai toleransi.');
end
