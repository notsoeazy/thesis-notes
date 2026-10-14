---
title: "Real-Time Edge Computing for Road Surface Classification Using Multi-IMU Data and a Hybrid CNN-LSTM Classification Model"
authors:
  - "Luis A. Arce-Saenz"
  - "Luis A. Salazar-Calderón"
  - "Renato Galluzzi"
  - "Javier Izquierdo-Reyes"
  - "Rogelio Bustamante-Bello"
publication_year: 2026
journal_conference: "Sensors (MDPI), Vol. 26, Issue 13, Art. 4078"
doi_url: "https://doi.org/10.3390/s26134078"
tags:
  - research/paper
  - literature-review
  - edge-computing
  - deep-learning
  - cnn-lstm
  - imu
status: read
---

# Real-Time Edge Computing for Road Surface Classification Using Multi-IMU Data and a Hybrid CNN-LSTM Classification Model

## Paper Overview & Abstract Summary
This paper presents a real-time edge computing framework designed to classify road surface conditions using multi-IMU vibration telemetry. Addressing the vulnerabilities of vision-based systems to varying lighting, weather, and camera occlusions, the authors utilize synchronized triaxial accelerometer and gyroscope data from multiple IMUs placed on vehicle sprung and unsprung masses. They design and optimize a hybrid 1D-CNN and LSTM network capable of running on edge computing hardware for low-latency, real-time road condition inference.

## Key Methodology & Hardware Used
- **Sensors Installed:** Multiple 6-DoF Inertial Measurement Units (IMUs) capturing triaxial linear acceleration ($a_x, a_y, a_z$) and triaxial angular velocity ($\omega_x, \omega_y, \omega_z$).
- **Sensor Placement:** Sprung mass (chassis/cabin) and unsprung mass (suspension/wheel assembly).
- **Processing Platform:** Edge computing device configured for real-time onboard inference.
- **Sampling Frequency:** High-rate synchronized inertial sampling (100 Hz to 200 Hz).

## Signal Processing & Algorithms Applied
- **Feature Processing:** Sliding temporal window segmentation with window overlap to capture continuous transient vibrations.
- **Model Architecture:** Hybrid CNN-LSTM network:
  - **1D-CNN Layers:** Extract spatial and local geometric feature maps from vibration spikes across multi-channel IMU inputs.
  - **LSTM (Long Short-Term Memory) Layers:** Capture long-range temporal dependencies and sequential dynamics in vibration wave propagation.
  - **Dense/Softmax Output:** Multi-class classification (e.g., smooth pavement, asphalt distress, cobblestone, potholes, speed bumps).

## Experimental Results & Performance
- **Classification Performance:** Achieves high multi-class macro F1-scores ($>0.92$) across diverse urban road surface profiles.
- **Edge Latency:** Demonstrates sub-second inference latency on edge hardware, verifying feasibility for real-time driver alert and road profiling systems.
- **Robustness:** Validates that multi-sensor inertial fusion is robust against ambient illumination and environmental perturbations.

## Key Insights & Takeaways for TrackSense
- **Strengths to Adopt:**
  - Establishes that combining spatial feature extraction (CNN) with temporal sequence modeling (LSTM) outperforms standalone CNN or traditional ML models on raw sequential vibration slices.
  - Highlights the value of multi-axis fusion ($\text{accel} + \text{gyro}$) over vertical-axis-only detection.
- **Limitations & Gaps Identified:**
  - Hybrid CNN-LSTM architectures require substantial RAM and compute, which exceeds the memory capacity of low-power bare-metal microcontrollers (such as the standard ESP32 SRAM of 520 KB) unless aggressive quantization (INT8) or model pruning is implemented via TinyML.
  - Lacks multi-vehicle crowdsourced GPS clustering to handle road degradation over time and filter out isolated single-vehicle false positives.

## Related Notes
- [[TrackSense System Overview]]
- [[Signal Processing & Filtering Methods]]
- [[Server-Side ML Hazard Classification Architecture]]
- [[Dashboard & Index]]
