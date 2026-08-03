---
title: Firmware Design & FreeRTOS Logic
type: architecture
status: active
tags:
  - firmware/dsp
  - architecture
---

# Firmware Design & FreeRTOS Task Allocation

To maintain strict real-time sampling without losing GPS frames or cellular connection packets, ESP32 dual-core capabilities are exploited using FreeRTOS tasks.

---

## 1. Dual-Core Task Allocation Architecture

```mermaid
graph TD
    subgraph ESP32 Dual Core Architecture
        subgraph Core 0 : Real-Time DSP Task
            T1[100Hz IMU Polling] --> T2[Digital High/Low-Pass Filter]
            T2 --> T3[Z-Peak & Gyro Cross Validation]
            T3 --> T4{Pothole Triggered?}
            T4 -- Yes --> Q[(FreeRTOS Hazard Queue)]
        end

        subgraph Core 1 : I/O & Cloud Communications
            G1[5Hz GPS NMEA Reader] --> Q2[(Buffer Queue)]
            Q --> C1[Assemble Telemetry JSON]
            Q2 --> C1
            C1 --> C2[SIM7600 Cellular MQTT/HTTPS Upload]
            C2 --> C3[SD Card Failover Backup Log]
        end
    end
```

---

## 2. Telemetry Payload Structure (JSON)

When a hazard event is validated on Core 0, a telemetry struct is pushed into the `HazardQueue` and transmitted by Core 1:

```json
{
  "device_id": "TRACKSENSE_DEV_01",
  "timestamp": "2026-08-03T13:45:12Z",
  "location": {
    "latitude": 13.14321,
    "longitude": 123.73892,
    "altitude_m": 24.5
  },
  "telemetry": {
    "speed_kmh": 42.8,
    "z_acceleration_peak_g": 3.42,
    "pitch_deg": -1.2,
    "roll_deg": 0.4
  },
  "hazard_classification": {
    "type": "pothole",
    "severity": "medium",
    "confidence_score": 0.91
  }
}
```

---

## 3. Related Notes
- [[Hardware Architecture & Wiring]]
- [[Signal Processing & Filtering Methods]]
- [[Cloud Backend & GIS Dashboard]]
- [[Dashboard & Index]]
