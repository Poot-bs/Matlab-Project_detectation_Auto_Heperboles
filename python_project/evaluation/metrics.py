import numpy as np
import pandas as pd

def compute_average_emr(emr_results):
    """
    Computes average EMR per method.
    emr_results: List of dicts [{'method': 'Linear', 'EMR': 0.1}, ...]
    Returns a DataFrame with average EMR.
    """
    df = pd.DataFrame(emr_results)
    if df.empty:
        return pd.DataFrame(columns=['method', 'EMR_moyenne'])
        
    avg_emr = df.groupby('method')['EMR'].mean().reset_index()
    avg_emr.rename(columns={'EMR': 'EMR_moyenne'}, inplace=True)
    return avg_emr

def evaluate_detection_quality(ground_truth, predictions):
    """
    Placeholder for AI detection evaluation.
    ground_truth: List of true bounding boxes/masks
    predictions: List of detected bounding boxes/masks
    """
    # TODO: Implement IoU, Precision, Recall if ground truth is available.
    metrics = {
        "Precision": 0.0,
        "Recall": 0.0,
        "F1-Score": 0.0,
        "IoU": 0.0
    }
    return metrics
