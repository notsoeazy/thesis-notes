---
title: TrackSense System Overview
type: research
status: active
tags:
  - thesis/topic
  - overview
---

# TrackSense: An IoT-Based Road Hazard Detection and Mapping System

## 1. Background & Problem Context
In regions such as the Bicol region, heavy rainfall and localized flooding rapidly degrade road surfaces, producing hazardous potholes, severe cracks, depressions, and uneven pavement. 

Current monitoring by Local Government Units (LGUs) relies heavily on manual physical inspections or reactive citizen complaints. This results in:
- Delayed repair response times.
- Increased risk of vehicular accidents and damage.
- Higher long-term infrastructure repair costs due to unaddressed minor damage worsening over time.

**TrackSense** addresses this gap by creating an automated, low-cost vehicle-mounted IoT device that detects abnormal road vibrations in real time, filters out normal driving dynamics, localizes hazards via GPS, and feeds data into a centralized GIS mapping platform for LGUs.

```mermaid
flowchart LR
    A[Vehicle Motion] --> B[MPU6050 IMU Sensor]
    B --> C[ESP32 On-Board DSP Filter]
    C --> D[Z-Peak & Gyro Validation]
    D --> E[NEO-6M GPS Location Tagging]
    E --> F[SIM7600 Cellular Telemetry Upload]
    F --> G[Cloud PostGIS Database]
    G --> H[LGU Web GIS Dashboard]
```

---

## 2. Research Questions
1. How can embedded sensors with signal processing be used to detect road hazards such as potholes, cracks, and uneven pavement?
2. How can noise-reduction filters be implemented to isolate clean telemetry from raw driving vibrations?
3. How can GPS technology and IoT communication reliably transmit validated telemetry to a centralized cloud database?
4. How can a web dashboard visualize reported hazards to assist local government units in road maintenance planning?
5. What level of detection accuracy can be achieved by the developed system under actual road conditions?

---

## 3. Core Objectives
- **Hardware Integration:** Build a vehicle-mounted microcontroller system combining ESP32, MPU6050 IMU, NEO-6M GPS, and SIM7600 LTE module.
- **On-Board Firmware DSP:** Implement digital filtering directly in ESP32 firmware for real-time noise reduction.
- **Algorithmic Validation:** Apply Z-axis thresholding combined with Pitch/Roll rotational cross-validation to eliminate false positives from turns, speed bumps, and vehicle sway.
- **Cloud Transmission:** Establish cellular telemetry transfer for live hazard logging.
- **GIS Web Dashboard:** Develop an interactive LGU dashboard with hazard clustering, heatmaps, and severity indicators.
- **Field Evaluation:** Test precision, recall, false-positive rate, and telemetry latency under real local driving conditions.

---

## 4. Key Links
- [[Signal Processing & Filtering Methods]]
- [[Road Hazard Classification Criteria]]
- [[Hardware Architecture & Wiring]]
- [[Firmware Design & FreeRTOS Logic]]
- [[Cloud Backend & GIS Dashboard]]
- [[Dashboard & Index]]
