import cv2
import numpy as np
from scipy.linalg import svd

def fit_conic(points):
    """
    Fits a general conic section to a set of points.
    Equation: Ax^2 + Bxy + Cy^2 + Dx + Ey + F = 0
    Returns coefficients [A, B, C, D, E, F]
    """
    x = points[:, 0]
    y = points[:, 1]
    
    # Design matrix
    D = np.vstack([x**2, x*y, y**2, x, y, np.ones_like(x)]).T
    
    # SVD
    U, S, Vt = svd(D)
    
    # The solution is the last column of V (or last row of Vt)
    coeffs = Vt[-1, :]
    return coeffs

def is_hyperbola(coeffs):
    """
    Checks if the conic coefficients represent a hyperbola.
    coeffs: [A, B, C, D, E, F]
    Discriminant: B^2 - 4AC
    """
    A, B, C, D, E, F = coeffs
    discriminant = B**2 - 4*A*C
    return discriminant > 0

def detect_hyperbolas(image_path):
    """
    Detects hyperbolas in an image.
    Returns a list of contours (numpy arrays of points) that are identified as hyperbolas.
    """
    img = cv2.imread(image_path)
    if img is None:
        print(f"Error loading image: {image_path}")
        return []
        
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # Preprocessing
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    edges = cv2.Canny(blurred, 50, 150)
    
    # Find contours
    contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    
    hyperbolas = []
    
    for cnt in contours:
        # Filter small contours
        if len(cnt) < 50:
            continue
            
        # Reshape contour to (N, 2)
        points = cnt.reshape(-1, 2)
        
        # Fit conic
        try:
            coeffs = fit_conic(points)
            
            # Check if hyperbola
            if is_hyperbola(coeffs):
                # Optional: Check residual error to ensure it's a good fit
                # For now, we accept it if it's mathematically a hyperbola
                # and has sufficient length.
                hyperbolas.append(points)
        except Exception as e:
            continue
            
    return hyperbolas
