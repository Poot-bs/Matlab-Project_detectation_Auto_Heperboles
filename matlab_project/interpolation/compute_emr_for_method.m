function emr = compute_emr_for_method(points, method_name)
    % Computes EMR for a specific method using a train/test split.
    
    [x, y] = sort_points(points);
    
    if length(x) < 4
        emr = 0.0;
        return;
    end
    
    % Split: Train on even indices, Test on odd indices
    % MATLAB is 1-based.
    % Train: 1, 3, 5... (Odd indices in MATLAB)
    % Test: 2, 4, 6... (Even indices in MATLAB)
    
    train_idx = 1:2:length(x);
    test_idx = 2:2:length(x);
    
    x_train = x(train_idx);
    y_train = y(train_idx);
    
    x_test = x(test_idx);
    y_test = y(test_idx);
    
    try
        if strcmp(method_name, 'Linear')
            y_pred = interp1(x_train, y_train, x_test, 'linear', 'extrap');
        elseif strcmp(method_name, 'Polynomial')
            deg = min(3, length(x_train) - 1);
            p = polyfit(x_train, y_train, deg);
            y_pred = polyval(p, x_test);
        elseif strcmp(method_name, 'Spline')
            y_pred = interp1(x_train, y_train, x_test, 'spline', 'extrap');
        else
            emr = 0.0;
            return;
        end
        
        % EMR calculation
        epsilon = 1e-10;
        emr = mean(abs((y_pred - y_test) ./ (y_test + epsilon)));
        
    catch
        emr = 0.0;
    end
end

function [x_sorted, y_sorted] = sort_points(points)
    x = points(:, 1);
    y = points(:, 2);
    
    [unique_x, ~, idx] = unique(x);
    mean_y = accumarray(idx, y, [], @mean);
    
    [x_sorted, sort_idx] = sort(unique_x);
    y_sorted = mean_y(sort_idx);
end
