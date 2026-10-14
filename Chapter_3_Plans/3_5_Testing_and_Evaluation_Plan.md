---
title: "Chapter 3: 3.5 Testing & Evaluation Plan"
type: thesis-plan
status: active
created: 2026-08-28
tags:
  - thesis/methodology
  - chapter-3
  - testing
  - evaluation-metrics
---

# Section 3.5: Testing, Evaluation, & Validation Plan

This document details the experimental setup, field evaluation protocols, mathematical formulas for validation metrics, and comparative benchmarking for **Section 3.5 (Testing, Evaluation, and Validation Framework)** of Chapter 3.

---

## 1. Section Hierarchy & Structural Overview

```markdown
3.5 Testing, Evaluation, and Validation Framework
    3.5.1 Phase 1: Bench Testing & Sensor Calibration Protocol
    3.5.2 Phase 2: Ground-Truth Field Testing on Pre-Mapped Routes
    3.5.3 Performance Metrics & Statistical Evaluation Framework
          3.5.3.1 Anomaly Classification Performance (Confusion Matrix, Precision, Recall, F1-Score)
          3.5.3.2 Speed-Tier Sensitivity Analysis (20 km/h, 30 km/h, 40 km/h)
          3.5.3.3 GPS Positional Tagging Accuracy (Meter-Offset Error)
          3.5.3.4 End-to-End Telemetry Latency & Edge Compute Footprint
```

### Bibliographic Cross-References
* Master Repository: [[Master_Project_References]]
* Citations to Include:
  * *Carlos et al. (2018):* Standardized evaluation metrics and Pothole Lab benchmarking methodology.
  * *Al-Sabbagh et al. (2023):* Spatial validation of crowdsensed road anomaly clusters.
  * *Arce-Saenz et al. (2026):* Real-time inference latency and F1-score evaluation on embedded hardware.

---

## 2. Detailed Subsection Drafting Guidelines

### 3.5.1 Phase 1: Bench Testing & Sensor Calibration
* **Sensor Zero-$g$ Offset Calibration:** Measuring static accelerometer and gyroscope bias over 2,000 readings on a level laboratory surface to establish baseline calibration offsets:
  $$a_{\text{offset}} = \frac{1}{N} \sum_{i=1}^N a_{\text{static}}[i] - g_{\text{ref}}$$
* **Power & Thermal Stability:** 24-hour continuous operational test of the buck converter and backup battery under simulated vehicle accessory loads.

---

### 3.5.2 Phase 2: Ground-Truth Field Testing on Pre-Mapped Routes
* **Pre-Mapped Test Route Selection:** A dedicated 5–10 km municipal road corridor containing a diverse distribution of known road features:
  * Severe potholes ($> 5\text{ cm}$ depth).
  * Minor potholes / depressions ($2\text{--}5\text{ cm}$ depth).
  * Standard engineered speed bumps.
  * Transverse and longitudinal road cracks.
  * Smooth asphalt and concrete segments.
* **Ground-Truth Baseline Survey:** Prior to test drives, all physical hazards along the route are manually cataloged using high-accuracy handheld GPS coordinates, visual photographic documentation, and physical measurement of depth/width.
* **Multi-Speed Field Driving Runs:** The test vehicle equipped with TrackSense conducts repeated runs across the test corridor at three controlled speed tiers:
  * **Tier 1 (Low Speed):** $20\text{ km/h} \pm 3\text{ km/h}$
  * **Tier 2 (Moderate Speed):** $30\text{ km/h} \pm 3\text{ km/h}$
  * **Tier 3 (Urban Limit):** $40\text{ km/h} \pm 3\text{ km/h}$
* Each speed tier is executed across multiple passes ($k \ge 3$ runs) to evaluate system repeatability and the spatial deduplication engine.

---

### 3.5.3 Performance Metrics & Statistical Evaluation

#### 3.5.3.1 Classification Performance Metrics
Every candidate window detected by the system is matched against ground-truth logs and categorized into a **Multi-Class Confusion Matrix**:
* **True Positive (TP):** System correctly detects and classifies an actual hazard (e.g., pothole flagged as pothole).
* **False Positive (FP):** System triggers a hazard alert where no hazard exists (e.g., normal driving or smooth road falsely flagged as a pothole).
* **True Negative (TN):** Normal road correctly classified as normal driving.
* **False Negative (FN):** System misses an actual ground-truth hazard.

