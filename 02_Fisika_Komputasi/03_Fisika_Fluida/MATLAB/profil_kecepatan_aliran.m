function v = profil_kecepatan_aliran(r, R, dpdx, mu)
    % PROFIL_KECEPATAN_ALIRAN Aliran Hagen-Poiseuille: v(r) = dpdx (R^2 - r^2)/(4 mu).
    %
    % Sintaks:
    %   profil_kecepatan_aliran()                 -> menjalankan contoh
    %   v = profil_kecepatan_aliran(r, R, dpdx, mu)
    %       dpdx: penurunan tekanan per panjang (Pa/m, positif), mu: viskositas (Pa s)
    if nargin == 0
        fprintf('=== PROFIL KECEPATAN ALIRAN PIPA ===\n');
        R = 0.005; dpdx = 10; mu = 1e-3; rho = 1000;
        r = linspace(0, R, 1001);
        v1 = profil_kecepatan_aliran(r, R, dpdx, mu);
        Q = trapz(r, 2 * pi * r .* v1);
        fprintf('Kecepatan maksimum = %.4f m/s\n', max(v1));
        fprintf('Debit numerik      = %.6e m^3/s\n', Q);
        fprintf('Debit teori        = %.6e m^3/s\n', pi * R^4 * dpdx / (8 * mu));
        fprintf('Bilangan Reynolds  = %.0f (laminar bila < 2300)\n', rho * Q / (pi * R^2) * 2 * R / mu);
        figure;
        plot([v1 fliplr(v1)], [r -fliplr(r)] * 1000);
        xlabel('v (m/s)'); ylabel('r (mm)'); title('Profil parabola'); grid on;
        return;
    end
    v = dpdx * (R^2 - r.^2) / (4 * mu);
    v(abs(r) > R) = 0;
end
