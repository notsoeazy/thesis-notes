---
title: Hardware Architecture & Wiring
type: architecture
status: active
tags:
  - hardware/component
  - architecture
---

# Hardware Architecture & Component Wiring

The TrackSense hardware system is an edge sensing unit mounted rigidly on the chassis/frame of a vehicle.

---

## 1. Hardware Bill of Materials (BOM)

| Component | Part / Model | Function | Key Specifications |
| :--- | :--- | :--- | :--- |
| **Microcontroller** | ESP32-WROOM-32U | Main MCU & Edge Processing | Dual-core Xtensa 240MHz, 520KB SRAM, FreeRTOS |
| **IMU Sensor** | MPU6050 (or LSM6DSOX) | Vibration & Inertial Motion | 3-axis accel ($\pm 16g$), 3-axis gyro ($\pm 2000^\circ/s$), I2C |
| **Localization** | NEO-6M / NEO-8M | GPS Location & Speed | 5Hz update rate, NMEA protocol, UART |
| **Cellular Modem** | SIM7600G-H / SIM800L | Cloud Telemetry Data Upload | LTE Cat-4 / GSM, AT Commands, UART |
| **Power Converter** | LM2596 / MP1584 Buck | Step Down Vehicle 12V to 5V | 12V DC input to 5V 3A DC output |
| **Battery Backup** | 18650 Li-ion + TP4056 | Uninterruptible Power Supply | Keeps system active during ignition restart |

---

## 2. Hardware Wiring Diagram

```mermaid
graph TD
    subgraph Power Subsystem
        V[Vehicle 12V Port] --> B[LM2596 Buck Converter 5V]
        B --> UPS[TP4056 + 18650 Battery]
        UPS --> MCU_PWR[ESP32 VIN / GND]
    end

    subgraph Sensor & Communication Microcontroller
        ESP32[ESP32 Microcontroller]
        MPU[MPU6050 IMU Sensor]
        GPS[NEO-6M GPS Module]
        LTE[SIM7600 LTE Modem]

        MPU -- I2C: SDA GPIO21 / SCL GPIO22 --> ESP32
        GPS -- UART1: TX->GPIO16 / RX->GPIO17 --> ESP32
        LTE -- UART2: TX->GPIO4 / RX->GPIO2 --> ESP32
    end
```

---

## 3. Related Notes
- [[TrackSense System Overview]]
- [[Firmware Design & FreeRTOS Logic]]
- [[Dashboard & Index]]
