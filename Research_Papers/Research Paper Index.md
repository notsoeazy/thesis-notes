---
title: Research Papers Repository & Literature Index
type: repository
tags:
  - thesis/literature
  - research/papers
---

# Research Papers Repository & Literature Index

This directory serves as the centralized store for PDF files, preprints, and literature review notes on road hazard detection, IMU signal processing, spatial clustering, and vehicle telemetry.

---

## Folder Structure Guidelines
Place full-text PDFs or documents inside `05 - Research Papers/` (or subfolders) and create corresponding markdown review notes using `00 - Meta/Templates/Research Paper Review Template.md`.

```
05 - Research Papers/
├── Research Paper Index.md
├── PDF Repository/                      # Subfolder for PDF uploads
└── Literature Reviews/                  # Markdown summary notes for each paper
```

---

## Literature Categorization

### 1. Vibration-Based Road Hazard Detection
- Research papers focusing on IMU sensor placement, accelerometer Z-peak thresholds, and gyro rotational filtering.

### 2. Digital Signal Processing & Noise Reduction
- Papers exploring Butterworth filters, Wavelet transforms, Kalman filtering, and dynamic speed compensation models.

### 3. Machine Learning & Pattern Recognition
- Studies comparing threshold-based detection against supervised ML classifiers (SVM, Random Forest, 1D-CNN) on edge devices.

### 4. GIS, Spatial Clustering & Crowdsourced Telemetry
- Research on PostGIS spatial indexing, DBSCAN clustering algorithms, and cloud server ingestion latency.

---

## Paper Review Inventory

| Paper Title | Year | Focus Area | Status | Review Note |
| :--- | :--- | :--- | :--- | :--- |
| **Real-Time Edge Computing for Road Surface Classification Using Multi-IMU Data and a Hybrid CNN-LSTM Classification Model** (Arce-Saenz et al.) | 2026 | Multi-IMU Edge Computing & Hybrid CNN-LSTM | Analyzed | [[Arce-Saenz 2026 - Real-Time Edge Computing for Road Surface Classification Using Multi-IMU and Hybrid CNN-LSTM]] |
| **Exploring single-head and multihead CNN and LSTM-based models for road surface classification using on-board vehicle multi-IMU data** (Arce-Saenz et al.) | 2025 | Single-Head vs Multi-Head CNN/LSTM Architectures | Analyzed | [[Arce-Saenz 2025 - Exploring Single-Head and Multihead CNN and LSTM Models for Road Surface Classification]] |
| **Evaluation of Data Representation Techniques for Vibration Based Road Surface Condition Classification** (Raslan et al.) | 2024 | 4-Class Taxonomy, Multi-Domain Representations & Time-Series Augmentation | Analyzed | [[Raslan 2024 - Evaluation of Data Representation Techniques for Vibration Based Road Surface Condition Classification]] |
| **Road Surface Monitoring System Through Machine Learning Ensemble Models** (Arce-Saenz et al.) | 2023 | Time/Frequency Domain Feature Ensembles (ITSC) | Analyzed | [[Arce-Saenz 2023 - Road Surface Monitoring System Through Machine Learning Ensemble Models]] |
| **A Lightweight IMU-Only Pipeline for Road Hazard Detection** (Bulut et al.) | 2025 | Rolling STD Candidate Detection & Rule Voting | Analyzed | [[Bulut 2025 - Lightweight IMU Pipeline for Road Hazard Detection]] |
| **IoT-Based Pothole Detection and IMU Road Condition Sensing Systems** (Comparative Compendium) | 2024 | Embedded IoT Sensing, Microcontroller Edge Nodes & Crowdsourcing | Analyzed | [[IoT-Based Pothole Detection and IMU Road Condition Sensing Systems]] |
| **Pothole Patrol (P2): System for Road Anomaly Detection** (Eriksson et al.) | 2008 | Seminal Taxi Fleet Accelerometer Sensing & Signal Filtering | Analyzed | [[Literature Review Summary & Paper Compendium]] |

---

## Related Notes
- [[TrackSense System Overview]]
- [[Signal Processing & Filtering Methods]]
- [[Crowdsourced Spatial Validation Engine]]
- [[Dashboard & Index]]
