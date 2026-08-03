---
title: Road Hazard Classification Criteria
type: research
status: active
tags:
  - algorithm
  - hazard/classification
---

# Road Hazard Classification Criteria & Vibration Signatures

To distinguish potholes from other surface features (speed bumps, expansion joints, uneven pavement, and sharp turns), the system analyzes time-domain and frequency-domain characteristics of IMU signals.

---

## 1. Feature Signatures Matrix

| Hazard / Road Feature | Z-Axis Accel Signature ($a_z$) | Pitch ($\theta$) Signature | Roll ($\phi$) Signature | Duration ($\Delta t$) | Severity Calculation |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Pothole** | Sudden negative drop (tire falls in) followed by sharp positive spike (impact on rim/far edge) | Minor transient pitch tilt | Low | Short (< 200 ms) | Peak-to-Peak Z Acceleration ($\Delta a_z$) |
| **Speed Bump** | Smooth positive elevation peak followed by smooth negative descent | Symmetrical pitch up then pitch down | Low | Long (500 ms - 1500 ms) | Duration & Peak $a_z$ |
| **Road Crack / Joint** | High-frequency, low-amplitude vibration burst | Near Zero | Near Zero | Very Short (< 80 ms) | Frequency energy above 15 Hz |
| **Uneven Pavement** | Continuous medium-amplitude Z-axis fluctuation | Variable | Variable | Sustained (> 2000 ms) | Standard Deviation ($\sigma_z$) over sliding 2s window |
| **Vehicle Turn / Lane Change** | Low Z-axis impact | Minor pitch shift | High Roll Rate ($\omega_x > 25^\circ/s$) | 1000 ms - 4000 ms | Discarded as Non-Hazard |

---

## 2. Threshold Calibration Table

- **Low Severity Pothole:** Z-peak spike $1.5g \le |a_{z, true}| < 2.5g$
- **Medium Severity Pothole:** Z-peak spike $2.5g \le |a_{z, true}| < 4.0g$
- **High Severity Pothole:** Z-peak spike $|a_{z, true}| \ge 4.0g$

---

## 3. Related Notes
- [[TrackSense System Overview]]
- [[Signal Processing & Filtering Methods]]
- [[Dashboard & Index]]
