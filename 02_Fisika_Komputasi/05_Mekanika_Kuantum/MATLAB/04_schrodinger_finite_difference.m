function [E, psi] = schrodinger_finite_difference(V, x, banyak)
    % SCHRODINGER_FINITE_DIFFERENCE -1/2 psi'' + V psi = E psi (hbar = m = 1).
    %
    % Sintaks:
    %   schrodinger_finite_difference()  -> menjalankan contoh osilator harmonik
    %   [E, psi] = schrodinger_finite_difference(V, x, banyak)
    %       V: potensial di kisi seragam x; psi = 0 di luar kisi
    if nargin == 0
        fprintf('=== SCHRODINGER BEDA HINGGA: osilator harmonik ===\n');
        x = linspace(-8, 8, 801)';
        [E1, psi1] = schrodinger_finite_difference(0.5 * x.^2, x, 4);
        for n = 1:4
            fprintf('E_%d = %.6f (eksak %.1f)\n', n - 1, E1(n), n - 0.5);
        end
        figure;
        plot(x, 0.5 * x.^2, 'k'); hold on;
        for n = 1:4
            plot(x, psi1(:, n) + E1(n));
        end
        ylim([0 5]); xlabel('x'); ylabel('Energi dan \psi'); grid on; hold off;
        return;
    end
    x = x(:);
    n = length(x);
    dx = x(2) - x(1);
    H = diag(1 / dx^2 + V(:)) - diag(ones(n-1, 1), 1) / (2*dx^2) - diag(ones(n-1, 1), -1) / (2*dx^2);
    [psi, D] = eig(H);
    [E, urut] = sort(diag(D));
    E = E(1:banyak);
    psi = psi(:, urut(1:banyak)) / sqrt(dx);        % normalisasi: sum(psi.^2)*dx = 1
end
