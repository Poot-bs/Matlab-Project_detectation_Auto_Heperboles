function coeffs = fit_conic(points)
    % Fits a general conic section to a set of points.
    % Equation: Ax^2 + Bxy + Cy^2 + Dx + Ey + F = 0
    % Returns coefficients [A, B, C, D, E, F]
    
    x = points(:, 1);
    y = points(:, 2);
    
    % Design matrix
    D = [x.^2, x.*y, y.^2, x, y, ones(size(x))];
    
    % SVD
    [~, ~, V] = svd(D, 0);
    
    % The solution is the last column of V
    coeffs = V(:, end)';
end
