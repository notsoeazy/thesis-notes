---
title: "Chapter 3: 3.4 Gantt Chart & Schedule Plan"
type: thesis-plan
status: active
created: 2026-08-28
tags:
  - thesis/methodology
  - chapter-3
  - gantt-chart
  - timeline
---

# Section 3.4: Project Schedule & Gantt Chart Plan

This document establishes the project work breakdown structure, task dependencies, milestone deadlines, and Mermaid Gantt chart code for **Section 3.4 (Project Schedule & Gantt Chart)** of Chapter 3.

---

## 1. Section Hierarchy & Structural Overview

```markdown
3.4 Development Schedule & Project Gantt Chart
    3.4.1 Work Breakdown Structure & Phase Roadmaps
    3.4.2 Project Milestones & Critical Path Dependencies
    3.4.3 Visual Project Timeline (Mermaid Gantt Chart)
    3.4.4 Risk Management & Schedule Buffer Allocation
```

### Bibliographic Cross-References
* Master Repository: [[Master_Project_References]]
* Implementation Roadmap: [[Phase Roadmap & Methodology]]

---

## 2. Detailed Subsection Drafting Guidelines

### 3.4.1 6-Phase Work Breakdown Structure
The research is organized across six consecutive, overlapping engineering phases spanning a 20-week timeline:

1. **Phase 1: Hardware Bench Assembly & Sensor Calibration (Weeks 1–3)**
   * Circuit wiring, 12V-to-5V power regulation verification, and I2C/UART bus testing.
   * Static bench calibration (zero-$g$ offset calibration for MPU6050 accelerometer and gyroscope).
2. **Phase 2: Baseline Field Data Collection & Ground Truth Annotation (Weeks 4–7)**
   * Vehicle chassis mounting in IP65 enclosure.
   * Driving runs over diverse roads using the raw telemetry streamer mode.
   * Dual ground-truth logging using the Mobile Logger App and synchronized windshield video.
3. **Phase 3: Machine Learning Model Development & Quantization (Weeks 8–11)**
   * Preprocessing, 64-sample windowing, and 7-channel dataset construction in Python.
   * Training the 7-channel 1D-CNN and Random Forest baseline.
   * INT8 Post-Training Quantization and C++ header (`model_data.h`) generation.
4. **Phase 4: Cloud Backend, Cellular Telemetry, & Spatial Ingestion (Weeks 10–13)**
   * Setting up REST/MQTT endpoints and PostgreSQL/PostGIS database.
   * Establishing SIM7600 LTE cellular data transmission pipeline.
   * Implementing PostGIS DBSCAN spatial clustering for duplicate hazard merging.
5. **Phase 5: Interactive Web GIS Dashboard Development (Weeks 12–15)**
   * Building the Leaflet.js interactive map frontend with color-coded severity markers and heatmaps.
   * Developing maintenance status toggle controls (`Reported`, `Under Review`, `Repaired`).
6. **Phase 6: Comprehensive Field Evaluation & Thesis Writing (Weeks 16–20)**
   * Deploying the embedded TFLite Micro model on the test vehicle for live field inference.
   * Controlled runs across pre-mapped routes at 20, 30, and 40 km/h.
   * Computing F1-Score, GPS offset accuracy, end-to-end latency, and finalizing documentation.

---

### 3.4.2 Mermaid Gantt Chart Code (Ready for Thesis Document)

```mermaid
gantt
    title TrackSense Research Implementation Timeline (20 Weeks)
    dateFormat  YYYY-MM-DD
    axisFormat  W%W

    section Phase 1: Hardware Bench
    Component Acquisition & Bench Assembly   :done,    p1_1, 2026-09-01, 2w
    Sensor Zero-g Calibration & Power Test   :done,    p1_2, after p1_1, 1w

    section Phase 2: Data Gathering
    Enclosure Mount on Vehicle Chassis       :active,  p2_1, after p1_2, 1w
    Field Driving Runs & Raw Telemetry Stream:active,  p2_2, after p2_1, 3w
    Video & Logger App Ground-Truth Labeling :active,  p2_3, after p2_1, 3w

    section Phase 3: ML Pipeline
    Dataset Windowing & 7-Channel Prep       :         p3_1, after p2_2, 2w
    1D-CNN & Random Forest Model Training    :         p3_2, after p3_1, 2w
    INT8 Quantization & ESP32 TFLite Deploy  :crit,    p3_3, after p3_2, 1w

    section Phase 4: Cloud & Spatial
    PostgreSQL/PostGIS Ingestion Backend     :         p4_1, 2026-11-03, 2w
    SIM7600 LTE Telemetry Integration        :         p4_2, after p4_1, 2w
    DBSCAN Spatial Clustering Engine         :         p4_3, after p4_1, 2w

    section Phase 5: Web GIS
    Leaflet.js Map & Heatmap Development     :         p5_1, 2026-11-17, 3w
    Road Maintenance Status Controls         :         p5_2, after p5_1, 1w

    section Phase 6: Field Evaluation
    Live Field Inference & Speed Runs (20-40kph):crit, p6_1, after p3_3, 3w
    Evaluation Metrics & Statistical Analysis:crit,    p6_2, after p6_1, 2w
    Final Thesis Manuscript & Adviser Review :         p6_3, after p6_2, 1w
```

---

### 3.4.3 Critical Path & Milestone Checklist
* **Milestone 1 (Week 3):** Hardware bench verification passed with valid I2C/UART data streams.
* **Milestone 2 (Week 7):** Comprehensive ground-truth labeled dataset completed (> 1,000 hazard events).
* **Milestone 3 (Week 11):** 1D-CNN INT8 quantized model successfully compiled and running in ESP32 SRAM.
* **Milestone 4 (Week 15):** End-to-end cellular telemetry verified from ESP32 impact to live Leaflet.js pin update.
* **Milestone 5 (Week 19):** Field validation completed with F1-Score, speed-sensitivity, and GPS error calculated.

---

## 3. Checklist for Drafting Section 3.4
* [ ] Verify that week dates align with the academic semester schedule.
* [ ] Ensure the critical path highlight (Phase 3 Quantization $\rightarrow$ Phase 6 Field Evaluation) is clearly discussed.
* [ ] Link section to [[00_Chapter_3_Master_Overview_Plan]] and [[Master_Project_References]].
