function d = central_difference(f, x, h)
    % CENTRAL_DIFFERENCE Turunan pertama f di x: (f(x+h) - f(x-h)) / (2h), galat O(h^2).
    %
    % Sintaks:
    %   central_difference()             -> menjalankan contoh
    %   d = central_difference(f, x, h)
    if nargin == 0
        fprintf('=== BEDA PUSAT: turunan sin(x) di x = 1 ===\n');
        h = 10.^(0:-1:-12);
        galat = zeros(size(h));
        for i = 1:length(h)
            galat(i) = abs(central_difference(@sin, 1, h(i)) - cos(1));
            fprintf('h = %.0e  galat = %.3e\n', h(i), galat(i));
        end
        figure;
        loglog(h, galat, 'o-');
        xlabel('h'); ylabel('Galat'); title('Galat pemotongan dan pembulatan'); grid on;
        return;
    end
    if nargin < 3, h = 6e-6; end
    d = (f(x + h) - f(x - h)) ./ (2 * h);
end
