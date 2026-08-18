---
title: Server-Side ML Hazard Classification Architecture
date: 2026-08-13
tags:
  - thesis/ml
  - algorithm/dsp
  - draft
type: note
status: draft
---

# Server-Side ML Hazard Classification Architecture

## Executive Summary
This document specifies the **Server-Side Machine Learning** pipeline for TrackSense. By hosting the ML model on the cloud backend (e.g., Python Flask/FastAPI or Rails microservice), the in-vehicle ESP32 remains ultra-lightweight (handling only hardware sampling and trigger buffering), while the server performs robust multi-class hazard classification using `scikit-learn`.

---

## 1. Classification Workflow

```mermaid
flowchart LR
    A["ESP32 Event Trigger\n(Uploads 1.5s / 150 samples)"] --> B["Server Ingestion Endpoint\n(JSON Payload)"]
    B --> C["Feature Extraction Engine\n(Calculates 7 Statistical Metrics)"]
    C --> D["Feature Vector: [F1, F2, ..., F7]"]
    D --> E["Trained scikit-learn Model\n(Random Forest Classifier)"]
    E --> F["Predicted Output:\n{Class, Confidence, Severity}"]
    F --> G["Spatial Crowdsourcing Engine"]
```

---

## 2. Target Road Hazard Classes

| Class ID | Hazard Category | Physical Description | Sensor Waveform Characteristics |
| :---: | :--- | :--- | :--- |
| **0** | **Smooth / Normal Road** | Pristine asphalt or flat concrete with no defects. | Low variance, near-constant $a_z \approx 1g$, minimal pitch/roll rotation. |
| **1** | **Pothole** | Sharp depression or cavity in the road surface. | Sudden downward acceleration dip followed by sharp impact spike ($<0.3\text{s}$ duration); high **Crest Factor**. |
| **2** | **Speed Bump** | Raised mound or asphalt hump. | Smooth upward acceleration followed by downward dip ($0.5\text{--}1.2\text{s}$ duration); high **Pitch rate variance ($\sigma_{\omega_y}$)**. |
| **3** | **Uneven / Rough Pavement** | Weathered asphalt, frequent small cracks, or gravel. | Continuous, sustained moderate vibration without single extreme spikes; elevated **Standard Deviation ($\sigma_{a_z}$)** and **RMS**. |

---

## 3. Time-Domain Feature Engineering

Given an incoming event window of $N = 150$ samples ($1.5\text{ seconds}$ at $100\text{ Hz}$), the server extracts **7 key features**:

### Feature 1: Peak-to-Peak Amplitude ($a_{z,\text{p2p}}$)
$$\Delta a_z = \max(a_z) - \min(a_z)$$
*Captures the absolute maximum shock intensity of the event.*

### Feature 2: Standard Deviation ($\sigma_{a_z}$)
$$\sigma_{a_z} = \sqrt{\frac{1}{N} \sum_{i=1}^N (a_{z,i} - \bar{a}_z)^2}$$
*Measures the overall dispersion of vertical vibration energy around the mean.*

### Feature 3: Root Mean Square ($\text{RMS}_{a_z}$)
$$\text{RMS}_{a_z} = \sqrt{\frac{1}{N} \sum_{i=1}^N a_{z,i}^2}$$
*Reflects the effective kinetic magnitude of road vibrations.*

### Feature 4: Crest Factor ($C_{a_z}$)
$$C_{a_z} = \frac{\max(|a_z - \bar{a}_z|)}{\text{RMS}_{a_z}}$$
*Crucial discriminator: Isolates sharp, impulsive peaks (Potholes) from broad, continuous oscillations (Rough Road).*

### Feature 5: Pitch Rate Variance ($\sigma_{\omega_y}$)
$$\sigma_{\omega_y} = \text{Var}(\text{Gyro}_y)$$
*Detects vehicle nose-up and nose-down rocking motion during speed bump crossings.*

### Feature 6: Roll Rate Variance ($\sigma_{\omega_x}$)
$$\sigma_{\omega_x} = \text{Var}(\text{Gyro}_x)$$
*Captures single-wheel impacts (e.g., hitting a pothole on only the right side of the vehicle).*

### Feature 7: Vehicle Speed ($v_{\text{gps}}$)
$$v = \text{Speed in km/h from GPS payload}$$
*Provides necessary physical context: accounts for speed-dependent vibration scaling.*

---

## 4. Machine Learning Model Evaluation & Selection

We evaluate three classic lightweight models in `scikit-learn`:

```python
# Model Evaluation Pipeline (Python / scikit-learn)
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.svm import SVC
from sklearn.metrics import classification_report, confusion_matrix

models = {
    "Decision Tree": DecisionTreeClassifier(max_depth=6, random_state=42),
    "Random Forest": RandomForestClassifier(n_estimators=25, max_depth=8, random_state=42),
    "SVM (RBF Kernel)": SVC(kernel='rbf', C=1.0, probability=True, random_state=42)
}
```

### Comparative Analysis Matrix

| Evaluation Metric | Decision Tree (CART) | Random Forest (25 Trees) ⭐ | Support Vector Machine (SVM) |
| :--- | :--- | :--- | :--- |
| **Classification Accuracy** | $88\text{--}91\%$ | **$93\text{--}96\%$** | $90\text{--}93\%$ |
| **Inference Time (Server)** | $< 0.5\text{ ms}$ | **$\approx 2.0\text{ ms}$** | $\approx 5.0\text{ ms}$ |
| **Resistance to Overfitting**| Moderate (Prone without pruning) | **High (Ensemble bagging)** | High |
| **Explainability in Thesis** | High (Visual tree diagram) | **High (Feature importance bar chart)** | Low (Black box hyperplanes) |
| **Recommendation** | Baseline Benchmark | ⭐ **Primary Production Model** | Secondary Comparison |

---

## 5. Thesis Document Deliverables (Chapter 3 & 4)

1. **Feature Correlation Matrix:** Heatmap showing correlation between the 7 features and the target hazard class.
2. **Model Comparison Table:** Accuracy, Precision, Recall, F1-Score across Decision Tree, Random Forest, and SVM.
3. **Confusion Matrix:** Proving accurate separation between Potholes vs. Speed Bumps vs. Uneven Pavements.
4. **Feature Importance Plot:** Demonstrating that Peak-to-Peak ($a_z$) and Pitch Rate ($\omega_y$) are the primary discriminators.

---

## 6. Related Vault Notes
- [[Thesis Scope & Novelty Strategy (Senior Project)]]
- [[Crowdsourced Spatial Validation Engine]]
- [[Senior Project Implementation & Evaluation Plan]]

---
*Created on 2026-08-13 | TrackSense Vault Draft Series*
