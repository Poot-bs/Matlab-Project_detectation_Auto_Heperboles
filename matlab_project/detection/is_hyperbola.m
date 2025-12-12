function is_hyp = is_hyperbola(coeffs)
    % Checks if the conic coefficients represent a hyperbola.
    % coeffs: [A, B, C, D, E, F]
    % Discriminant: B^2 - 4AC
    
    A = coeffs(1);
    B = coeffs(2);
    C = coeffs(3);
    
    discriminant = B^2 - 4*A*C;
    is_hyp = discriminant > 0;
end
