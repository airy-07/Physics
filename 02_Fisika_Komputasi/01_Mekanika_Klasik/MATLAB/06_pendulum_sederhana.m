function T = pendulum_sederhana(theta0, L, g)
    % PENDULUM_SEDERHANA Periode eksak pendulum: T = 4 sqrt(L/g) K(sin(theta0/2)).
    %
    % Sintaks:
    %   pendulum_sederhana()                -> menjalankan contoh dan simulasi
    %   T = pendulum_sederhana(theta0, L, g) -> theta0 dalam radian
    if nargin == 0
        fprintf('=== PENDULUM SEDERHANA (L = 1 m) ===\n');
        g = 9.80665; L = 1;
        T0 = 2 * pi * sqrt(L / g);
        for derajat = [5 30 60 90 150]
            th = derajat * pi / 180;
            fprintf('sudut %3d derajat: T eksak = %.5f s, T simulasi = %.5f s, T sudut kecil = %.5f s\n', ...
                    derajat, pendulum_sederhana(th, L, g), periode_simulasi(th, L, g), T0);
        end
        return;
    end
    if nargin < 3, g = 9.80665; end
    if nargin < 2, L = 1; end
    % Integral eliptik lengkap K(k) dengan rata-rata aritmetika-geometri (AGM)
    a = 1;
    b = cos(theta0 / 2);
    while abs(a - b) > 1e-15
        [a, b] = deal((a + b) / 2, sqrt(a * b));
    end
    T = 2 * pi * sqrt(L / g) / a;
end

function T = periode_simulasi(theta0, L, g)
    % Empat kali waktu dari simpangan maksimum sampai titik setimbang (RK4)
    f = @(u) [u(2); -g / L * sin(u(1))];
    h = 1e-3;
    u = [theta0; 0];
    t = 0;
    while u(1) > 0
        lama = u;
        k1 = f(u); k2 = f(u + h/2*k1); k3 = f(u + h/2*k2); k4 = f(u + h*k3);
        u = u + h/6 * (k1 + 2*k2 + 2*k3 + k4);
        t = t + h;
    end
    T = 4 * (t - h + h * lama(1) / (lama(1) - u(1)));   % interpolasi linier saat theta = 0
end
