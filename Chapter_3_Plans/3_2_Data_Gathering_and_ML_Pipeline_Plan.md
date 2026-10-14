---
title: "Chapter 3: 3.2 Data Gathering & ML Pipeline Plan"
type: thesis-plan
status: active
created: 2026-08-28
tags:
  - thesis/methodology
  - chapter-3
  - data-gathering
  - ml-pipeline
---

# Section 3.2: Data Gathering, Processing, & ML Pipeline Plan

This document establishes the step-by-step drafting plan, data acquisition protocols, dataset formatting, model training architectures, and TinyML quantization workflows for **Section 3.2** of Chapter 3.

---

## 1. Section Hierarchy & Structural Overview

```markdown
3.2 Data Gathering, Processing, and Model Development Pipeline
    3.2.1 Phase 1: Raw Telemetry Collection & Ground-Truth Annotation
          3.2.1.1 Edge Streamer Logging Setup (Raw IMU + GPS Telemetry Stream)
          3.2.1.2 Dual Annotation: Mobile Logger App & Synchronized Dashcam Video
    3.2.2 Phase 2: Signal Windowing, Feature Extraction, & Dataset Structuring
    3.2.3 Phase 3: Machine Learning Model Development & Training
          3.2.3.1 Proposed 7-Channel 1D-CNN Architecture Implementation
          3.2.3.2 Baseline Benchmark Classifier (Random Forest Implementation)
          3.2.3.3 Python Training, Loss Functions, & Hyperparameter Optimization
    3.2.4 Phase 4: Model Quantization & ESP32 Embedded Deployment
          3.2.4.1 INT8 Post-Training Quantization (TFLite Converter)
          3.2.4.2 C++ Header Export (model_data.h) & TFLite Micro Firmware Integration
```

### Bibliographic Cross-References
* Master Repository: [[Master_Project_References]]
* Citations to Include:
  * *Wu et al. (2020):* Inertial sensor data collection and Random Forest benchmarking.
  * *Arce-Saenz et al. (2026):* 1D-CNN time-series feature extraction and TinyML deployment.
  * *Eriksson et al. (2008):* Field ground-truth annotation and GPS synchronization.

---

## 2. Detailed Subsection Drafting Guidelines

### 3.2.1 Phase 1: Raw Telemetry Collection & Ground-Truth Annotation

#### 3.2.1.1 Edge Streamer Mode Setup
* **Operating State:** During initial data gathering, the ESP32 acts strictly as a **Raw Telemetry Streamer/Logger** without running onboard ML inference.
* **Sampling Rate:** Continuous sampling at $100\text{ Hz}$ ($10\text{ ms}$ polling interval) for the MPU6050 IMU; $1\text{--}5\text{ Hz}$ for the NEO-6M GPS.
* **Storage / Transmission:** Data logged locally to a microSD card module (SPI) and streamed over Wi-Fi/HTTP to a local server (laptop inside the test vehicle) in CSV format.
* **Raw Log Fields:** `[Timestamp_ms, Ax, Ay, Az, Gx, Gy, Gz, GPS_Lat, GPS_Lon, GPS_Speed, GPS_Time]`.

#### 3.2.1.2 Dual Annotation Strategy (Mobile Logger App + Synchronized Dashcam Video)
To eliminate manual logging delays and physical button bouncing, ground truth is captured using two synchronized sources:

```
[ Dashboard Video Camera (1080p @ 60fps) ]  ──> Captures Visual Evidence of Road Surface
                          │
                  (Timestamp Sync)
                          │
[ Mobile Logger App (Smartphone Taps) ]     ──> Logs [Timestamp, Road_Hazard_Type, Lat, Lon]
                          │
                  (Ground-Truth Matching)
                          │
[ ESP32 Raw Telemetry Stream (CSV) ]        ──> Slices and Labels Signal Windows
```

1. **Mobile Logger App:** A simple touchscreen interface operated by the vehicle passenger. Four discrete buttons are provided: `[POTHOLE]`, `[SPEED BUMP]`, `[ROAD CRACK]`, `[UNEVEN PAVEMENT]`. Tapping a button writes an event entry containing the Unix timestamp and current GPS position.
2. **Synchronized Dashcam Video:** A windshield-mounted camera records the roadway. System clocks across the camera, phone, and ESP32 are synchronized to GPS UTC time before driving.
3. **Offline Label Verification:** A Python verification script displays video frames corresponding to logged button timestamps, allowing the researcher to visually verify the exact moment the front tires struck the hazard and adjust start/end boundaries.

---

