---
title: Phase Roadmap & Methodology
type: implementation
status: active
tags:
  - thesis/roadmap
---

# TrackSense Implementation Roadmap & Research Methodology

The study follows a 6-phase engineering design methodology:

```mermaid
flowchart TD
    P1[Phase 1: Hardware Bench Testing & Calibration] --> P2[Phase 2: Data Collection & Baseline Telemetry]
    P2 --> P3[Phase 3: Firmware DSP & Hazard Detection Logic]
    P3 --> P4[Phase 4: Cloud Backend & Cellular Transmission]
    P4 --> P5[Phase 5: Web GIS Dashboard Development]
    P5 --> P6[Phase 6: Field Evaluation & Accuracy Verification]
```

---

## Phase 1: System Hardware Design & Bench Testing
- Component acquisition (ESP32, MPU6050, NEO-6M, SIM7600).
- Circuit wiring & power regulation verification on benchtop.
- Sensor calibration (I2C communication, zero-g calibration for MPU6050).

## Phase 2: Controlled Data Collection & Baseline Telemetry
- Enclose hardware in a rugged, vibration-isolated vehicle mount box.
- Mount on test vehicle.
- Conduct driving runs over known test tracks:
  - Smooth asphalt / concrete.
  - Known artificial potholes.
  - Standard speed bumps.
  - Gravel / uneven road surfaces.
- Log raw un-filtered binary/CSV telemetry to SD card at 100Hz.

## Phase 3: Firmware DSP & Hazard Detection Logic
- Implement Butterworth High-Pass / Low-Pass filters in C++ firmware.
- Tune Z-axis acceleration threshold ($T(v)$) against vehicle speed.
- Develop Pitch/Roll cross-validation state machine.

## Phase 4: Cloud Backend & Cellular Transmission
- Setup Ruby on Rails REST API + PostgreSQL / PostGIS in Docker container.
- Establish SIM7600 cellular connection for MQTT / HTTPS JSON payload transmission.
- Implement PostGIS DBSCAN spatial clustering for duplicate hazard merging.

## Phase 5: Web GIS Dashboard Development
- Build Leaflet.js interactive map frontend.
- Render hazard pins, cluster heatmaps, and filtering controls.
- Integrate LGU maintenance status management workflow.

## Phase 6: Field Evaluation & Accuracy Verification
- Deploy system across diverse local road networks (asphalt, concrete, flood-damaged sections).
- Calculate Precision, Recall, F1-Score, and False Positive Rate against ground truth manual inspection.
- Measure end-to-end telemetry latency and LGU user usability feedback.

---

## Related Notes
- [[TrackSense System Overview]]
- [[Testing & Validation Metrics]]
- [[Dashboard & Index]]
