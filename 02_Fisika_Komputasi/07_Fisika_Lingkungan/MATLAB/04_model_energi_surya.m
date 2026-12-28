function P = model_energi_surya(G, Ta, A, eta, beta, NOCT)
    % MODEL_ENERGI_SURYA Daya panel P = G A eta [1 - beta (Tsel - 25)].
    %
    % Sintaks:
    %   model_energi_surya()                         -> menjalankan contoh satu hari
    %   P = model_energi_surya(G, Ta, A, eta, beta, NOCT)
    %       G: radiasi (W/m^2), Ta: suhu udara (C), NOCT: suhu sel nominal (C)
    if nargin == 0
        fprintf('=== MODEL ENERGI SURYA ===\n');
        jam = linspace(0, 24, 1441);
        G = 900 * max(0, sin(pi * (jam - 6) / 12));
        Ta = 28 + 4 * cos(2 * pi * (jam - 14) / 24);
        P1 = model_energi_surya(G, Ta, 1.7, 0.20, 0.004, 45);
        fprintf('Radiasi harian  = %.2f kWh/m^2\n', trapz(jam, G) / 1000);
        fprintf('Daya puncak     = %.0f W\n', max(P1));
        fprintf('Energi harian   = %.2f kWh\n', trapz(jam, P1) / 1000);
        figure;
        plot(jam, P1); xlabel('Jam'); ylabel('Daya (W)'); xlim([0 24]); grid on;
        return;
    end
    Tsel = Ta + (NOCT - 20) / 800 * G;
    P = max(0, G .* A .* eta .* (1 - beta * (Tsel - 25)));
end