### 3.2.2 Phase 2: Signal Windowing, Feature Extraction, & Dataset Structuring
* **Sliding Window Specification:**
  * **Window Length ($W$):** $64\text{ samples} = 0.64\text{ seconds}$ at $100\text{ Hz}$. This duration captures both the initial tire impact and the suspension rebound.
  * **Overlap:** $50\%$ ($32\text{ samples}$ step size) to ensure hazards occurring across window boundaries are captured.
* **Input Matrix Construction (7 Channels):**
  Each window forms a 2D array of shape $(64, 7)$:
  * Channels 1–3: Linear Accelerations ($a_x, a_y, a_z$) in $g$.
  * Channels 4–6: Angular Velocities ($\omega_x, \omega_y, \omega_z$) in $^\circ/\text{s}$.
  * Channel 7: Normalized GPS Velocity $\hat{v} = v_{gps} / 40.0$ ($0.0 \le \hat{v} \le 1.0$).
* **Dataset Balancing & Augmentation:**
  * Class balancing applied to prevent `Normal Driving` from overwhelming hazard classes.
  * Minor jitter and scaling augmentation ($\pm 5\%$) applied to simulate vehicle passenger load variations.

---

### 3.2.3 Phase 3: Machine Learning Model Development & Training

#### 3.2.3.1 Proposed 7-Channel 1D-CNN Architecture
* **Input Layer:** Tensor shape `(None, 64, 7)`.
* **Layer 1 (Conv1D):** 16 filters, kernel size = 3, activation = ReLU, padding = 'same'.
* **Layer 2 (MaxPooling1D):** Pool size = 2 (reduces temporal dimension from 64 to 32).
* **Layer 3 (Conv1D):** 32 filters, kernel size = 3, activation = ReLU, padding = 'same'.
* **Layer 4 (GlobalAveragePooling1D):** Flattens features while minimizing parameter count.
* **Layer 5 (Dense):** 16 units, activation = ReLU, Dropout = 0.2.
* **Output Layer (Dense):** 5 units (Softmax activation):
  1. `Pothole`
  2. `Speed Bump`
  3. `Road Crack`
  4. `Uneven Pavement`
  5. `Normal Driving`

#### 3.2.3.2 Baseline Benchmark Classifier (Random Forest)
* **Feature Extraction for RF:** Time-domain statistical features calculated over the 64-sample window: Mean, Standard Deviation, Peak-to-Peak Amplitude, Root Mean Square (RMS), Skewness, and Vehicle Speed.
* **Configuration:** 100 decision trees, maximum depth = 10, implemented via `scikit-learn`.

#### 3.2.3.3 Training & Optimization Setup
* **Loss Function:** Categorical Cross-Entropy.
* **Optimizer:** Adam ($\text{learning rate} = 0.001$).
* **Data Split:** 70% Training, 15% Validation, 15% Testing.
* **Early Stopping:** Monitored on validation loss with patience = 10 epochs.

---

### 3.2.4 Phase 4: Model Quantization & ESP32 Embedded Deployment

```
[ Keras Trained Model (.h5) ]
              │
      (TFLite Converter)
              │
[ Full-Integer Quantization: INT8 ]  ──> Reduces Size by 75%, Converts FP32 to 8-bit Integer
              │
      (xxd CLI Utility)
              │
[ C Byte Array: model_data.h ]       ──> Static array: const unsigned char g_model[]
              │
      (ESP32 Firmware)
              │
[ TFLite Micro C++ Runtime ]         ──> Allocates Tensor Arena (~25 KB) in ESP32 SRAM
```

1. **Post-Training INT8 Quantization:**
   * Utilizes TensorFlow Lite Converter with a representative dataset generated from training samples.
   * Quantizes weights, activations, and input/output tensors from float32 to int8.
2. **C++ Header Export:**
   * Run command: `xxd -i model_quantized.tflite > model_data.h`.
3. **Firmware Integration:**
   * Instantiate `tflite::MicroInterpreter` inside ESP32 C++ firmware.
   * Pre-allocate a $30\text{ KB}$ byte buffer for the Tensor Arena in internal SRAM.
   * Inference loop runs every 32 samples (every $320\text{ ms}$) in a non-blocking FreeRTOS task.

---

## 3. Checklist for Drafting Section 3.2
* [ ] Clearly describe the division between Phase 1 (offline raw collection) and Phase 4 (onboard edge deployment).
* [ ] Include the 7-channel tensor visualization table.
* [ ] Document the exact hyperparameter table for the 1D-CNN and Random Forest.
* [ ] Link back to [[00_Chapter_3_Master_Overview_Plan]] and [[Master_Project_References]].
