function plot_3d()
    % PLOT_3D Permukaan, kontur, dan lintasan tiga dimensi.
    fprintf('=== PLOT 3D ===\n');
    [X, Y] = meshgrid(linspace(-3, 3, 60));
    R = sqrt(X.^2 + Y.^2) + eps;
    figure;
    subplot(1, 3, 1);
    surf(X, Y, sin(3 * R) ./ (3 * R));
    shading interp; title('Pola difraksi'); xlabel('x'); ylabel('y');

    subplot(1, 3, 2);
    contour(X, Y, X .* exp(-X.^2 - Y.^2), 15);
    axis equal; title('Kontur'); xlabel('x'); ylabel('y');

    subplot(1, 3, 3);
    t = linspace(0, 8 * pi, 500);
    plot3(cos(t), sin(t), 0.1 * t);
    grid on; title('Muatan dalam medan magnet'); xlabel('x'); ylabel('y'); zlabel('z');
    fprintf('Tiga plot dibuat.\n');
end
