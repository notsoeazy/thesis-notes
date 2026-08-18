---
title: Senior Project Implementation & Evaluation Plan
date: 2026-08-13
tags:
  - thesis/evaluation
  - implementation/roadmap
  - draft
type: note
status: draft
---

# Senior Project Implementation & Evaluation Plan

## Executive Summary
This document outlines the phased implementation roadmap and the specific experimental evaluation protocols for the **TrackSense** undergraduate thesis. The experimental plan is specifically designed to provide quantitative graphs, confusion matrices, and tables required for Chapters 3, 4, and 5 of the thesis book.

---

## 1. Phased Development Roadmap

```mermaid
gantt
    title TrackSense Undergraduate Development Roadmap
    dateFormat  YYYY-MM-DD
    section Phase 1: Hardware & Data Collection
    ESP32 & MPU6050 Cabin Unit Assembly  :p1_1, 2026-09-01, 7d
    Ground-Truth Route Data Gathering     :p1_2, after p1_1, 14d
    section Phase 2: Server-Side ML
    Feature Extraction & Labeling Script :p2_1, after p1_2, 7d
    Model Training (RF, DT, SVM)         :p2_2, after p2_1, 7d
    section Phase 3: Spatial Engine & Web GIS
    PostGIS Database & Radius Consensus  :p3_1, after p2_2, 10d
    LGU Web Dashboard (Leaflet.js)       :p3_2, after p3_1, 10d
    section Phase 4: Experimental Evaluation
    Thesis Field Experiments 1, 2, & 3   :p4_1, after p3_2, 14d
```

---

## 2. Hardware Bill of Materials (Minimal & Protected)

| Component | Model | Purpose | Mounting Location |
| :--- | :--- | :--- | :--- |
| **Microcontroller** | ESP32-WROOM-32 | 100 Hz IMU polling, FreeRTOS buffering, Wi-Fi/LTE sync. | Inside 3D-printed enclosure. |
| **IMU Sensor** | MPU6050 (6-DOF) | 3-axis Accelerometer ($\pm 8g$) + 3-axis Gyroscope ($\pm 1000^\circ/\text{s}$). | Rigidly fixed inside enclosure. |
| **GPS Module** | u-blox NEO-6M | Latitude, Longitude, Ground Speed, HDOP. | Enclosure top lid with active patch antenna. |
| **Connectivity** | ESP32 Wi-Fi / SIM7600 LTE | Event packet upload to Cloud API. | Enclosure. |
| **Placement** | Enclosed Cabin Unit | Placed securely on vehicle dashboard or center console floor. | **Cabin (Protected from weather).** |

---

## 3. The 3 Core Thesis Evaluation Experiments

These three experiments generate all the tables and charts required for your defense presentation and results chapter.

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                               THESIS EVALUATION MATRIX                                 │
├─────────────────────────┬──────────────────────────────────┬───────────────────────────┤
│ Experiment              │ Procedure                        │ Key Metrics / Figures     │
├─────────────────────────┼──────────────────────────────────┼───────────────────────────┤
│ **Experiment 1:**       │ Collect 150 labeled events       │ • Accuracy, Precision,    │
│ ML Classifier Benchmark │ (50 potholes, 40 speed bumps,    │   Recall, F1-Score        │
│ & Confusion Matrix      │ 30 rough segments, 30 smooth).   │ • Confusion Matrix        │
│                         │ Train RF, DT, and SVM.           │ • Feature Importance Bar  │
├─────────────────────────┼──────────────────────────────────┼───────────────────────────┤
│ **Experiment 2:**       │ Execute 5 repeated test drives   │ • False Positive Rate vs. │
│ Crowdsourced Spatial    │ over a 5km designated route with │   Consensus Threshold (K) │
│ Consensus Validation    │ simulated false alarms.          │ • Cluster Convergence (m) │
├─────────────────────────┼──────────────────────────────────┼───────────────────────────┤
│ **Experiment 3:**       │ Measure time and packet size     │ • End-to-End Latency (ms) │
│ Latency & Cellular      │ from physical tire impact to     │ • Cellular Data Savings   │
│ Bandwidth Efficiency    │ dashboard marker rendering.      │   (Event buffer vs. Raw)  │
└─────────────────────────┴──────────────────────────────────┴───────────────────────────┘
```

---

### Detail: Experiment 1 — Machine Learning Classifier Benchmark

* **Objective:** Prove that lightweight time-domain features accurately categorize road hazards.
* **Test Dataset:** 
  * 50 Pothole events (confirmed by visual ground-truth marker).
  * 40 Speed Bump events.
  * 30 Uneven / Rough Road sections.
  * 30 Smooth Asphalt baseline samples.
* **Outputs for Chapter 4:**
  1. Multi-class Confusion Matrix heatmap.
  2. Model comparison table comparing **Decision Tree vs. Random Forest vs. SVM**.
  3. Feature importance plot demonstrating the role of Crest Factor and Gyro Pitch variance.

---

### Detail: Experiment 2 — Spatial Consensus & False Positive Rejection

* **Objective:** Demonstrate that crowdsourced spatial clustering eliminates false alarms.
* **Procedure:**
  1. Map a 5-kilometer test circuit with 8 genuine potholes and 4 speed bumps.
  2. Introduce intentional transient anomalies (e.g., driver dropping the device, sharp lane changes, harsh braking).
  3. Run 5 consecutive passes across the route.
* **Outputs for Chapter 4:**
  * **Graph:** False Alarm Rate (%) vs. Consensus Threshold ($K=1, 2, 3, 4, 5$). Shows rapid drop of false positives to $<2\%$ at $K \ge 3$.
  * **Map Snapshot:** Side-by-side comparison showing raw single-pass noise vs. clean crowdsourced cluster markers.

---

### Detail: Experiment 3 — System Latency & Bandwidth Consumption

* **Objective:** Benchmark telemetry efficiency.
* **Comparison:**
  * Baseline continuous 100 Hz raw IMU streaming: $\approx 100\text{ bytes/s} \times 3600\text{s} = 360\text{ KB/hour}$.
  * TrackSense event-triggered buffer transmission: $\approx 250\text{ bytes/event} \times 20\text{ events/hour} = 5\text{ KB/hour}$.
* **Outputs for Chapter 4:**
  * **$98.6\%$ bandwidth reduction** over continuous streaming, drastically lowering cellular operational costs for LGUs.

---

## 4. Related Vault Notes
- [[Thesis Scope & Novelty Strategy (Senior Project)]]
- [[Literature Review Summary & Paper Compendium]]
- [[Server-Side ML Hazard Classification Architecture]]
- [[Crowdsourced Spatial Validation Engine]]

---
*Created on 2026-08-13 | TrackSense Vault Draft Series*
