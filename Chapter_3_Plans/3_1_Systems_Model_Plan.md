---
title: "Chapter 3: 3.1 System's Model Plan"
type: thesis-plan
status: active
created: 2026-08-28
tags:
  - thesis/methodology
  - chapter-3
  - systems-model
---

# Section 3.1: System's Model Plan & Drafting Guide

This document specifies the exact drafting plan, structural breakdown, architectural diagrams, and mathematical formulations for **Section 3.1 (System's Model)** of Chapter 3.

---

## 1. Section Hierarchy & Structural Overview

```markdown
3.1 System's Model
    3.1.1 General System Overview (3-Tier IoT Architecture: Perception, Intelligence, & Application Layers)
    3.1.2 Hardware Architecture & Physical Setup (Vehicle Edge IoT Unit)
    3.1.3 Software & Algorithmic Architecture
          3.1.3.1 Machine Learning Software & Edge Inference Pipeline
          3.1.3.2 Web GIS Mapping Dashboard & Spatial Processing Architecture
    3.1.4 Applied Mathematical & Computational Formulations
          3.1.4.1 Preprocessing & Digital Filter Equations (HPF, LPF, & Orientation Fusion)
          3.1.4.2 7-Channel Tensor Formulation & Speed Feature Injection
          3.1.4.3 Spatial Deduplication Equation (PostGIS DBSCAN Algorithm)
```

### Bibliographic Cross-References
* Master Repository: [[Master_Project_References]]
* Precedent References to Cite:
  * *Daud et al. (2023):* ESP32 + MPU6050 + GPS vehicular edge deployment.
  * *Arce-Saenz et al. (2026):* Embedded 1D-CNN inference and IMU vibration sensing.
  * *Al-Sabbagh et al. (2023):* DBSCAN spatial clustering for road anomaly deduplication.

---

## 2. Detailed Subsection Drafting Guidelines

### 3.1.1 General System Overview (3-Tier IoT Architecture)
* **Objective:** Establish the foundational system model following the standardized **3-Tier IoT Architecture** (IEEE/ACM standard), dividing the cyber-physical loop into the **Perception Layer**, **Processing & Intelligence Layer**, and **Application Layer**.
* **Diagram:** High-Level 3-Tier Left-to-Right Architecture Flowchart.
* **Tier Definitions:**
  1. **Perception Layer (Hardware & Sensing):** The physical vehicle-mounted edge sensing unit comprising the MPU6050 6-DOF IMU (vibrations and orientation), NEO-6M GPS (geographic coordinates and ground speed), and ESP32 microcontroller powered via a regulated buck converter.
  2. **Processing & Intelligence Layer (Data Processing & Machine Learning):** The computational brain executing digital signal filtering (HPF and LPF) and real-time edge inference via an INT8-quantized **Multi-Channel 1D-CNN** with speed feature injection ($0\text{--}40\text{ km/h}$).
  3. **Application Layer (Software & Web GIS Dashboard):** The user-facing decision platform consisting of the cloud ingestion API, PostGIS DBSCAN spatial deduplication engine, and interactive Leaflet.js Web GIS mapping dashboard for road condition monitoring and maintenance dispatch.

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

#### Section 3.1.1 Paragraph Elaboration Guide (Ready for Thesis Drafting)
> The TrackSense System Model is structured around the standardized **3-Tier Internet of Things (IoT) Architectural Framework**, organizing the cyber-physical system into three cohesive, sequential tiers: the **Perception Layer**, the **Processing and Intelligence Layer**, and the **Application Layer**.
>
> 1. **Perception Layer (Edge Hardware & Sensing):** Serves as the physical sensing foundation of the system. Mounted rigidly to the vehicle chassis within an IP65 weatherproof enclosure, this tier acquires real-world dynamic interactions between the vehicle tires and road anomalies. An MPU6050 6-DOF Inertial Measurement Unit (IMU) continuously samples tri-axial acceleration ($a_x, a_y, a_z$) and rotational velocity ($\omega_x, \omega_y, \omega_z$) at 100 Hz. Concurrently, a NEO-6M GPS module acquires real-time spatial coordinates (latitude and longitude) and vehicle ground speed ($v_{gps}$). An ESP32 microcontroller manages deterministic sensor polling and orchestrates cellular telemetry transmission through an onboard SIM7600 LTE Cat-4 modem.
>
> 2. **Processing and Intelligence Layer (Data Processing & Machine Learning):** Operates as the computational intelligence engine. To mitigate vehicle engine vibrations and static gravity offsets, the raw telemetry stream undergoes digital high-pass and low-pass filtering before being partitioned into 64-sample sliding windows (0.64 seconds at 100 Hz). The system integrates the current vehicle speed directly as a dedicated 7th input channel alongside the 6-axis IMU readings, forming a $[64 \times 7]$ tensor. This tensor is fed into a lightweight **Multi-Channel 1D Convolutional Neural Network (1D-CNN)** running locally on the ESP32 via TensorFlow Lite for Microcontrollers (TFLite Micro). By learning spatial-temporal vibration signatures across varying speed tiers ($0\text{ to }40\text{ km/h}$), this layer accurately classifies road anomalies into discrete hazard types (*Pothole*, *Speed Bump*, *Road Crack*, *Uneven Pavement*, or *Normal Driving*).
>
> 3. **Application Layer (Software & Web GIS Dashboard):** Represents the user-facing operational interface connecting automated edge detection to human road management workflows. Validated hazard events transmitted wirelessly over LTE are ingested into a cloud database running PostgreSQL with PostGIS extensions. A Density-Based Spatial Clustering of Applications with Noise (**DBSCAN**) algorithm automatically aggregates repeated detections of the same physical road hazard into consolidated map markers with calculated confidence scores. These aggregated hazards are rendered on an interactive **Web GIS Dashboard** built with Leaflet.js, featuring color-coded severity markers and density heatmaps. Road maintenance personnel and municipal engineers utilize this interface to assess road degradation, prioritize repair interventions, and update maintenance tracking statuses (*Reported*, *Under Review*, *Repaired*), thereby completing the closed-loop system as repaired roads return to baseline smooth conditions.

---

### 3.1.2 Hardware Architecture & Physical Setup
* **Objective:** Present the edge unit hardware design, electrical connections, sensor positioning, and chassis mounting setup.
* **Key Components Table:**
  * **MCU:** ESP32-WROOM-32 (Dual-core 240 MHz, 520 KB SRAM, 4 MB Flash).
  * **IMU:** MPU6050 6-DOF (3-axis accelerometer $\pm 8g$, 3-axis gyroscope $\pm 1000^\circ/\text{s}$, sampled at 100 Hz via I2C).
  * **GPS Module:** NEO-6M (Position accuracy 2.5m CEP, ground speed $v_{gps}$ updated via NMEA RMC sentences over UART at 1–5 Hz).
  * **Cellular Modem:** SIM7600 LTE Cat-4 Module (AT commands over UART for MQTT/HTTPS JSON payload delivery).
  * **Power Supply:** LM2596 12V-to-5V Step-Down Buck Converter wired to vehicle accessory power + backup lithium-ion buffer.
* **Physical Mounting Configuration:** Rigidly affixed to the passenger vehicle chassis/cabin floor in a waterproof IP65 enclosure to capture coupled vehicle vibration while shielding components from water and road debris.

```mermaid
flowchart LR
    V[Vehicle 12V Power] --> B[12V-to-5V Buck Converter]
    B --> ESP[ESP32 Microcontroller]
    
    IMU[MPU6050 6-DOF IMU] -- "I2C Bus (100 Hz)" --> ESP
    GPS[NEO-6M GPS] -- "UART NMEA (1-5 Hz)" --> ESP
    
    ESP -- "UART AT Commands" --> LTE[SIM7600 LTE Modem]
    LTE -- "Cellular Telemetry (MQTT/HTTP)" --> Cloud[(Cloud Server Database)]
```

---

### 3.1.3 Software & Algorithmic Architecture

#### 3.1.3.1 Machine Learning Software & Edge Inference Pipeline
* **Design Strategy:** Explain the end-to-end TinyML lifecycle:
  1. *Data Windowing:* 64-sample sliding buffer (0.64s duration at 100 Hz) with 50% overlap.
  2. *Speed Injection:* Concatenating current vehicle speed ($v_{gps}$) as the 7th channel to form a $[64 \times 7]$ tensor.
  3. *Offline Training:* Python implementation using TensorFlow/Keras to train the 7-channel 1D-CNN alongside a Random Forest baseline.
  4. *Quantization:* Post-training quantization from 32-bit floating-point (FP32) to 8-bit integer (INT8) using TensorFlow Lite Converter.
  5. *Edge Deployment:* Exporting the model into a C byte array (`model_data.h`) and running local inference on the ESP32 using the TFLite Micro interpreter.

```mermaid
flowchart TD
    A[Raw 100 Hz IMU Stream] --> B["Sliding Window Buffer (64 Samples = 0.64s)"]
    C[NEO-6M GPS Module] -->|"Vehicle Speed v_gps"| D["7th Channel Speed Feature Injection"]
    B --> E["Input Tensor Shape: [1, 64, 7]"]
    D --> E
    
    subgraph OFFLINE_TRAINING["Offline Model Development (Python)"]
        E --> F["Train 7-Channel 1D-CNN (TensorFlow)"]
        E --> G["Train Random Forest Baseline (scikit-learn)"]
        F --> H["INT8 Post-Training Quantization (TFLite)"]
        H --> I["Export C Header: model_data.h"]
    end

    subgraph EDGE_INFERENCE["ESP32 Firmware Deployment"]
        I --> J["TFLite Micro C++ Interpreter"]
        J --> K{Predicted Class Probability}
        K -- Hazard (Pothole/Crack/Uneven) --> L["Queue Payload for LTE Transmission"]
        K -- Normal Driving / Speed Bump --> M[Discard Window Buffer]
    end
```

#### 3.1.3.2 Web GIS Mapping Dashboard & Spatial Processing Architecture
* **Design Strategy:** Detail the server-side ingestion and visualization pipeline:
  1. *Payload Ingestion:* REST API endpoint receives JSON telemetry payloads containing `[device_id, timestamp, latitude, longitude, speed, class, severity]`.
  2. *Spatial Database Storage:* Stored in a PostgreSQL database with PostGIS spatial extensions.
  3. *PostGIS DBSCAN Clustering:* Groups reports within a spatial distance $\epsilon$ into unified hazard centroids with confidence scores calculated from detection frequency.
  4. *Web GIS Visualization:* Leaflet.js frontend renders color-coded hazard markers, density heatmaps, and provides status toggle controls (`Reported`, `Under Review`, `Repaired`).

```mermaid
flowchart TD
    A[SIM7600 Edge Telemetry] -->|"HTTPS JSON Post"| B[Cloud REST API Backend]
    B --> C[(PostgreSQL + PostGIS Database)]
    
    subgraph SPATIAL_ENGINE["Cloud Spatial Aggregation Engine"]
        C --> D["ST_ClusterDBSCAN (eps=10m, minpoints=3)"]
        D --> E["Centroid Calculation & Confidence Scoring"]
        E --> F[Consolidated Hazard Cluster Table]
    end

    subgraph WEB_GIS["Interactive Web GIS Dashboard (Leaflet.js)"]
        F --> G["Severity Pins & Dynamic Heatmap Layer"]
        G --> H["Road Maintenance Management Interface"]
        H -->|"Update Status: Repaired / Verified"| C
    end
```

---

### 3.1.4 Applied Mathematical & Computational Formulations (Option A)

#### 3.1.4.1 Preprocessing & Digital Filter Equations
1. **High-Pass Filter (HPF) for Static Gravity Removal:**
   Removes the constant $1g$ ($9.81\text{ m/s}^2$) gravitational acceleration and low-frequency body tilt:
   $$\alpha = \frac{RC}{RC + \Delta t} = \frac{1}{1 + 2\pi f_c \Delta t}$$
   $$a_{z, \text{HPF}}[k] = \alpha \cdot \left( a_{z, \text{HPF}}[k-1] + a_{z, \text{raw}}[k] - a_{z, \text{raw}}[k-1] \right)$$
   *(Cut-off frequency $f_c = 0.5\text{ Hz}$, sampling interval $\Delta t = 0.01\text{ s}$)*.

2. **Low-Pass Filter (LPF) for Engine & Acoustic Noise Stripping:**
   Attenuates high-frequency engine vibration and chassis acoustic noise:
   $$a_{z, \text{filtered}}[k] = \beta \cdot a_{z, \text{HPF}}[k] + (1 - \beta) \cdot a_{z, \text{filtered}}[k-1]$$
   *(Where $\beta = \frac{2\pi f_c \Delta t}{1 + 2\pi f_c \Delta t}$, cut-off frequency $f_c = 15\text{ Hz}$)*.

3. **Complementary Filter for Dynamic Tilt Fusion:**
   Computes Pitch ($\theta$) and Roll ($\phi$) angles to separate tilt forces from dynamic impact:
   $$\theta[k] = 0.98 \cdot (\theta[k-1] + \omega_y[k] \Delta t) + 0.02 \cdot \arctan\left(\frac{a_x[k]}{\sqrt{a_y[k]^2 + a_z[k]^2}}\right)$$

#### 3.1.4.2 7-Channel Tensor Formulation & Speed Feature Injection
The input tensor to the 1D-CNN is a 2D matrix $\mathbf{X} \in \mathbb{R}^{64 \times 7}$ over 64 time samples:
$$\mathbf{X} = \begin{bmatrix} 
a_x[1] & a_y[1] & a_z[1] & \omega_x[1] & \omega_y[1] & \omega_z[1] & \hat{v}[1] \\
a_x[2] & a_y[2] & a_z[2] & \omega_x[2] & \omega_y[2] & \omega_z[2] & \hat{v}[2] \\
\vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \vdots \\
a_x[64] & a_y[64] & a_z[64] & \omega_x[64] & \omega_y[64] & \omega_z[64] & \hat{v}[64]
\end{bmatrix}$$
Where the normalized speed feature $\hat{v}[k]$ is defined relative to the maximum operational speed ($v_{\max} = 40\text{ km/h}$):
$$\hat{v}[k] = \frac{v_{gps}[k]}{v_{\max}} \quad \text{for } v_{gps} \le 40\text{ km/h}$$

#### 3.1.4.3 Spatial Deduplication Equation (PostGIS DBSCAN Algorithm)
To cluster multiple detections $p_i = (\text{lat}_i, \text{lon}_i)$ of the same hazard from multiple trips:
$$N_{\epsilon}(p_i) = \{ p_j \in D \mid \text{Distance}_{\text{Haversine}}(p_i, p_j) \le \epsilon \}$$
* Condition for cluster formation: $|N_{\epsilon}(p_i)| \ge \text{MinPts}$
* TrackSense parameters: Spatial radius $\epsilon = 10\text{ meters}$, $\text{MinPts} = 3$ detections.
* Centroid coordinates $(\bar{\lambda}, \bar{\varphi})$ for clustered hazard display:
  $$\bar{\lambda} = \frac{1}{|C|} \sum_{p \in C} \text{lat}_p, \quad \bar{\varphi} = \frac{1}{|C|} \sum_{p \in C} \text{lon}_p$$

---

## 3. Checklist for Drafting Section 3.1
* [ ] Verify that all 4 Mermaid diagrams are rendered in the final document.
* [ ] Ensure all Peopleware references remain generic (*System Admins, Road Maintenance Personnel, Field Crews, Drivers*).
* [ ] Cross-check that the math equations in 3.1.4 match the exact parameters used in the implementation.
* [ ] Link section back to [[00_Chapter_3_Master_Overview_Plan]] and [[Master_Project_References]].
