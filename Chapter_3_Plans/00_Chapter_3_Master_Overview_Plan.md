---
title: "Chapter 3 Methodology: Master Overview Plan"
type: thesis-plan
status: active
created: 2026-08-28
tags:
  - thesis/methodology
  - chapter-3
  - master-plan
---

# Chapter 3 Methodology: Master Overview Plan

This master document outlines the structure, engineering methodology, design decisions, and drafting guidelines for **Chapter 3 (Methodology)** of the undergraduate thesis: **TrackSense: An IoT-Based Road Hazard Detection and Mapping System**.

---

## 1. Master Sub-Section Planning Directory

Use the internal Obsidian links below to navigate to the detailed planning notes for each sub-section:

* **[[3_1_Systems_Model_Plan]]:** System Model framework (3-Tier IoT Architecture: Perception, Intelligence, & Application Layers), Hardware Setup, ML & Web GIS software architectures, and applied computational formulations (Option A).
* **[[3_2_Data_Gathering_and_ML_Pipeline_Plan]]:** 4-Phase execution plan covering raw telemetry streaming, dual ground-truth annotation (Mobile Logger App + Dashcam Video), 7-channel 1D-CNN training, Random Forest baseline, and INT8 ESP32 embedding.
* **[[3_3_Cost_Breakdown_Plan]]:** Bill of Materials (BOM), component pricing, and prototyping vs. production scaling analysis.
* **[[3_4_Gantt_Chart_and_Schedule_Plan]]:** 6-Phase project timeline, milestone tracking, and Mermaid Gantt chart code.
* **[[3_5_Testing_and_Evaluation_Plan]]:** Bench calibration, pre-mapped field testing across speed tiers (20, 30, 40 km/h), F1-Score, GPS accuracy, and latency benchmarks.

### Bibliographic Reference Link
* **Master Reference Repository:** [[Master_Project_References]] *(Review or append all cited academic papers and literature sources here)*.

---

## 2. Overarching Chapter 3 Structure

```markdown
CHAPTER 3: METHODOLOGY

3.1 System's Model
    3.1.1 General System Overview (3-Tier IoT Architecture: Perception, Intelligence, & Application Layers)
    3.1.2 Hardware Architecture & Physical Setup (Vehicle Edge IoT Unit)
    3.1.3 Software & Algorithmic Architecture
          3.1.3.1 Machine Learning Software & Edge Inference Pipeline
          3.1.3.2 Web GIS Mapping Dashboard & Spatial Processing Architecture
    3.1.4 Applied Mathematical & Computational Formulations
          3.1.4.1 Signal Preprocessing & Filter Equations (HPF, LPF, Tilt Angles)
          3.1.4.2 7-Channel Tensor Matrix & Speed Feature Injection Equations
          3.1.4.3 Spatial Deduplication Equation (PostGIS DBSCAN Distance Metrics)

3.2 Data Gathering, Processing, and Model Development Pipeline
    3.2.1 Phase 1: Raw Telemetry Collection & Ground-Truth Annotation
          3.2.1.1 Edge Streamer Logging Setup (Raw IMU + GPS Telemetry Stream)
          3.2.1.2 Dual Annotation: Mobile Logger App & Synchronized Dashcam Video
    3.2.2 Phase 2: Signal Windowing, Feature Extraction, & Dataset Structuring
    3.2.3 Phase 3: Machine Learning Model Development & Training
          3.2.3.1 7-Channel 1D-CNN Architecture Implementation
          3.2.3.2 Random Forest Baseline Model Implementation
          3.2.3.3 Model Training, Loss Functions, & Hyperparameter Tuning in Python
    3.2.4 Phase 4: Model Quantization & ESP32 Embedded Deployment
          3.2.4.1 INT8 Post-Training Quantization (TFLite Converter)
          3.2.4.2 C++ Header Export (model_data.h) & TFLite Micro Firmware Integration

3.3 Bill of Materials & Project Cost Breakdown

3.4 Development Schedule & Project Gantt Chart

3.5 Testing, Evaluation, and Validation Framework
    3.5.1 Phase 1: Bench Testing & Sensor Zero-G Calibration
    3.5.2 Phase 2: Ground-Truth Field Testing on Pre-Mapped Test Routes
    3.5.3 Performance Metrics & Evaluation Criteria
          3.5.3.1 Anomaly Classification Performance (Confusion Matrix, Precision, Recall, F1-Score)
          3.5.3.2 Speed-Tier Sensitivity Analysis (20 km/h, 30 km/h, 40 km/h)
          3.5.3.3 GPS Positional Tagging Accuracy (Meter-Offset Error)
          3.5.3.4 End-to-End Latency & Hardware Resource Footprint Assessment
```

