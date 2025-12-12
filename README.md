# 🔬 Hyperbola Detection and Interpolation Project

[![MATLAB](https://img.shields.io/badge/MATLAB-R2020a+-orange?style=flat-square&logo=mathworks)](https://www.mathworks.com/)
[![Python](https://img.shields.io/badge/Python-3.8+-blue?style=flat-square&logo=python)](https://www.python.org/)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green?style=flat-square&logo=opencv)](https://opencv.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)](LICENSE)

A comprehensive image processing project for **detecting hyperbolic curves** in images and performing **interpolation analysis** using multiple methods. This project is implemented in **both MATLAB and Python** for cross-platform compatibility and educational purposes.

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Usage](#-usage)
- [Pipeline Architecture](#-pipeline-architecture)
- [Methods & Algorithms](#-methods--algorithms)
- [Output Files](#-output-files)
- [Results Visualization](#-results-visualization)
- [Contributing](#-contributing)
- [Authors](#-authors)
- [License](#-license)

---

## 🎯 Overview

This project implements an automated pipeline for:

1. **Detecting hyperbolas** in images using edge detection and conic fitting
2. **Interpolating** detected curves using Linear, Polynomial, and Spline methods
3. **Evaluating** interpolation accuracy using Error Mean Relative (EMR) metrics
4. **Generating** comprehensive reports and visualizations

The dual implementation (MATLAB + Python) allows for:
- Cross-validation of results
- Educational comparison of implementations
- Flexibility in deployment environments

---

## ✨ Features

- 🔍 **Automatic Hyperbola Detection** using Canny edge detection and SVD-based conic fitting
- 📈 **Multiple Interpolation Methods**: Linear, Polynomial (degree 3), and Cubic Spline
- 📊 **EMR Metric Computation** for quantitative evaluation
- 🖼️ **Annotated Image Output** with detected hyperbolas highlighted
- 📁 **Structured Results Export**: CSV reports and JSON data files
- 📉 **Interpolation Visualization** with comparison plots
- 🔄 **Dual Implementation**: Both MATLAB and Python versions available

---

## 📁 Project Structure

```
MiniProjetMATLAB/
│
├── 📂 images/                      # Input images
│   ├── with_aug/                   # Images with augmentation
│   └── without_aug/                # Original images
│
├── 📂 matlab_project/              # MATLAB Implementation
│   ├── main.m                      # Main execution script
│   ├── detection/
│   │   ├── detect_hyperbolas.m    # Hyperbola detection
│   │   ├── fit_conic.m            # Conic section fitting (SVD)
│   │   └── is_hyperbola.m         # Discriminant-based verification
│   ├── interpolation/
│   │   ├── perform_interpolation.m
│   │   └── compute_emr_for_method.m
│   ├── evaluation/
│   │   └── compute_average_emr.m
│   └── utils/
│       ├── ensure_dir.m
│       ├── get_image_files.m
│       ├── save_csv.m
│       └── visualization.m
│
├── 📂 python_project/              # Python Implementation
│   ├── main.py                     # Main execution script
│   ├── requirements.txt            # Python dependencies
│   ├── detection/
│   │   └── detector.py            # Hyperbola detection module
│   ├── interpolation/
│   │   └── interpolator.py        # Interpolation methods
│   ├── evaluation/
│   │   └── metrics.py             # EMR computation
│   ├── utils/
│   │   ├── file_ops.py            # File I/O operations
│   │   └── visualization.py       # Plotting functions
│   └── results/                    # Generated outputs
│       ├── with_aug/
│       ├── without_aug/
│       ├── interpolation/
│       ├── detection_summary.csv
│       ├── emr_results.csv
│       ├── average_emr.csv
│       └── hyperbolas_coordinates.json
│
├── 📂 presentation/                # Project presentation (HTML)
│   ├── index.html
│   ├── script.js
│   └── styles.css
│
└── 📄 README.md                    # This file
```

---

## 🚀 Installation

### Python Version

1. **Clone the repository:**
   ```bash
   git clone  https://github.com/Poot-bs/Matlab-Project_detectation_Auto_Heperboles.git
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # Linux/MacOS
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   cd python_project
   pip install -r requirements.txt
   ```

### MATLAB Version

1. **Requirements:**
   - MATLAB R2020a or later
   - Image Processing Toolbox
   - Statistics and Machine Learning Toolbox

2. **Setup:**
   - Open MATLAB
   - Navigate to `matlab_project/` directory
   - Run `main.m`

---

## 💻 Usage

### Python

```bash
cd python_project
python main.py
```

### MATLAB

```matlab
cd matlab_project
main
```

### Input Images

Place your images in the appropriate folders:
- `images/with_aug/` - Images with augmentation
- `images/without_aug/` - Original images without augmentation

Supported formats: `.jpg`, `.jpeg`, `.png`, `.bmp`, `.tiff`

---

## 🔄 Pipeline Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                           INPUT IMAGE                                    │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                     1. PREPROCESSING                                     │
│  ┌──────────────┐    ┌──────────────┐    ┌──────────────┐              │
│  │  Grayscale   │ ─► │ Gaussian Blur│ ─► │ Canny Edge   │              │
│  │  Conversion  │    │   (5x5)      │    │  Detection   │              │
│  └──────────────┘    └──────────────┘    └──────────────┘              │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                     2. HYPERBOLA DETECTION                               │
│  ┌──────────────┐    ┌──────────────┐    ┌──────────────┐              │
│  │   Contour    │ ─► │  Conic Fit   │ ─► │ Discriminant │              │
│  │  Extraction  │    │    (SVD)     │    │    Check     │              │
│  └──────────────┘    └──────────────┘    └──────────────┘              │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                     3. INTERPOLATION                                     │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐                  │
│  │    Linear    │  │  Polynomial  │  │ Cubic Spline │                  │
│  │ Interpolation│  │  (Degree 3)  │  │              │                  │
│  └──────────────┘  └──────────────┘  └──────────────┘                  │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                     4. EVALUATION (EMR)                                  │
│  ┌──────────────────────────────────────────────────────────┐          │
│  │  EMR = (1/N) × Σ |y_predicted - y_actual| / |y_actual|   │          │
│  └──────────────────────────────────────────────────────────┘          │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                     5. OUTPUT GENERATION                                 │
│  ┌────────────┐ ┌────────────┐ ┌────────────┐ ┌────────────┐           │
│  │ Annotated  │ │    CSV     │ │   JSON     │ │Interpolation│          │
│  │   Images   │ │  Reports   │ │   Data     │ │   Plots    │           │
│  └────────────┘ └────────────┘ └────────────┘ └────────────┘           │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 🧮 Methods & Algorithms

### 1. Hyperbola Detection

#### Conic Fitting using SVD

The general equation of a conic section:

$$Ax^2 + Bxy + Cy^2 + Dx + Ey + F = 0$$

We use **Singular Value Decomposition (SVD)** to find the coefficients [A, B, C, D, E, F] that best fit the detected contour points.

#### Discriminant Classification

The discriminant $\Delta = B^2 - 4AC$ determines the conic type:

| Discriminant | Conic Type |
|--------------|------------|
| $\Delta > 0$ | **Hyperbola** ✓ |
| $\Delta = 0$ | Parabola |
| $\Delta < 0$ | Ellipse |

### 2. Interpolation Methods

| Method | Description | Characteristics |
|--------|-------------|-----------------|
| **Linear** | Connects points with straight lines | Fast, simple, non-smooth |
| **Polynomial** | Fits a degree-3 polynomial | Smooth, may oscillate at edges |
| **Cubic Spline** | Piecewise cubic polynomials | C² continuous, most accurate |

### 3. Error Mean Relative (EMR)

$$EMR = \frac{1}{N} \sum_{i=1}^{N} \frac{|y_{predicted} - y_{actual}|}{|y_{actual}|}$$

We use a **50/50 train-test split** (even indices for training, odd indices for testing).

---

## 📤 Output Files

| File | Description |
|------|-------------|
| `detection_summary.csv` | Number of hyperbolas detected per image |
| `emr_results.csv` | EMR values for each hyperbola and method |
| `average_emr.csv` | Average EMR across all hyperbolas per method |
| `hyperbolas_coordinates.json` | Coordinates of all detected hyperbolas |
| `results/with_aug/` | Annotated images (with augmentation) |
| `results/without_aug/` | Annotated images (without augmentation) |
| `results/interpolation/` | Interpolation comparison plots |

---

## 📊 Results Visualization

### Detection Output
- Original images with detected hyperbolas highlighted in color
- Each hyperbola is drawn with a distinct color for clarity

### Interpolation Plots
- Comparison of all three interpolation methods
- Original data points overlaid
- Smooth curves showing interpolation results

### CSV Reports
- Easy-to-analyze tabular data
- Compatible with Excel, pandas, and other tools

---

## 🛠️ Dependencies

### Python
```
opencv-python>=4.5.0
numpy>=1.19.0
scipy>=1.5.0
matplotlib>=3.3.0
pandas>=1.1.0
scikit-image>=0.17.0
```

### MATLAB
- Image Processing Toolbox
- Statistics and Machine Learning Toolbox

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 👥 Authors

**Theta Project Team**

- Built with ❤️ using MATLAB and Python
- Part of the Mini Project MATLAB course

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- OpenCV team for the computer vision library
- SciPy community for interpolation algorithms
- MATLAB Image Processing Toolbox documentation

---

<p align="center">
  <b>⭐ If you found this project helpful, please give it a star! ⭐</b>
</p>
