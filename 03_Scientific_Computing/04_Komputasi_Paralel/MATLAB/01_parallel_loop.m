function parallel_loop()
    % PARALLEL_LOOP Contoh parfor: menaksir pi dengan beberapa tugas mandiri.
    %
    % Di MATLAB, parfor memerlukan Parallel Computing Toolbox agar benar-benar paralel.
    % Tanpa toolbox itu, dan di GNU Octave, parfor berjalan berurutan dengan hasil sama.
    fprintf('=== PARALLEL LOOP (parfor) ===\n');
    tugas = 8;
    N = 500000;
    hasil = zeros(1, tugas);
    tic;
    parfor i = 1:tugas
        hasil(i) = 4 * mean(rand(N, 1).^2 + rand(N, 1).^2 <= 1);
    end
    waktu = toc;
    fprintf('pi = %.5f +/- %.5f dari %d tugas, %.2f detik\n', ...
            mean(hasil), std(hasil) / sqrt(tugas), tugas, waktu);
end
