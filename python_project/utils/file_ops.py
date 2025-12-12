import os
import json
import pandas as pd
import cv2

def get_image_files(directory):
    """Returns a list of image files in the directory."""
    valid_extensions = ('.png', '.jpg', '.jpeg', '.bmp', '.tiff')
    return [os.path.join(directory, f) for f in os.listdir(directory) 
            if f.lower().endswith(valid_extensions)]

def save_csv(data, filepath, columns):
    """Saves a list of lists or dicts to a CSV file."""
    df = pd.DataFrame(data, columns=columns)
    df.to_csv(filepath, index=False)

def save_json(data, filepath):
    """Saves data to a JSON file."""
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=4)

def save_image(image, filepath):
    """Saves an image to the specified path."""
    cv2.imwrite(filepath, image)

def ensure_dir(directory):
    """Ensures that a directory exists."""
    if not os.path.exists(directory):
        os.makedirs(directory)