---

## 3. High-Level System Architecture Diagram

```mermaid
flowchart LR
    subgraph PL["1. PERCEPTION LAYER (Edge Hardware)"]
        direction TB
        H1["Vehicle Edge Sensing Module"]
        H2["• MPU6050 6-DOF IMU (Vibration Sensing)"]
        H3["• NEO-6M GPS (Location & Speed)"]
        H4["• ESP32 MCU & SIM7600 LTE Modem"]
        H1 --- H2 --- H3 --- H4
    end

    subgraph IL["2. INTELLIGENCE LAYER (Data Processing & ML)"]
        direction TB
        S1["Signal Processing & Classification"]
        S2["• Digital Noise Filtering (HPF/LPF)"]
        S3["• Multi-Channel 1D-CNN"]
        S4["• Speed-Compensated Hazard Inference"]
        S1 --- S2 --- S3 --- S4
    end

    subgraph AL["3. APPLICATION LAYER (Software & Web GIS)"]
        direction TB
        P1["Interactive Human Interface"]
        P2["• PostGIS Spatial Clustering (DBSCAN)"]
        P3["• Web GIS Interactive Map & Heatmaps"]
        P4["• Maintenance Management Controls"]
        P1 --- P2 --- P3 --- P4
    end

    PL -->|"Raw Telemetry (Vibrations + GPS)"| IL
    IL -->|"Classified Hazards & Coordinates"| AL
    AL -.->|"Closed-Loop: Road Repairs Executed"| PL
```

---

## 4. Master Architectural Decisions & Academic Rationale

| Key Decision | Implementation Selection | Literature / Technical Justification | Related Plan |
| :--- | :--- | :--- | :--- |
| **System Paradigm** | 3-Tier IoT Architecture (Perception, Intelligence, Application) | Standard IEEE/ACM IoT structural paradigm connecting edge sensing, AI, and user action. | [[3_1_Systems_Model_Plan]] |
| **Edge Hardware Stack** | ESP32 + MPU6050 + NEO-6M + SIM7600 | Low power, sub-second latency, robust field precedent (*Daud et al., 2023*). | [[3_1_Systems_Model_Plan]] |
| **Primary Classifier** | Multi-Channel 1D-CNN (7 Channels) | 90% fewer FLOPs than 2D-CNNs, captures 1D vibration temporal patterns (*Arce-Saenz et al., 2026*). | [[3_2_Data_Gathering_and_ML_Pipeline_Plan]] |
| **Speed Adaptation** | Speed Feature Injection ($v_{gps}$ channel) | Compensates for speed variance ($0\text{--}40\text{ km/h}$) directly inside the network. | [[3_1_Systems_Model_Plan]] |
| **Comparative Baseline** | Random Forest Classifier | Empirically proves why the 1D-CNN was chosen (*Wu et al., 2020*). | [[3_2_Data_Gathering_and_ML_Pipeline_Plan]] |
| **Initial Data Gathering** | Raw Telemetry Streamer Mode | Minimizes edge compute during data collection; keeps raw data pristine for model training. | [[3_2_Data_Gathering_and_ML_Pipeline_Plan]] |
| **Ground-Truth Labeling** | Mobile Logger App + Windshield Dashcam | Eliminates physical button bounce; timestamp frame-matching ensures high-fidelity labels. | [[3_2_Data_Gathering_and_ML_Pipeline_Plan]] |
| **Edge Optimization** | INT8 Post-Training Quantization | Reduces model size to $\approx 25\text{ KB}$, inference time $\approx 3\text{--}5\text{ ms}$ on ESP32. | [[3_2_Data_Gathering_and_ML_Pipeline_Plan]] |
| **Spatial Deduplication** | PostGIS DBSCAN Clustering | Consolidates multiple hits into single hazard pins; suppresses false positives (*Al-Sabbagh et al., 2023*). | [[3_1_Systems_Model_Plan]] |
| **Applied Math Location** | Section 3.1.4 (Option A) | Keeps applied equations and engineering parameters transparently alongside implementation. | [[3_1_Systems_Model_Plan]] |
| **Evaluation Metrics** | F1-Score, Confusion Matrix, Speed Sensitivity | Standardized benchmark metrics in ITS literature (*Carlos et al., 2018*). | [[3_5_Testing_and_Evaluation_Plan]] |

---

## 5. Related Project Notes
* [[Master_Project_References]]
* [[TrackSense System Overview]]
* [[Testing & Validation Metrics]]
