import numpy as np
from scipy.interpolate import interp1d, CubicSpline, UnivariateSpline

def sort_points(points):
    """Sorts points by x-coordinate."""
    # Remove duplicates in x to avoid interpolation errors
    # If duplicates exist, we take the mean y
    unique_x, indices = np.unique(points[:, 0], return_inverse=True)
    mean_y = np.array([points[indices == i, 1].mean() for i in range(len(unique_x))])
    
    sorted_indices = np.argsort(unique_x)
    return unique_x[sorted_indices], mean_y[sorted_indices]

def interpolate_linear(x, y, x_new):
    f = interp1d(x, y, kind='linear', fill_value="extrapolate")
    return f(x_new)

def interpolate_polynomial(x, y, x_new, degree=3):
    coeffs = np.polyfit(x, y, degree)
    p = np.poly1d(coeffs)
    return p(x_new)

def interpolate_spline(x, y, x_new):
    # Cubic Spline
    cs = CubicSpline(x, y, extrapolate=True)
    return cs(x_new)

def perform_interpolation(points):
    """
    Performs interpolation using multiple methods.
    Returns a dictionary of results: {method_name: (x_new, y_new)}
    """
    x, y = sort_points(points)
    
    if len(x) < 2:
        return {}

    # Generate new x range for smooth curve
    x_new = np.linspace(x.min(), x.max(), 500)
    
    results = {}
    
    try:
        # Linear
        results['Linear'] = (x_new, interpolate_linear(x, y, x_new))
    except Exception:
        pass
    
    try:
        # Polynomial (Degree 3)
        # Reduce degree if not enough points
        deg = min(3, len(x) - 1)
        results['Polynomial'] = (x_new, interpolate_polynomial(x, y, x_new, degree=deg))
    except Exception:
        pass
    
    try:
        # Spline
        if len(x) >= 2:
            results['Spline'] = (x_new, interpolate_spline(x, y, x_new))
    except Exception:
        pass
    
    return results

def compute_emr_for_method(points, method_name):
    """
    Computes EMR for a specific method using a train/test split.
    """
    x, y = sort_points(points)
    
    if len(x) < 4:
        return 0.0 # Not enough points to split and interpolate
    
    # Split: Train on even indices, Test on odd indices
    x_train = x[::2]
    y_train = y[::2]
    
    x_test = x[1::2]
    y_test = y[1::2]
    
    try:
        if method_name == 'Linear':
            y_pred = interpolate_linear(x_train, y_train, x_test)
        elif method_name == 'Polynomial':
            deg = min(3, len(x_train) - 1)
            y_pred = interpolate_polynomial(x_train, y_train, x_test, degree=deg)
        elif method_name == 'Spline':
            y_pred = interpolate_spline(x_train, y_train, x_test)
        else:
            return 0.0
            
        # EMR = mean( |(y_pred - y_true) / y_true| )
        # Avoid division by zero
        epsilon = 1e-10
        emr = np.mean(np.abs((y_pred - y_test) / (y_test + epsilon)))
        
        return emr
    except Exception:
        return 0.0
