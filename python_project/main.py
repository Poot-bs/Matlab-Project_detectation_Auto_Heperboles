import os
import sys
import pandas as pd
import numpy as np
import cv2

# Add current directory to path to ensure modules are found
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from utils.file_ops import get_image_files, save_csv, save_json, save_image, ensure_dir
from utils.visualization import draw_hyperbolas, plot_interpolation
from detection.detector import detect_hyperbolas
from interpolation.interpolator import perform_interpolation, compute_emr_for_method
from evaluation.metrics import compute_average_emr

def main():
    # Define paths
    base_dir = os.path.dirname(os.path.abspath(__file__))
    # Assuming images are in a sibling directory 'images' relative to 'python_project'
    # If 'python_project' is inside 'MiniProjetMATLAB', then 'images' is at '../images'
    images_root = os.path.join(base_dir, '..', 'images')
    
    results_root = os.path.join(base_dir, 'results')
    
    folders = ['with_aug', 'without_aug']
    
    detection_summary = [] # List of {image_name, nb_hyperboles}
    all_hyperbolas_data = [] # List for JSON export
    emr_results = [] # List of {image_name, hyperbole_id, method, EMR}
    
    print("Starting processing...")
    
    for folder in folders:
        input_dir = os.path.join(images_root, folder)
        output_dir = os.path.join(results_root, folder)
        ensure_dir(output_dir)
        
        if not os.path.exists(input_dir):
            print(f"Warning: Input directory not found: {input_dir}")
            continue
            
        image_files = get_image_files(input_dir)
        
        for img_path in image_files:
            img_name = os.path.basename(img_path)
            print(f"Processing {folder}/{img_name}...")
            
            # 1. Detection
            hyperbolas = detect_hyperbolas(img_path)
            nb_hyperboles = len(hyperbolas)
            
            detection_summary.append({
                'image_name': img_name,
                'nb_hyperboles': nb_hyperboles
            })
            
            # Save annotated image
            if nb_hyperboles > 0:
                img_annotated = draw_hyperbolas(cv2.imread(img_path), hyperbolas)
                save_image(img_annotated, os.path.join(output_dir, img_name))
            
            # Process each hyperbola
            for i, hyp_points in enumerate(hyperbolas):
                hyp_id = f"{os.path.splitext(img_name)[0]}_hyperbole_{i+1}"
                
                # Save coordinates
                all_hyperbolas_data.append({
                    'id': hyp_id,
                    'image': img_name,
                    'points': hyp_points.tolist()
                })
                
                # 2. Interpolation
                # Perform interpolation (for visualization)
                interp_results = perform_interpolation(hyp_points)
                
                # Save interpolation plot
                interp_output_dir = os.path.join(results_root, 'interpolation')
                ensure_dir(interp_output_dir)
                plot_path = os.path.join(interp_output_dir, f"{hyp_id}_interpolation.png")
                plot_interpolation(hyp_points, interp_results, plot_path)
                
                # 3. Compute EMR
                methods = ['Linear', 'Polynomial', 'Spline']
                for method in methods:
                    emr = compute_emr_for_method(hyp_points, method)
                    emr_results.append({
                        'image_name': img_name,
                        'hyperbole_id': hyp_id,
                        'method': method,
                        'EMR': emr
                    })
                    
    # Save Detection Summary
    save_csv(detection_summary, os.path.join(results_root, 'detection_summary.csv'), ['image_name', 'nb_hyperboles'])
    
    # Save Hyperbolas Coordinates
    save_json(all_hyperbolas_data, os.path.join(results_root, 'hyperbolas_coordinates.json'))
    
    # Save EMR Results
    save_csv(emr_results, os.path.join(results_root, 'emr_results.csv'), ['image_name', 'hyperbole_id', 'method', 'EMR'])
    
    # Compute and Save Average EMR
    avg_emr_df = compute_average_emr(emr_results)
    avg_emr_df.to_csv(os.path.join(results_root, 'average_emr.csv'), index=False)
    
    print("Processing complete. Results saved in 'results/' folder.")

if __name__ == "__main__":
    import cv2 # Ensure cv2 is imported for main scope if needed, though used in loop
    main()