**Mathematical Metric Formulations:**

1. **Overall Accuracy:**
   $$\text{Accuracy} = \frac{\text{TP} + \text{TN}}{\text{TP} + \text{TN} + \text{FP} + \text{FN}}$$

2. **Precision (Positive Predictive Value):**
   $$\text{Precision} = \frac{\text{TP}}{\text{TP} + \text{FP}}$$
   *(Measures the reliability of alerts; high precision ensures maintenance crews are not dispatched to false alarms).*

3. **Recall / Sensitivity (True Positive Rate):**
   $$\text{Recall} = \frac{\text{TP}}{\text{TP} + \text{FN}}$$
   *(Measures hazard coverage; high recall ensures critical potholes are not missed).*

4. **F1-Score (Harmonic Mean):**
   $$F_1 = 2 \cdot \frac{\text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}$$
   *(Serves as the primary benchmark score balancing precision and recall across all classes).*

---

#### 3.5.3.2 Comparative Benchmark Table Template
Drafting instructions for Chapter 4/5 comparative analysis between the proposed 1D-CNN and the Random Forest baseline:

| Evaluation Metric | Random Forest (Baseline) | 7-Channel 1D-CNN (Proposed) | Expected Research Significance |
| :--- | :---: | :---: | :--- |
| **Pothole Precision** | e.g., 82.4% | **e.g., 92.8%** | Lower false-positive triggers from speed bumps |
| **Pothole Recall** | e.g., 80.1% | **e.g., 91.5%** | High detection coverage across various depths |
| **Overall Macro F1-Score** | e.g., 81.2% | **e.g., 92.1%** | Statistically validates 1D-CNN superiority |
| **Speed Adaptation Accuracy (40 km/h)** | e.g., 73.5% | **e.g., 89.2%** | Demonstrates speed feature injection robustness |
| **ESP32 Inference Latency** | **~0.8 ms** | ~4.2 ms | Both models well within real-time threshold |
| **ESP32 RAM Usage (Tensor Arena)** | **~4 KB** | ~28 KB | Fits comfortably inside 520 KB SRAM |

---

#### 3.5.3.3 GPS Positional Tagging Accuracy (Meter-Offset Error)
Evaluates whether the system's recorded geographic coordinates fall within an acceptable radius of the physical road anomaly using the **Haversine Distance**:
$$d = 2R \cdot \arcsin\left( \sqrt{\sin^2\left(\frac{\Delta \varphi}{2}\right) + \cos \varphi_1 \cos \varphi_2 \sin^2\left(\frac{\Delta \lambda}{2}\right)} \right)$$
* Where $R = 6,371,000\text{ m}$ (Earth radius), $\varphi$ is latitude in radians, and $\lambda$ is longitude in radians.
* **Target Metric:** Mean Positional Offset Error $E_{\text{mean}} \le 3.5\text{ meters}$, verifying that field repair crews can easily locate the physical hazard.

#### 3.5.3.4 End-to-End Telemetry Latency Assessment
Measures the complete propagation delay from the instant of physical tire impact to the visual rendering of the hazard pin on the Web GIS Dashboard:
$$\Delta t_{\text{total}} = \Delta t_{\text{inference}} + \Delta t_{\text{cellular\_uplink}} + \Delta t_{\text{cloud\_ingestion}} + \Delta t_{\text{spatial\_clustering}} + \Delta t_{\text{web\_render}}$$
* **Target Metric:** Total end-to-end latency $\Delta t_{\text{total}} \le 3.0\text{ seconds}$ under standard 4G LTE cellular coverage.

---

## 3. Checklist for Drafting Section 3.5
* [ ] Verify that all mathematical formulas for Precision, Recall, F1-Score, and Haversine distance are formatted correctly.
* [ ] Ensure the 3 speed tiers ($20, 30, 40\text{ km/h}$) are explicitly detailed.
* [ ] Emphasize the comparative benchmarking against the Random Forest model.
* [ ] Link section to [[00_Chapter_3_Master_Overview_Plan]] and [[Master_Project_References]].
