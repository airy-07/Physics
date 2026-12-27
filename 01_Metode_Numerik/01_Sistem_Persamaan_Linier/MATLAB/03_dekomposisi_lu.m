function [L, U, P] = dekomposisi_lu(A)
    % DEKOMPOSISI_LU Faktorisasi P*A = L*U dengan partial pivoting.
    %
    % Sintaks:
    %   dekomposisi_lu()              -> menjalankan contoh
    %   [L, U, P] = dekomposisi_lu(A)
    if nargin == 0
        A = [2 1 1; 4 -6 0; -2 7 2];
        b = [5; -2; 9];
        fprintf('=== DEKOMPOSISI LU ===\n');
        [L1, U1, P1] = dekomposisi_lu(A);
        fprintf('L =\n'); disp(L1);
        fprintf('U =\n'); disp(U1);
        x = substitusi_mundur(U1, substitusi_maju(L1, P1 * b));
        fprintf('Solusi x =\n'); disp(x);
        fprintf('||P*A - L*U|| = %.2e\n', norm(P1 * A - L1 * U1));
        fprintf('||A*x - b||   = %.2e\n', norm(A * x - b));
        return;
    end
    n = size(A, 1);
    if size(A, 2) ~= n
        error('Matriks A harus persegi.');
    end
    U = double(A);
    L = eye(n);
    P = eye(n);
    for k = 1:n
        [besar, idx] = max(abs(U(k:n, k)));
        p = idx + k - 1;
        if besar < 1e-12
            error('Matriks singular.');
        end
        if p ~= k
            U([k p], :) = U([p k], :);
            P([k p], :) = P([p k], :);
            L([k p], 1:k-1) = L([p k], 1:k-1);
        end
        for i = k+1:n
            L(i, k) = U(i, k) / U(k, k);
            U(i, k:n) = U(i, k:n) - L(i, k) * U(k, k:n);
            U(i, k) = 0;
        end
    end
end

function y = substitusi_maju(L, b)
    % Menyelesaikan L*y = b
    n = length(b);
    y = zeros(n, 1);
    for i = 1:n
        y(i) = (b(i) - L(i, 1:i-1) * y(1:i-1)) / L(i, i);
    end
end

function x = substitusi_mundur(U, y)
    % Menyelesaikan U*x = y
    n = length(y);
    x = zeros(n, 1);
    for i = n:-1:1
        x(i) = (y(i) - U(i, i+1:n) * x(i+1:n)) / U(i, i);
    end
end
