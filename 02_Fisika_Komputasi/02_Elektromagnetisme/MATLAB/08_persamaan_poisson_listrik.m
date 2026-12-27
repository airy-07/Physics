function V = persamaan_poisson_listrik(rho, h)
    % PERSAMAAN_POISSON_LISTRIK Laplacian(V) = -rho/eps0, V = 0 di tepi.
    %
    % Sintaks:
    %   persamaan_poisson_listrik()          -> menjalankan contoh
    %   V = persamaan_poisson_listrik(rho, h) -> rho n x n di titik dalam (C/m^3)
    EPS0 = 8.8541878128e-12;
    if nargin == 0
        fprintf('=== PERSAMAAN POISSON LISTRIK ===\n');
        for n = [15 31 63]
            h = 1 / (n + 1);
            [X, Y] = ndgrid((1:n) * h);
            eksak = sin(pi * X) .* sin(pi * Y);
            V1 = persamaan_poisson_listrik(2 * pi^2 * EPS0 * eksak, h);
            fprintf('kisi %2d x %2d: galat maksimum = %.3e V\n', n, n, max(abs(V1(:) - eksak(:))));
        end
        figure;
        contourf(X, Y, V1, 20); colorbar; axis equal tight; title('Potensial (V)');
        return;
    end
    n = size(rho, 1);
    e = ones(n, 1);
    T = spdiags([e -2*e e], -1:1, n, n) / h^2;
    A = kron(speye(n), T) + kron(T, speye(n));
    V = reshape(A \ (-rho(:) / EPS0), n, n);
end
