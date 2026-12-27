function X = eliminasi_gauss_jordan(A, B, verbose)
    % ELIMINASI_GAUSS_JORDAN Mereduksi [A | B] menjadi [I | X].
    %
    % Sintaks:
    %   eliminasi_gauss_jordan()            -> menjalankan contoh
    %   X = eliminasi_gauss_jordan(A, B)    -> solusi A*X = B
    %   X = eliminasi_gauss_jordan(A, eye(n)) -> invers A
    if nargin == 0
        A = [0 2 3; 4 6 7; 2 -3 6];
        b = [8; -3; 5];
        fprintf('=== ELIMINASI GAUSS-JORDAN ===\n');
        x = eliminasi_gauss_jordan(A, b, true);
        fprintf('\nSolusi x:\n');
        disp(x);
        fprintf('Selisih dengan A\\b      : %.2e\n', norm(x - A \ b));
        fprintf('||A*inv(A) - I||        : %.2e\n', norm(A * eliminasi_gauss_jordan(A, eye(3)) - eye(3)));
        return;
    end
    if nargin < 3
        verbose = false;
    end
    n = size(A, 1);
    if size(A, 2) ~= n || size(B, 1) ~= n
        error('Ukuran A dan B tidak sesuai.');
    end
    M = [double(A), double(B)];
    for k = 1:n
        % 1. Partial pivoting
        [besar, idx] = max(abs(M(k:n, k)));
        p = idx + k - 1;
        if besar < 1e-12
            error('Matriks singular: tidak ada solusi unik.');
        end
        M([k p], :) = M([p k], :);
        % 2. Jadikan pivot = 1, lalu 3. nolkan elemen lain pada kolom k
        M(k, :) = M(k, :) / M(k, k);
        for i = [1:k-1, k+1:n]
            M(i, :) = M(i, :) - M(i, k) * M(k, :);
        end
        if verbose
            fprintf('\nSetelah kolom %d:\n', k);
            disp(M);
        end
    end
    X = M(:, n+1:end);
end
