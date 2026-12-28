function B = radiasi_benda_hitam(lambda, T)
    % RADIASI_BENDA_HITAM Radiansi spektral Planck B(lambda, T) dalam W/(m^2 sr m).
    %
    % Sintaks:
    %   radiasi_benda_hitam()              -> menjalankan contoh
    %   B = radiasi_benda_hitam(lambda, T) -> lambda dalam meter, T dalam kelvin
    h = 6.62607015e-34; c = 299792458; kB = 1.380649e-23;
    if nargin == 0
        fprintf('=== RADIASI BENDA HITAM ===\n');
        sigma = 5.670374419e-8;
        lam = logspace(-8, -3, 20000);
        figure; hold on;
        for T = [3000 4000 5778]
            B1 = radiasi_benda_hitam(lam, T);
            [~, i] = max(B1);
            fprintf('T = %4d K: puncak %.1f nm (Wien %.1f nm), pi*int(B) / sigma T^4 = %.5f\n', ...
                    T, lam(i) * 1e9, 2.897771955e-3 / T * 1e9, pi * trapz(lam, B1) / (sigma * T^4));
            plot(lam * 1e9, B1 * 1e-13);
        end
        xlim([0 3000]); xlabel('\lambda (nm)'); ylabel('B (10^{13} W m^{-3} sr^{-1})');
        legend('3000 K', '4000 K', '5778 K'); grid on; hold off;
        return;
    end
    B = 2 * h * c^2 ./ lambda.^5 ./ expm1(h * c ./ (lambda * kB * T));
end
