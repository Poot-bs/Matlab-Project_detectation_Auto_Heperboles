# Guide d'Explication du Code - Détection et Interpolation d'Hyperboles

---

## 🔹 1. DÉTECTION (`detection/detector.py`)

### Étape 1.1 : Chargement de l'image
```python
img = cv2.imread(image_path)
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
```
**Explication :** On charge l'image et on la convertit en **niveaux de gris** car les algorithmes de détection de contours travaillent sur des images 2D.

---

### Étape 1.2 : Prétraitement (Réduction du bruit)
```python
blurred = cv2.GaussianBlur(gray, (5, 5), 0)
```
**Explication :** On applique un **flou gaussien** (5x5 pixels) pour réduire le bruit et éviter de détecter de faux contours.

---

### Étape 1.3 : Détection des contours (Canny)
```python
edges = cv2.Canny(blurred, 50, 150)
```
**Explication :** L'algorithme de **Canny** détecte les bords de l'image. Les valeurs 50 et 150 sont les seuils bas et haut pour la détection.

---

### Étape 1.4 : Extraction des contours
```python
contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
```
**Explication :** On extrait tous les **contours externes** de l'image sous forme de listes de points (x, y).

---

### Étape 1.5 : Ajustement de conique (Conic Fitting)
```python
def fit_conic(points):
    D = np.vstack([x**2, x*y, y**2, x, y, np.ones_like(x)]).T
    U, S, Vt = svd(D)
    coeffs = Vt[-1, :]
    return coeffs
```
**Explication :** Pour chaque contour, on ajuste l'équation générale d'une conique :

    Ax² + Bxy + Cy² + Dx + Ey + F = 0

On utilise la **SVD (Décomposition en Valeurs Singulières)** pour trouver les coefficients [A, B, C, D, E, F].

---

### Étape 1.6 : Vérification si c'est une hyperbole
```python
def is_hyperbola(coeffs):
    A, B, C = coeffs[0], coeffs[1], coeffs[2]
    discriminant = B**2 - 4*A*C
    return discriminant > 0
```
**Explication :** Le **discriminant** Δ = B² - 4AC détermine le type de conique :
- Δ > 0 → **Hyperbole** ✓
- Δ = 0 → Parabole
- Δ < 0 → Ellipse

---

## 🔹 2. INTERPOLATION (`interpolation/interpolator.py`)

### Étape 2.1 : Tri des points
```python
def sort_points(points):
    unique_x, indices = np.unique(points[:, 0], return_inverse=True)
    mean_y = np.array([points[indices == i, 1].mean() for i in range(len(unique_x))])
    return unique_x, mean_y
```
**Explication :** On trie les points par coordonnée X et on moyenne les Y pour les X dupliqués (nécessaire pour l'interpolation).

---

### Étape 2.2 : Interpolation Linéaire
```python
f = interp1d(x, y, kind='linear', fill_value="extrap")
```
**Explication :** Relie chaque point par un **segment de droite**. Simple mais non lisse.

---

### Étape 2.3 : Interpolation Polynomiale
```python
coeffs = np.polyfit(x, y, degree=3)
p = np.poly1d(coeffs)
```
**Explication :** Ajuste un **polynôme de degré 3** sur tous les points. Lisse mais peut osciller aux extrémités.

---

### Étape 2.4 : Interpolation Spline Cubique
```python
cs = CubicSpline(x, y, extrapolate=True)
```
**Explication :** Utilise des **polynômes de degré 3 par morceaux** avec continuité de la dérivée seconde (C²). C'est la méthode la plus précise.

---

## 🔹 3. ÉVALUATION (`interpolation/interpolator.py`)

### Étape 3.1 : Séparation Train/Test
```python
x_train = x[::2]  # Indices pairs
x_test = x[1::2]  # Indices impairs
```
**Explication :** On divise les points : 50% pour construire le modèle, 50% pour tester.

---

### Étape 3.2 : Calcul de l'EMR
```python
emr = np.mean(np.abs((y_pred - y_test) / (y_test + epsilon)))
```
**Explication :** L'**Erreur Moyenne Relative** mesure la précision :

    EMR = (1/N) × Σ |y_prédit - y_réel| / |y_réel|

---

## 🔹 4. MAIN (`main.py`)

### Flux d'exécution :
1. **Parcourir** les dossiers `with_aug/` et `without_aug/`
2. **Pour chaque image** :
   - Détecter les hyperboles
   - Sauvegarder l'image annotée
3. **Pour chaque hyperbole** :
   - Appliquer les 3 méthodes d'interpolation
   - Calculer l'EMR pour chaque méthode
   - Sauvegarder le graphique
4. **Générer les rapports** :
   - `detection_summary.csv`
   - `emr_results.csv`
   - `average_emr.csv`

---

## 📊 Résumé visuel du pipeline

```
Image → Gris → Flou → Canny → Contours → Fit Conique → Hyperbole?
                                                          ↓
                                              Interpolation (3 méthodes)
                                                          ↓
                                                  Calcul EMR
                                                          ↓
                                              Rapports CSV + Graphiques
```

---

## 📁 Structure du Projet

```
python_project/
│
├── detection/
│   └── detector.py       # Détection des hyperboles (Canny + SVD)
│
├── interpolation/
│   └── interpolator.py   # Interpolation + calcul EMR
│
├── evaluation/
│   └── metrics.py        # Agrégation des métriques
│
├── utils/
│   ├── file_ops.py       # Lecture/écriture fichiers
│   └── visualization.py  # Génération des graphiques
│
├── results/              # Sorties générées
│   ├── with_aug/
│   ├── without_aug/
│   └── interpolation/
│
└── main.py               # Script principal
```

---

## 🚀 Comment exécuter

```bash
python main.py
```

Les résultats seront générés dans le dossier `results/`.
