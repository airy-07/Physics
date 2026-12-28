function I = aturan_trapesium(f, a, b, n)
    % ATURAN_TRAPESIUM Integral f dari a ke b dengan n trapesium, galat O(h^2).
    %
    % Sintaks:
    %   aturan_trapesium()               -> menjalankan contoh
    %   I = aturan_trapesium(f, a, b, n)
    if nargin == 0
        fprintf('=== ATURAN TRAPESIUM: integral sin(x), 0..pi (eksak 2) ===\n');
        lama = NaN;
        for n = 2.^(2:7)
            galat = abs(aturan_trapesium(@sin, 0, pi, n) - 2);
            fprintf('n = %4d  galat = %.3e  rasio = %.2f\n', n, galat, lama / galat);
            lama = galat;
        end
        return;
    end
    if n < 1 || n ~= floor(n)
        error('n harus bilangan bulat positif.');
    end
    h = (b - a) / n;
    y = f(linspace(a, b, n + 1));
    I = h * (y(1) / 2 + sum(y(2:n)) + y(n + 1) / 2);
end
