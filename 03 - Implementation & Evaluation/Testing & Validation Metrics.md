---
title: Testing & Validation Metrics
type: evaluation
status: active
tags:
  - evaluation
  - metrics
---

# System Evaluation Metrics & Ground Truth Validation

To rigorously answer Research Question #5 ("What level of detection accuracy can be achieved?"), the system will be evaluated using formal statistical metrics:

---

## 1. Classification Metrics

- **True Positive (TP):** System correctly detects an actual road pothole/hazard.
- **False Positive (FP):** System reports a hazard when driving over normal road features (e.g. speed bumps, expansion joints, sharp turns).
- **False Negative (FN):** System misses an actual pothole without triggering an alert.
- **True Negative (TN):** System correctly registers normal road surface without alerting.

### Statistical Formulas
$$\text{Precision} = \frac{TP}{TP + FP}$$

$$\text{Recall (Sensitivity)} = \frac{TP}{TP + FN}$$

$$F_1\text{-Score} = 2 \cdot \frac{\text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}$$

$$\text{False Positive Rate (FPR)} = \frac{FP}{FP + TN}$$

---

## 2. Telemetry & GIS Performance Metrics
- **GPS Localization Accuracy:** Mean distance error $\Delta d = \text{Distance}(\text{Reported GPS}, \text{Ground Truth Position})$ in meters (Target: $< 3\text{m}$).
- **End-to-End Latency:** Time elapsed between physical sensor impact and appearance on the GIS Dashboard (Target: $< 5\text{s}$ under LTE).
- **Spatial Clustering Efficiency:** Percentage of duplicate reports merged correctly by PostGIS DBSCAN engine (Target: $> 95\%$).

---

## Related Notes
- [[Phase Roadmap & Methodology]]
- [[TrackSense System Overview]]
- [[Dashboard & Index]]
