function [u, k] = persamaan_laplace(u, tol, omega)
    % PERSAMAAN_LAPLACE Menyelesaikan u_xx + u_yy = 0 dengan SOR; tepi u = syarat batas.
    %
    % Sintaks:
    %   persamaan_laplace()                    -> menjalankan contoh
    %   [u, k] = persamaan_laplace(u, tol, omega)
    if nargin == 0
        fprintf('=== PERSAMAAN LAPLACE: pelat, satu tepi 100 C ===\n');
        n = 31;
        u0 = zeros(n);
        u0(:, end) = 100;
        [hasil, iter] = persamaan_laplace(u0, 1e-6);
        fprintf('Konvergen dalam %d iterasi, suhu pusat = %.4f C (eksak 25)\n', ...
                iter, hasil((n + 1) / 2, (n + 1) / 2));
        figure;
        contourf(hasil', 20);
        colorbar; axis equal tight; xlabel('i'); ylabel('j'); title('Suhu (C)');
        return;
    end
    if nargin < 2, tol = 1e-8; end
    [nx, ny] = size(u);
    if nargin < 3, omega = 2 / (1 + sin(pi / (max(nx, ny) - 1))); end
    for k = 1:50000
        maks = 0;
        for i = 2:nx-1
            for j = 2:ny-1
                residu = (u(i+1, j) + u(i-1, j) + u(i, j+1) + u(i, j-1)) / 4 - u(i, j);
                u(i, j) = u(i, j) + omega * residu;
                maks = max(maks, abs(residu));
            end
        end
        if maks < tol
            return;
        end
    end
    error('SOR tidak konvergen.');
end
