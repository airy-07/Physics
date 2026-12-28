function I = aturan_simpson_1_3(f, a, b, n)
    % ATURAN_SIMPSON_1_3 Integral f dari a ke b dengan Simpson 1/3, galat O(h^4).
    %
    % Sintaks:
    %   aturan_simpson_1_3()               -> menjalankan contoh
    %   I = aturan_simpson_1_3(f, a, b, n) -> n harus genap
    if nargin == 0
        fprintf('=== SIMPSON 1/3: integral sin(x), 0..pi (eksak 2) ===\n');
        lama = NaN;
        for n = 2.^(1:6)
            galat = abs(aturan_simpson_1_3(@sin, 0, pi, n) - 2);
            fprintf('n = %3d  galat = %.3e  rasio = %.2f\n', n, galat, lama / galat);
            lama = galat;
        end
        return;
    end
    if n < 2 || mod(n, 2) ~= 0
        error('n harus bilangan genap >= 2.');
    end
    h = (b - a) / n;
    y = f(linspace(a, b, n + 1));
    I = h / 3 * (y(1) + 4 * sum(y(2:2:n)) + 2 * sum(y(3:2:n-1)) + y(n + 1));
end
