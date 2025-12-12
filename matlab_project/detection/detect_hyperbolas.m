function hyperbolas = detect_hyperbolas(image_path)
    % Detects hyperbolas in an image.
    % Returns a cell array of contours (N x 2 matrices)
    
    img = imread(image_path);
    if size(img, 3) == 3
        gray = rgb2gray(img);
    else
        gray = img;
    end
    
    % Preprocessing
    blurred = imgaussfilt(gray, 2); % Sigma = 2 roughly matches 5x5 kernel
    edges = edge(blurred, 'Canny');
    
    % Find contours
    % bwboundaries returns boundaries. Note: it returns [row, col] -> [y, x]
    [boundaries, ~] = bwboundaries(edges, 'noholes');
    
    hyperbolas = {};
    count = 0;
    
    for k = 1:length(boundaries)
        b = boundaries{k};
        % Convert [y, x] to [x, y]
        points = [b(:, 2), b(:, 1)];
        
        % Filter small contours
        if size(points, 1) < 50
            continue;
        end
        
        try
            coeffs = fit_conic(points);
            
            if is_hyperbola(coeffs)
                count = count + 1;
                hyperbolas{count} = points;
            end
        catch
            continue;
        end
    end
end
