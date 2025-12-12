import cv2
import numpy as np
import matplotlib.pyplot as plt

def draw_hyperbolas(image, hyperbolas, color=(0, 255, 0), thickness=2):
    """
    Draws detected hyperbolas on the image.
    hyperbolas: List of numpy arrays (N, 2) representing points (x, y).
    """
    img_copy = image.copy()
    if len(img_copy.shape) == 2:
        img_copy = cv2.cvtColor(img_copy, cv2.COLOR_GRAY2BGR)
        
    for hyp in hyperbolas:
        # Convert points to integer for cv2.polylines
        pts = hyp.astype(np.int32).reshape((-1, 1, 2))
        cv2.polylines(img_copy, [pts], False, color, thickness)
    return img_copy

def plot_interpolation(original_points, interpolated_curves, output_path):
    """
    Plots original points and interpolated curves using Matplotlib.
    original_points: (N, 2) array
    interpolated_curves: Dict {method_name: (x_new, y_new)}
    """
    plt.figure(figsize=(10, 8))
    
    # Plot original points
    plt.scatter(original_points[:, 0], original_points[:, 1], c='red', label='Original Points', zorder=5)
    
    # Plot interpolated curves
    colors = ['blue', 'green', 'orange', 'purple', 'cyan']
    for i, (method, (x_new, y_new)) in enumerate(interpolated_curves.items()):
        c = colors[i % len(colors)]
        plt.plot(x_new, y_new, label=f'{method}', color=c, linewidth=2)
        
    plt.title("Hyperbola Interpolation")
    plt.legend()
    plt.grid(True)
    plt.xlabel("X")
    plt.ylabel("Y")
    
    # Invert Y axis to match image coordinates if necessary, 
    # but usually for plots we keep standard Cartesian. 
    # However, images have (0,0) at top-left. Let's invert Y to match image view.
    plt.gca().invert_yaxis()
    
    plt.savefig(output_path)
    plt.close()
