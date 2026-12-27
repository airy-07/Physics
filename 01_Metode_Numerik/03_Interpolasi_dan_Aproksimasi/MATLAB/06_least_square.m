function [c, R2] = least_square(x, y, derajat)
    % LEAST_SQUARE Kuadrat terkecil polinomial lewat persamaan normal.
    %
    % Sintaks:
    %   least_square()                        -> menjalankan contoh
    %   [c, R2] = least_square(x, y, derajat) -> c(1) + c(2)*x + c(3)*x^2 + ...
    if nargin == 0
        x = [0.00 0.02 0.04 0.06 0.08 0.10];
        F = [0.02 0.51 0.98 1.52 2.01 2.47];
        fprintf('=== KUADRAT TERKECIL: hukum Hooke F = k x ===\n');
        [c1, r] = least_square(x, F, 1);
        fprintf('k = %.3f N/m, titik potong = %.4f N, R^2 = %.6f\n', c1(2), c1(1), r);
        figure;
        plot(x, F, 'bo', x, c1(1) + c1(2) * x, 'r-');
        xlabel('x (m)'); ylabel('F (N)'); legend('Data', 'Garis terbaik', 'Location', 'northwest');
        grid on;
        return;
    end
    if nargin < 3, derajat = 1; end
    x = x(:);
    y = y(:);
    Phi = zeros(length(x), derajat + 1);
    for j = 0:derajat
        Phi(:, j + 1) = x.^j;
    end
    c = (Phi' * Phi) \ (Phi' * y);
    residu = y - Phi * c;
    R2 = 1 - sum(residu.^2) / sum((y - mean(y)).^2);
end
