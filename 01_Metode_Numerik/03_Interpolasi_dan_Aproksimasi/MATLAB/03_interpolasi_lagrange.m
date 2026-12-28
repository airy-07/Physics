function p = interpolasi_lagrange(xd, yd, x)
    % INTERPOLASI_LAGRANGE Nilai polinomial Lagrange melalui (xd, yd) di titik x.
    %
    % Sintaks:
    %   interpolasi_lagrange()                 -> menjalankan contoh
    %   p = interpolasi_lagrange(xd, yd, x)    -> x boleh berupa array
    if nargin == 0
        xd = [1 2 4 5];
        yd = log(xd);
        fprintf('=== INTERPOLASI LAGRANGE: ln(x) ===\n');
        fprintf('P(3) = %.8f, ln(3) = %.8f\n', interpolasi_lagrange(xd, yd, 3), log(3));
        xs = linspace(0.8, 5.2, 300);
        figure;
        plot(xs, log(xs), 'k', xs, interpolasi_lagrange(xd, yd, xs), 'r--', xd, yd, 'bo');
        legend('ln x', 'P(x)', 'Data', 'Location', 'southeast');
        xlabel('x'); ylabel('y'); grid on;
        return;
    end
    if length(unique(xd)) ~= length(xd)
        error('Nilai xd tidak boleh ada yang sama.');
    end
    p = zeros(size(x));
    for i = 1:length(xd)
        L = ones(size(x));                  % basis L_i: 1 di xd(i), 0 di titik lain
        for j = [1:i-1, i+1:length(xd)]
            L = L .* (x - xd(j)) / (xd(i) - xd(j));
        end
        p = p + yd(i) * L;
    end
end
