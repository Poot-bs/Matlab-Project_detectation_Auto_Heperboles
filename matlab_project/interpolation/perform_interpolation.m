function results = perform_interpolation(points)
    % Performs interpolation using multiple methods.
    % Returns a struct with fields 'Linear', 'Polynomial', 'Spline'
    % Each field contains struct('x', x_new, 'y', y_new)
    
    [x, y] = sort_points(points);
    
    if length(x) < 2
        results = struct();
        return;
    end
    
    % Generate new x range
    x_new = linspace(min(x), max(x), 500);
    
    results = struct();
    
    % Linear
    try
        y_lin = interp1(x, y, x_new, 'linear', 'extrap');
        results.Linear = struct('x', x_new, 'y', y_lin);
    catch
    end
    
    % Polynomial (Degree 3)
    try
        deg = min(3, length(x) - 1);
        p = polyfit(x, y, deg);
        y_poly = polyval(p, x_new);
        results.Polynomial = struct('x', x_new, 'y', y_poly);
    catch
    end
    
    % Spline
    try
        y_spline = interp1(x, y, x_new, 'spline', 'extrap');
        results.Spline = struct('x', x_new, 'y', y_spline);
    catch
    end
end

function [x_sorted, y_sorted] = sort_points(points)
    x = points(:, 1);
    y = points(:, 2);
    
    % Remove duplicates in x by taking mean of y
    [unique_x, ~, idx] = unique(x);
    mean_y = accumarray(idx, y, [], @mean);
    
    [x_sorted, sort_idx] = sort(unique_x);
    y_sorted = mean_y(sort_idx);
end
