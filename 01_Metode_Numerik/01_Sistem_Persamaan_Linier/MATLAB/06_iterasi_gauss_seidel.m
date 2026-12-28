function [x, k] = iterasi_gauss_seidel(A, b, tol, maks_iter, verbose)
    % ITERASI_GAUSS_SEIDEL Menyelesaikan A*x = b dengan iterasi Gauss-Seidel.
    %
    % Sintaks:
    %   iterasi_gauss_seidel()                -> menjalankan contoh
    %   [x, k] = iterasi_gauss_seidel(A, b)   -> k = jumlah iterasi
    if nargin == 0
        A = [10 -1 2 0; -1 11 -1 3; 2 -1 10 -1; 0 3 -1 8];
        b = [6; 25; -11; 15];
        fprintf('=== ITERASI GAUSS-SEIDEL ===\n');
        [x1, k1] = iterasi_gauss_seidel(A, b, 1e-10, 1000, true);
        fprintf('Konvergen dalam %d iterasi, ||A*x - b|| = %.2e\n', k1, norm(A * x1 - b));
        return;
    end
    if nargin < 3, tol = 1e-10; end
    if nargin < 4, maks_iter = 1000; end
    if nargin < 5, verbose = false; end
    b = b(:);
    n = length(b);
    if any(diag(A) == 0)
        error('Elemen diagonal tidak boleh nol.');
    end
    x = zeros(n, 1);
    for k = 1:maks_iter
        x_lama = x;
        for i = 1:n
            % x(1:i-1) sudah nilai baru, x(i+1:n) masih nilai lama
            x(i) = (b(i) - A(i, 1:i-1) * x(1:i-1) - A(i, i+1:n) * x(i+1:n)) / A(i, i);
        end
        galat = max(abs(x - x_lama));
        if verbose
            fprintf('%4d  x = [%s]  galat = %.3e\n', k, strtrim(sprintf('%10.6f ', x)), galat);
        end
        if galat < tol
            return;
        end
        if ~isfinite(galat) || galat > 1e100
            break;
        end
    end
    error('Gauss-Seidel tidak konvergen.');
end
