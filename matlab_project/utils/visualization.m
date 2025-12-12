function plot_interpolation(points, interp_results, output_path)
    % Plots original points and interpolated curves
    
    h = figure('Visible', 'off');
    hold on;
    
    % Plot original points
    scatter(points(:, 1), points(:, 2), 30, 'r', 'filled', 'DisplayName', 'Original Points');
    
    % Plot interpolated curves
    methods = fieldnames(interp_results);
    colors = {'b', 'g', 'm', 'c', 'k'};
    
    for i = 1:length(methods)
        m = methods{i};
        data = interp_results.(m);
        c = colors{mod(i-1, length(colors)) + 1};
        plot(data.x, data.y, 'Color', c, 'LineWidth', 2, 'DisplayName', m);
    end
    
    title('Hyperbola Interpolation');
    legend('show');
    grid on;
    xlabel('X');
    ylabel('Y');
    
    % Invert Y axis to match image coordinates
    set(gca, 'YDir', 'reverse');
    
    saveas(h, output_path);
    close(h);
end

function draw_hyperbolas(image_path, hyperbolas, output_path)
    img = imread(image_path);
    h = figure('Visible', 'off');
    imshow(img);
    hold on;
    
    for i = 1:length(hyperbolas)
        pts = hyperbolas{i};
        plot(pts(:, 1), pts(:, 2), 'g-', 'LineWidth', 2);
    end
    
    saveas(h, output_path);
    close(h);
end
