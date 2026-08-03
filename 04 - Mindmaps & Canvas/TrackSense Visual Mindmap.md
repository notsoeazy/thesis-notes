---
title: TrackSense Visual Mindmap & System Hierarchy
type: mindmap
tags:
  - mindmap
  - visual
---

# TrackSense System Mindmap & Visual Map

Below is the interactive Mermaid mindmap diagram visualizing the complete TrackSense IoT Road Hazard Detection Architecture:

```mermaid
mindmap
  root((TrackSense System))
    Hardware Embedded System
      ESP32 Microcontroller
        Dual Core Xtensa 240MHz
        FreeRTOS Task Queues
      Inertial Measurement Unit IMU
        MPU6050 6 DOF
        3 Axis Accel 3 Axis Gyro
      Localization GPS
        NEO 6M Module
        5Hz NMEA Telemetry
      Cellular LTE Communication
        SIM7600 Module
        MQTT HTTPS Transmission
      Power Management
        LM2596 12V to 5V Buck
        TP4056 18650 Li ion UPS
    Firmware DSP & Logic
      Noise Filtering
        Butterworth HPF 0 5Hz
        Low Pass Filter 20Hz
      Orientation Alignment
        Complementary Kalman Filter
        Pitch Roll Compensation
      Hazard Validation Logic
        Speed Scaled Threshold Tv
        Z Axis Peak Detection
        Pitch Roll Cross Validation
    Cloud Backend Service
      API & Stack
        Ruby on Rails REST API
        Docker Containers
      Spatial Processing
        PostgreSQL PostGIS
        DBSCAN Clustering 3m radius
    Web GIS Dashboard
      Interactive Map
        Leaflet js OpenStreetMap
        Color Coded Hazard Markers
      LGU Analytics
        Road Repair Priority Ranking
        Export PDF CSV Reports
```

---

## Related Notes & Canvas File
- Native Obsidian Canvas File: `04 - Mindmaps & Canvas/TrackSense Mindmap.canvas`
- [[Dashboard & Index]]
- [[TrackSense System Overview]]
