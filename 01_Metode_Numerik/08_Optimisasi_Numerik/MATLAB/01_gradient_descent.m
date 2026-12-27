function [x, k] = gradient_descent(f, grad, x0, tol, maks_iter)
    % GRADIENT_DESCENT Meminimumkan f dengan langkah Armijo (backtracking).
    %
    % Sintaks:
    %   gradient_descent()                         -> menjalankan contoh
    %   [x, k] = gradient_descent(f, grad, x0, tol, maks_iter)
    if nargin == 0
        fprintf('=== GRADIENT DESCENT ===\n');
        f = @(x) (x(1) - 1)^2 + 10 * (x(2) + 2)^2;
        g = @(x) [2 * (x(1) - 1); 20 * (x(2) + 2)];
        [x1, n] = gradient_descent(f, g, [5; 5], 1e-6, 10000);
        fprintf('Minimum di [%.6f, %.6f] setelah %d iterasi (eksak [1, -2])\n', x1(1), x1(2), n);
        return;
    end
    if nargin < 4, tol = 1e-6; end
    if nargin < 5, maks_iter = 100000; end
    x = x0(:);
    a = 1;
    for k = 0:maks_iter
        g = grad(x);
        if norm(g) < tol
            return;
        end
        a = 2 * a;
        while f(x - a * g) > f(x) - 1e-4 * a * (g' * g)
            a = a / 2;
            if a < 1e-16
                return;
            end
        end
        x = x - a * g;
    end
    error('Gradient descent belum konvergen.');
end
