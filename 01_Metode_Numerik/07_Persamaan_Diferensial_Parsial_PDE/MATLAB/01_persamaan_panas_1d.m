function u = persamaan_panas_1d(u0, alpha, dx, dt, langkah, skema)
    % PERSAMAAN_PANAS_1D u_t = alpha*u_xx dengan suhu ujung tetap.
    %
    % Sintaks:
    %   persamaan_panas_1d()  -> menjalankan contoh
    %   u = persamaan_panas_1d(u0, alpha, dx, dt, langkah, skema)
    %       skema: 'FTCS' (eksplisit), 'BTCS' (implisit), atau 'CN' (Crank-Nicolson)
    if nargin == 0
        fprintf('=== PERSAMAAN PANAS 1D ===\n');
        alpha = 1; nx = 51; T = 0.1;
        x = linspace(0, 1, nx)';
        dx = x(2) - x(1);
        awal = 100 * sin(pi * x);
        eksak = awal * exp(-alpha * pi^2 * T);
        daftar = {'FTCS', 625; 'BTCS', 625; 'CN', 625; 'CN', 25};
        for i = 1:size(daftar, 1)
            n = daftar{i, 2};
            u1 = persamaan_panas_1d(awal, alpha, dx, T / n, n, daftar{i, 1});
            fprintf('%-4s r = %5.2f  galat maksimum = %.2e\n', daftar{i, 1}, ...
                    alpha * T / n / dx^2, max(abs(u1 - eksak)));
        end
        figure;
        plot(x, awal, 'b', x, u1, 'r--', x, eksak, 'k:');
        legend('Awal', 'Crank-Nicolson', 'Eksak'); xlabel('x (m)'); ylabel('Suhu (C)'); grid on;
        return;
    end
    r = alpha * dt / dx^2;
    switch skema
        case 'FTCS', theta = 0;
        case 'BTCS', theta = 1;
        case 'CN',   theta = 0.5;
        otherwise,   error('Skema tidak dikenal: %s', skema);
    end
    if theta == 0 && r > 0.5
        error('FTCS tidak stabil: r = %.3f > 0.5.', r);
    end
    u = u0(:);
    m = length(u) - 2;
    e = ones(m, 1);
    L = spdiags([e -2*e e], -1:1, m, m);        % Laplacian diskret (tanpa 1/dx^2)
    batas = zeros(m, 1);
    batas(1) = u(1);
    batas(m) = batas(m) + u(end);
    I = speye(m);
    for n = 1:langkah
        kanan = (I + (1 - theta) * r * L) * u(2:end-1) + r * batas;
        u(2:end-1) = (I - theta * r * L) \ kanan;
    end
end
