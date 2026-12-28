function [Ex, Ey] = medan_listrik_muatan_titik(q, posisi, X, Y)
    % MEDAN_LISTRIK_MUATAN_TITIK Superposisi medan E = k q r / |r|^3 di bidang xy.
    %
    % Sintaks:
    %   medan_listrik_muatan_titik()   -> menjalankan contoh dua muatan
    %   [Ex, Ey] = medan_listrik_muatan_titik(q, posisi, X, Y)
    %       q: vektor muatan (C), posisi: N x 2 (m), X dan Y: titik pengamatan (m)
    if nargin == 0
        fprintf('=== MEDAN LISTRIK MUATAN TITIK ===\n');
        q = [1e-9 -1e-9];
        posisi = [-0.05 0; 0.05 0];
        [ex, ey] = medan_listrik_muatan_titik(q, posisi, 0, 0);
        fprintf('E di tengah dua muatan +-1 nC (jarak 10 cm) = (%.1f, %.1f) N/C\n', ex, ey);
        fprintf('Hitungan tangan 2 k q / r^2                  = %.1f N/C\n', 2 * 8.9875517923e9 * 1e-9 / 0.05^2);
        [X, Y] = meshgrid(linspace(-0.15, 0.15, 24));
        [ex, ey] = medan_listrik_muatan_titik(q, posisi, X, Y);
        besar = sqrt(ex.^2 + ey.^2);
        figure;
        quiver(X, Y, ex ./ besar, ey ./ besar, 0.5);
        axis equal; xlabel('x (m)'); ylabel('y (m)'); title('Arah medan listrik');
        return;
    end
    K = 8.9875517923e9;                     % N m^2/C^2
    Ex = zeros(size(X));
    Ey = zeros(size(X));
    for i = 1:length(q)
        dx = X - posisi(i, 1);
        dy = Y - posisi(i, 2);
        r3 = (dx.^2 + dy.^2).^1.5;
        Ex = Ex + K * q(i) * dx ./ r3;
        Ey = Ey + K * q(i) * dy ./ r3;
    end
end
