function [t, r] = orbit_planet(r0, v0, T, n)
    % ORBIT_PLANET Orbit mengelilingi Matahari dengan velocity Verlet (AU, tahun).
    %
    % Sintaks:
    %   orbit_planet()                    -> menjalankan contoh orbit Bumi dan Mars
    %   [t, r] = orbit_planet(r0, v0, T, n) -> r berukuran (n+1) x 2
    GM = 4 * pi^2;                          % AU^3/tahun^2
    if nargin == 0
        fprintf('=== ORBIT PLANET ===\n');
        nama = {'Bumi', 'Mars'};
        a = [1.0 1.5237]; e = [0.0167 0.0934];
        figure; hold on;
        for i = 1:2
            P = a(i)^1.5;                   % hukum III Kepler
            rp = a(i) * (1 - e(i));         % mulai dari perihelion
            vp = sqrt(GM / a(i) * (1 + e(i)) / (1 - e(i)));
            [t1, r1] = orbit_planet([rp 0], [0 vp], P, 5000);
            jarak = sqrt(sum(r1.^2, 2));
            fprintf('%s: periode %.4f tahun, aphelion %.4f AU (teori %.4f), galat penutupan %.1e AU\n', ...
                    nama{i}, P, max(jarak), a(i) * (1 + e(i)), norm(r1(end, :) - r1(1, :)));
            plot(r1(:, 1), r1(:, 2));
        end
        plot(0, 0, 'k*'); axis equal; xlabel('x (AU)'); ylabel('y (AU)'); hold off;
        return;
    end
    dt = T / n;
    t = linspace(0, T, n + 1)';
    r = zeros(n + 1, 2);
    r(1, :) = r0;
    v = v0;
    a = -GM * r0 / norm(r0)^3;
    for i = 1:n
        r(i + 1, :) = r(i, :) + v * dt + 0.5 * a * dt^2;
        a_baru = -GM * r(i + 1, :) / norm(r(i + 1, :))^3;
        v = v + 0.5 * (a + a_baru) * dt;
        a = a_baru;
    end
end
