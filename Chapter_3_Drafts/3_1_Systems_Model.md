---
title: "3.1 System's Model"
type: thesis-draft
status: active
chapter: 3
section: 3.1
created: 2026-08-28
tags:
  - thesis/draft
  - methodology
  - system-model
  - architecture
  - tinyml
  - iot
---

# 3.1 System's Model

This section establishes the architectural blueprint, physical instrumentation, algorithmic pipeline, and mathematical formulations of the TrackSense system. TrackSense is an edge-intelligent Cyber-Physical System (CPS) engineered to detect, classify, and geographically map roadway surface anomalies in real time. The system operates within an urban speed envelope of $0\text{ to }40\text{ km/h}$, transforming opportunistic vehicular motion into actionable municipal road maintenance intelligence.

---

## 3.1.1 General System Overview (3-Tier IoT Architectural Framework)

The architectural model of TrackSense is organized around the standardized **3-Tier Internet of Things (IoT) Framework** [1], dividing the end-to-end data acquisition and decision-making pipeline into three sequential tiers: the **Perception Layer**, the **Processing and Intelligence Layer**, and the **Application Layer**. Fig. 3.1 illustrates this three-tier topology and the closed-loop feedback path connecting automated edge detection to physical municipal road rehabilitation.

```mermaid
flowchart LR
    subgraph PL["1. PERCEPTION LAYER (Edge Hardware)"]
        direction TB
        H1["Vehicle Edge Sensing Module"]
        H2["• MPU6050 6-DOF IMU (100 Hz Vibrations)"]
        H3["• NEO-6M GNSS Receiver (5 Hz Position & Speed)"]
        H4["• ESP32 Dual-Core MCU & SIM7600 LTE Modem"]
        H5["• 12V-to-5V Automotive Buck Converter + 18650 Buffer"]
        H1 --- H2 --- H3 --- H4 --- H5
    end

    subgraph IL["2. PROCESSING & INTELLIGENCE LAYER (TinyML)"]
        direction TB
        S1["Signal Conditioning & Edge Classification"]
        S2["• Digital Filtering (HPF fc=0.5 Hz, LPF fc=15 Hz)"]
        S3["• 64-Sample Windowing (0.64s @ 50% Stride)"]
        S4["• ZOH Multi-Rate Speed Feature Injection"]
        S5["• INT8-Quantized Multi-Channel 1D-CNN"]
        S1 --- S2 --- S3 --- S4 --- S5
    end

    subgraph AL["3. APPLICATION LAYER (Cloud & Web GIS)"]
        direction TB
        P1["Municipal Decision & Visualization Platform"]
        P2["• Cloud REST Telemetry Ingestion API"]
        P3["• PostGIS DBSCAN Spatial Deduplication Engine"]
        P4["• Interactive Leaflet.js Web GIS Dashboard"]
        P5["• Work-Order Maintenance Dispatch Interface"]
        P1 --- P2 --- P3 --- P4 --- P5
    end

    PL -->|"Raw Telemetry (Vibrations, GPS, Velocity)"| IL
    IL -->|"Event Telemetry (High-Confidence Anomalies via LTE)"| AL
    AL -.->|"Closed-Loop Feedback: Road Maintenance & Repairs"| PL
```
*Fig. 3.1. Three-tier Internet of Things (IoT) system architecture of TrackSense.*

### 1. Perception Layer (Edge Sensing & Instrumentation)
The Perception Layer forms the physical foundation of the system, mounted rigidly within the test vehicle chassis inside an IP65-rated weatherproof enclosure. This layer is responsible for acquiring physical vehicle-road dynamic interactions and satellite navigation signals with deterministic timing. 

An MPU6050 6-DOF Inertial Measurement Unit (IMU) continuously samples tri-axial linear acceleration ($a_x, a_y, a_z$) and tri-axial angular rate ($\omega_x, \omega_y, \omega_z$) at a hardware-timed frequency of $100\text{ Hz}$ ($\Delta t = 10\text{ ms}$) over a Fast-Mode $\text{I}^2\text{C}$ bus. Concurrently, a NEO-6M Global Navigation Satellite System (GNSS) receiver acquires geographic coordinates (latitude $\lambda$, longitude $\varphi$) and ground velocity ($v_{gps}$) at $5\text{ Hz}$ over a hardware UART interface operating at $38,400\text{ bps}$. Primary system power is derived from the vehicle's $12\text{V}$ auxiliary electrical network through an LM2596 step-down buck converter, supplemented by an internal $18650$ lithium-ion buffer battery to guarantee uninterrupted operation during engine cranking and voltage dropouts [1].

### 2. Processing & Intelligence Layer (Edge Processing & TinyML Engine)
The Processing and Intelligence Layer serves as the computational core, executing onboard the ESP32 dual-core microcontroller (Xtensa LX6 @ $240\text{ MHz}$) using FreeRTOS. Rather than offloading high-bandwidth raw vibration streams to the cloud—which incurs unsustainable cellular transmission costs and latency—inference is executed locally at the edge using Tiny Machine Learning (TinyML) [2].

Raw sensor streams undergo digital signal conditioning: a High-Pass Filter ($f_c = 0.5\text{ Hz}$) dynamically decouples static gravitational bias ($1g$) and terrain road grades, while a Low-Pass Filter ($f_c = 15.0\text{ Hz}$) attenuates engine acoustic vibrations. Cleaned kinematic signals are buffered into sliding temporal windows of $N = 64\text{ samples}$ ($0.64\text{ seconds}$) with a $50\%$ stride ($S = 32\text{ samples} = 320\text{ ms}$). To overcome velocity-induced vibration distortions across the urban operating envelope ($0\text{ to }40\text{ km/h}$), instantaneous vehicle velocity is injected as an explicit 7th feature channel alongside the six IMU axes using a Zero-Order Hold (ZOH) latching mechanism. 

The resulting $[64 \times 7]$ tensor is fed into an INT8-quantized **Multi-Channel 1D Convolutional Neural Network (1D-CNN)** running within a static $28\text{ KB}$ Tensor Arena via TensorFlow Lite for Microcontrollers (TFLite Micro) on Core 1. The model classifies road surfaces into five discrete categories: *Pothole*, *Speed Bump*, *Road Crack*, *Uneven Road*, or *Normal Road*. Windows classified as normal driving are discarded locally, while detections meeting an anomaly confidence threshold of $P(\text{hazard}) \ge 0.75$ trigger transmission over the SIM7600 LTE cellular modem.

### 3. Application Layer (Cloud Analytics & Municipal Web GIS)
The Application Layer provides the decision-support interface connecting automated vehicular sensing to municipal road asset management. A cloud-hosted REST API ingests lightweight JSON anomaly payloads delivered via cellular LTE. Ingested records are stored in a relational PostgreSQL database equipped with PostGIS spatial extensions.

Because multiple test runs or multiple instrumented vehicles traversing the same roadway generate redundant detections of a single physical defect, a Density-Based Spatial Clustering of Applications with Noise (**DBSCAN**) algorithm groups spatial coordinates within a radius of $\epsilon = 10\text{ meters}$ ($\text{MinPts} = 3$). This spatial aggregation calculates a unified geographic centroid and an empirical confidence score for each defect cluster [3]. 

The deduplicated road condition data is visualized through a municipal **Web GIS Dashboard** built with Leaflet.js. The interface renders interactive, color-coded hazard markers, dynamic defect density heatmaps, and pavement roughness profiles. Municipal public works engineers utilize the platform to inspect defect locations, evaluate surface deterioration severity, and manage maintenance work orders through an interactive status toggle (*Reported*, *Under Review*, *Repaired*). Once road maintenance crews execute physical asphalt patching, subsequent vehicle passes register the rehabilitated segment as smooth pavement, completing the closed-loop cyber-physical lifecycle [4].

---

## 3.1.2 Hardware Architecture & Physical Instrumentation Setup

The physical hardware architecture of the TrackSense edge IoT unit is designed to meet strict automotive constraints: deterministic high-frequency sensor acquisition, resilience against supply voltage transients, low thermal dissipation, and rigid mechanical attachment.

Fig. 3.2 details the physical interconnects, communication buses, and power distribution topology among the hardware modules.

```mermaid
flowchart LR
    subgraph POWER_DOMAIN["Power Supply Subsystem"]
        VCC_IN["Vehicle 12V DC Auxiliary Supply (11.8V – 14.4V)"] --> BUCK["LM2596 Step-Down Buck Converter (12V to 5V @ 3A)"]
        BUCK --> CHG["TP4056 Li-Ion Charger & Boost Protection"]
        BAT["18650 Li-Ion Backup Battery (3.7V, 2600 mAh)"] <--> CHG
        CHG -->|"Regulated 5.0V VCC"| RAILS["5V / 3.3V Power Rail Distribution"]
    end

    subgraph MCU_DOMAIN["Processing & Communication Core"]
        RAILS --> ESP["ESP32-WROOM-32 Microcontroller (Xtensa Dual-Core @ 240 MHz)"]
        RAILS --> MODEM["SIM7600 LTE Cat-4 Cellular Modem"]
        
        ESP <-->|"UART 1 (115,200 bps, AT Commands)"| MODEM
        MODEM <-->|"RF Cellular Link"| CELL_ANT["External High-Gain LTE Antenna"]
    end

    subgraph SENSOR_DOMAIN["Perception Sensor Cluster"]
        RAILS --> IMU["MPU6050 6-DOF IMU (Accelerometer & Gyroscope)"]
        RAILS --> GPS["NEO-6M GNSS Receiver"]
        
        IMU <-->|"I2C Fast-Mode (400 kHz, Addr 0x68)"| ESP
        IMU -->|"GPIO 19 (100 Hz Hardware Timer INT)"| ESP
        GPS -->|"UART 2 (38,400 bps, $GPRMC @ 5 Hz)"| ESP
        GPS <-->|"RF Satellite Link"| GPS_ANT["Active Ceramic GPS Antenna"]
        
        ESP <-->|"SPI Bus (10 MHz)"| SD["MicroSD Card Module (Raw Data Backup)"]
    end
```
*Fig. 3.2. Hardware interconnect, communication bus topology, and power distribution architecture.*

### 3.1.2.1 Component Specifications and Electrical Characteristics
Table 3.1 details the engineering specifications, operational interfaces, and functional roles of each component within the vehicle edge unit.

*TABLE 3.1. Hardware Component Specifications and Interconnect Standards.*
| Subsystem | Component Part | Interface / Bus Standard | Operating Parameters | Functional Role in System |
| :--- | :--- | :--- | :--- | :--- |
| **Microcontroller** | ESP32-WROOM-32D | Dual Xtensa 32-bit LX6 | $240\text{ MHz}$, $520\text{ KB}$ SRAM, $4\text{ MB}$ Flash | Real-time FreeRTOS scheduling, sensor polling, TinyML inference |
| **Inertial Sensor** | MPU6050 6-DOF IMU | $\text{I}^2\text{C}$ Fast-Mode ($400\text{ kHz}$) | $\pm 8g$ accel, $\pm 1000^\circ/\text{s}$ gyro, $f_s = 100\text{ Hz}$ | High-frequency kinematic shock and rotational vibration sensing |
| **Positioning** | u-blox NEO-6M GNSS | Hardware UART 2 | $38,400\text{ bps}$, $5\text{ Hz}$ update, $2.5\text{ m}$ CEP | Geographic localization ($\lambda, \varphi$), speed ($v_{gps}$), and UTC sync |
| **Cellular Uplink** | SIMCom SIM7600 | Hardware UART 1 | $115,200\text{ bps}$, LTE Cat-4 ($150\text{ Mbps}$ DL) | Wireless transmission of JSON anomaly payloads via MQTT/HTTPS |
| **Local Storage** | SPI MicroSD Shield | SPI Bus ($10\text{ MHz}$) | FAT32 filesystem, Class 10 card | High-throughput raw telemetry backup during data collection |
| **Power Converter** | LM2596 DC-DC Buck | Direct terminal wiring | $11.8\text{--}14.4\text{V}$ in, $5.0\text{V} \pm 0.15\text{V}$ out @ $3\text{A}$ | Primary step-down voltage regulation from vehicle electrical system |
| **Battery Buffer** | TP4056 + 18650 Cell | Integrated power-path | $3.7\text{V}$, $2,600\text{ mAh}$ lithium-ion | Brownout protection against engine cranking and voltage dips |
| **Enclosure** | Weatherproof Box | Mechanical bolt assembly | IP65 polycarbonate, rubber seal gasket | Environmental protection against road dust, moisture, and debris |

### 3.1.2.2 Mechanical Chassis Mounting and Structural Coupling
To record authentic vehicular vibration dynamics, mechanical transmission between the road surface and the inertial sensor must remain undistorted [2]. The MPU6050 sensor board is seated upon rigid brass standoffs directly fastened to the internal baseplate of the IP65 polycarbonate enclosure. 

The enclosure is bolted rigidly to a structural crossmember of the test vehicle chassis beneath the passenger cabin. Mounting directly to the vehicle chassis avoids the elastic damping and non-linear harmonic resonances introduced by soft cabin upholstery or dashboard fixtures. The orientation of the IMU is aligned such that the positive $Z$-axis points vertically upward perpendicular to the road plane, the $X$-axis aligns with the forward longitudinal axis of vehicle travel, and the $Y$-axis captures lateral lateral chassis roll.

---

## 3.1.3 Software & Algorithmic Architecture

The software architecture operates across two computing tiers: an embedded C++ firmware pipeline executing on the ESP32, and a cloud-based geospatial processing engine running on the server.

### 3.1.3.1 Machine Learning Software & Edge Inference Pipeline
The embedded TinyML execution pipeline is governed by FreeRTOS, which partitions processing tasks across the ESP32's dual computing cores to prevent sensor buffer underruns, as outlined in Fig. 3.3.

```mermaid
flowchart TD
    subgraph CORE0["ESP32 Core 0: High-Frequency Sensor Polling"]
        T1["Hardware Timer ISR (100 Hz = 10 ms)"] --> T2["Read MPU6050 FIFO: [ax, ay, az, gx, gy, gz]"]
        T3["UART ISR ($GPRMC @ 5 Hz)"] --> T4["Parse GNSS: Lat, Lon, Speed v_gps, HDOP"]
        T2 --> T5["Digital Signal Conditioning: HPF (0.5 Hz) & LPF (15 Hz)"]
        T4 --> T6["Zero-Order Hold (ZOH) Speed Latching"]
        T5 --> T7["Circular Ring Buffer Management"]
        T6 --> T7
    end

    subgraph CORE1["ESP32 Core 1: TinyML Inference Engine"]
        T7 -->|"Buffer Ready: 64 Samples (50% Stride = 320 ms)"| I1["Construct Input Tensor: Shape [1, 64, 7]"]
        I1 --> I2["TFLite Micro Runtime Execution (INT8 Quantized 1D-CNN)"]
        I2 --> I3["Compute Softmax Class Probabilities: P(c), c ∈ [1..5]"]
        I3 --> I4{P(Hazard) ≥ 0.75?}
        I4 -- "No: Normal Road / Low Confidence" --> I5["Silently Discard Window Buffer"]
        I4 -- "Yes: Pothole / Bump / Crack / Uneven" --> I6["Format Lightweight JSON Telemetry Packet"]
        I6 --> I7["Enqueue to SIM7600 LTE Transmission Queue"]
    end
```
*Fig. 3.3. Dual-core FreeRTOS task partitioning and embedded TinyML inference pipeline.*

1. **Deterministic Data Acquisition (Core 0):** A FreeRTOS timer interrupt triggers every $10\text{ ms}$ ($100\text{ Hz}$), reading calibrated acceleration and angular velocity registers from the MPU6050 FIFO buffer. Concurrently, a UART interrupt service routine parses incoming `$GPRMC` sentences at $5\text{ Hz}$. Validated velocity values are latched using a Zero-Order Hold (ZOH) scheme to synchronize with the $100\text{ Hz}$ IMU timebase. Conditioned records are appended to a thread-safe circular ring buffer.
2. **Window Segmentation & Tensor Construction (Core 1):** Every $320\text{ ms}$ ($S = 32\text{ samples}$ stride), Core 1 retrieves the most recent $N = 64\text{ samples}$ ($0.64\text{ seconds}$) from the circular buffer. Kinematic signals and the normalized speed sequence are formatted into an input tensor $\mathbf{X} \in \mathbb{R}^{1 \times 64 \times 7}$.
3. **Quantized Edge Inference (Core 1):** The pre-compiled INT8 FlatBuffer model is evaluated by the TFLite Micro runtime within a static $28\text{ KB}$ SRAM Tensor Arena. Execution completes in approximately $3.8\text{ ms}$, leaving Core 1 idle for $>98\%$ of the $320\text{ ms}$ stride.
4. **Confidence-Gated Cellular Dispatch:** Softmax output probabilities are evaluated against an anomaly acceptance threshold:
   $$P_{\max} = \max_{c \in \mathcal{H}} P(c), \quad \mathcal{H} = \{\text{Pothole}, \text{Speed Bump}, \text{Road Crack}, \text{Uneven Road}\}$$
   If $P_{\max} \ge 0.75$, the edge unit formats a JSON payload:
   $$\mathcal{M}_{\text{telemetry}} = \big\{ \text{device\_id}, \, t_{\text{epoch}}, \, \lambda, \, \varphi, \, v_{gps}, \, \text{class}, \, P_{\max} \big\}$$
   and enqueues it for transmission via the SIM7600 LTE modem. If the window is classified as normal road or if confidence falls below $0.75$, the window is discarded without generating cellular traffic.

### 3.1.3.2 Web GIS Mapping Dashboard & Cloud Processing Architecture
The server-side software architecture ingests, processes, and presents road distress intelligence through an automated spatial aggregation engine and web mapping dashboard, as shown in Fig. 3.4.

```mermaid
flowchart TD
    subgraph INGESTION["Cloud Ingestion & Spatial Storage"]
        D1["SIM7600 Edge Telemetry"] -->|"HTTPS POST (JSON)"| D2["FastAPI Ingestion Endpoint"]
        D2 --> D3["Payload Schema & Range Validation"]
        D3 --> D4[(PostgreSQL Database + PostGIS Extension)]
    end

    subgraph SPATIAL_DEDUPLICATION["Automated Spatial Processing Engine"]
        D4 --> S1["Periodic Spatial Aggregation Task (Celery Worker)"]
        S1 --> S2["Execute ST_ClusterDBSCAN (eps=10m, minpoints=3)"]
        S2 --> S3["Calculate Cluster Centroid: (Avg Lat, Avg Lon)"]
        S3 --> S4["Compute Hazard Confidence Score & Majority Class"]
        S4 --> S5[(Consolidated Road Hazard Table)]
    end

    subgraph MUNICIPAL_UI["Web GIS Decision Platform (Leaflet.js)"]
        S5 --> U1["GeoJSON REST Tile Provider API"]
        U1 --> U2["Interactive Road Map Layer"]
        U2 --> U3["Color-Coded Hazard Severity Markers"]
        U2 --> U4["Kernel Density Heatmap Layer"]
        U3 --> U5["Maintenance Workflow Interface (Reported, Under Review, Repaired)"]
        U5 -->|"Database Status Update"| D4
    end
```
*Fig. 3.4. Cloud telemetry ingestion, PostGIS spatial clustering, and municipal Web GIS platform architecture.*

1. **Ingestion & Persistent Storage:** An asynchronous FastAPI endpoint receives incoming HTTPS POST telemetry packets, validates schema integrity, and commits records to a PostgreSQL database with PostGIS geometry types (`ST_Point(lon, lat, 4326)`).
2. **Spatial Deduplication Engine:** Repeated vehicle passes over the same road defect generate spatial clusters of detections exhibiting minor GPS jitter. A background worker periodically executes the PostGIS `ST_ClusterDBSCAN` function with a spatial search radius of $\epsilon = 10\text{ meters}$ and a density threshold of $\text{MinPts} = 3$. Clustered detections are consolidated into single physical hazard entities with arithmetic centroid coordinates and majority-voted class labels [3].
3. **Interactive Web GIS Visualization:** An administrative web interface built with Leaflet.js and Bootstrap renders consolidated road hazards on interactive OpenStreetMap layers. Municipal maintenance teams can filter defects by type and severity, view kernel density heatmaps highlighting critical corridors, and update maintenance tracking states (*Reported*, *Under Review*, *Repaired*).

---

## 3.1.4 Applied Mathematical & Computational Formulations

To ensure rigorous reproducibility, all signal processing, tensor formatting, and spatial aggregation steps are formulated mathematically below.

### 3.1.4.1 Preprocessing & Digital Filtering Equations
Raw vertical acceleration signals $a_{z, \text{raw}}[k]$ are corrupted by static gravitational acceleration ($1g \approx 9.81\text{ m/s}^2$), road inclines, and high-frequency engine vibrations [2]. Two recursive digital filters are applied in series:

#### 1. Digital High-Pass Filter (HPF) for Gravity and Terrain Gradient Decoupling
To eliminate static gravitational bias and quasi-static pitch angles caused by road inclines, a first-order recursive digital High-Pass Filter is applied:
$$a_{z, \text{HPF}}[k] = \alpha \cdot a_{z, \text{HPF}}[k-1] + \alpha \cdot \big( a_{z, \text{raw}}[k] - a_{z, \text{raw}}[k-1] \big)$$
where the smoothing coefficient $\alpha$ is defined by the cut-off frequency $f_c = 0.5\text{ Hz}$ and sampling period $\Delta t = 0.01\text{ s}$ ($100\text{ Hz}$):
$$\alpha = \frac{1}{1 + 2\pi f_c \Delta t} = \frac{1}{1 + 2\pi (0.5)(0.01)} \approx 0.9695$$

#### 2. Digital Low-Pass Filter (LPF) for Engine Acoustic Noise Suppression
To suppress high-frequency vibrations induced by vehicle engine rotation and chassis acoustics ($>20\text{ Hz}$), the signal is processed through a first-order recursive Low-Pass Filter:
$$a_{z, \text{filtered}}[k] = \beta \cdot a_{z, \text{HPF}}[k] + (1 - \beta) \cdot a_{z, \text{filtered}}[k-1]$$
where the low-pass filter coefficient $\beta$ is governed by a cut-off frequency $f_c = 15.0\text{ Hz}$:
$$\beta = \frac{2\pi f_c \Delta t}{1 + 2\pi f_c \Delta t} = \frac{2\pi (15.0)(0.01)}{1 + 2\pi (15.0)(0.01)} \approx 0.4851$$

#### 3. Complementary Filter for Dynamic Tilt Orientation Fusion
Vehicle pitch ($\theta$) and roll ($\phi$) angles are estimated by fusing angular velocity from the gyroscope with linear acceleration from the accelerometer:
$$\theta[k] = 0.98 \cdot \big( \theta[k-1] + \omega_y[k] \Delta t \big) + 0.02 \cdot \arctan\left( \frac{a_x[k]}{\sqrt{a_y[k]^2 + a_z[k]^2}} \right)$$
$$\phi[k] = 0.98 \cdot \big( \phi[k-1] + \omega_x[k] \Delta t \big) + 0.02 \cdot \arctan\left( \frac{a_y[k]}{\sqrt{a_x[k]^2 + a_z[k]^2}} \right)$$
This sensor fusion decouples vehicle chassis pitch caused by braking or acceleration from genuine road impacts [2].

### 3.1.4.2 7-Channel Tensor Formulation & Zero-Order Hold (ZOH) Speed Injection
For each discrete sliding window $m$, the six filtered kinematic channels ($a_x, a_y, a_z, \omega_x, \omega_y, \omega_z$) are concatenated with the normalized speed sequence $\hat{\mathbf{v}}$ to form a two-dimensional tensor $\mathbf{X}_m \in \mathbb{R}^{64 \times 7}$:

$$\mathbf{X}_m = \begin{bmatrix}
a_x[1] & a_y[1] & a_z[1] & \omega_x[1] & \omega_y[1] & \omega_z[1] & \hat{v}[1] \\
a_x[2] & a_y[2] & a_z[2] & \omega_x[2] & \omega_y[2] & \omega_z[2] & \hat{v}[2] \\
\vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \vdots \\
a_x[64] & a_y[64] & a_z[64] & \omega_x[64] & \omega_y[64] & \omega_z[64] & \hat{v}[64]
\end{bmatrix}$$

Because GNSS updates arrive at $f_{\text{gps}} = 5\text{ Hz}$ while the IMU is polled at $f_{\text{imu}} = 100\text{ Hz}$, the speed sequence is synchronized via a **Zero-Order Hold (ZOH)** latching function:
$$v_{\text{latched}}[k] = v_{gps}\left[ \left\lfloor k \cdot \frac{f_{\text{gps}}}{f_{\text{imu}}} \right\rfloor \right] = v_{gps}\left[ \lfloor 0.05 \cdot k \rfloor \right]$$

The latched speed is normalized to the unit interval $[0.0, 1.0]$ relative to the $40\text{ km/h}$ urban operational limit:
$$\hat{v}[k] = \min\left( \frac{v_{\text{latched}}[k]}{40.0}, \, 1.0 \right)$$
where the ceiling clamp $\min(\cdot, 1.0)$ prevents feature scale distortion during momentary acceleration bursts exceeding $40\text{ km/h}$.

### 3.1.4.3 Spatial Deduplication & Centroid Calculation (PostGIS DBSCAN)
To consolidate repeated detections of the same physical road defect into a single map feature, the PostGIS spatial engine evaluates the **DBSCAN** clustering condition [3].

For a set of $M$ reported anomaly points $\mathcal{D} = \{p_1, p_2, \dots, p_M\}$, where each point $p_i = (\lambda_i, \varphi_i)$ denotes geographic latitude and longitude, the $\epsilon$-neighborhood is defined as:
$$N_{\epsilon}(p_i) = \big\{ p_j \in \mathcal{D} \mid d_{\text{Haversine}}(p_i, p_j) \le \epsilon \big\}$$
where $\epsilon = 10.0\text{ meters}$, and the great-circle surface distance $d_{\text{Haversine}}$ is computed as:
$$d_{\text{Haversine}}(p_i, p_j) = 2R \arcsin\left( \sqrt{\sin^2\left(\frac{\Delta \varphi}{2}\right) + \cos(\varphi_i) \cos(\varphi_j) \sin^2\left(\frac{\Delta \lambda}{2}\right)} \right)$$
with Earth mean radius $R = 6,371,000\text{ meters}$, $\Delta \varphi = \varphi_j - \varphi_i$, and $\Delta \lambda = \lambda_j - \lambda_i$.

A point $p_i$ is classified as a core cluster point if its neighborhood satisfies:
$$|N_{\epsilon}(p_i)| \ge \text{MinPts}, \quad \text{where } \text{MinPts} = 3$$

For every consolidated cluster $C_k = \{p_1, p_2, \dots, p_{|C_k|}\}$, the final geographic centroid $(\bar{\lambda}_{C_k}, \bar{\varphi}_{C_k})$ displayed on the Web GIS map is computed as the arithmetic mean of all cluster members:
$$\bar{\lambda}_{C_k} = \frac{1}{|C_k|} \sum_{p \in C_k} \lambda_p, \quad \bar{\varphi}_{C_k} = \frac{1}{|C_k|} \sum_{p \in C_k} \varphi_p$$

The empirical confidence score $\mathcal{S}_{\text{cluster}}$ of the aggregated road hazard is calculated as a function of detection count and model prediction probabilities:
$$\mathcal{S}_{\text{cluster}} = \min\left( 1.0, \, \frac{|C_k|}{\text{MinPts}} \right) \times \left( \frac{1}{|C_k|} \sum_{p \in C_k} P_{\max}(p) \right)$$
This scoring ensures that defects verified across multiple vehicle passes appear with high visual prominence on the municipal maintenance interface.

---

## References

* [1] A. Daud, M. Amo-Boateng, N. J. Owor, A. Aboah, and Y. Adu-Gyamfi, "Edge computing-enabled road condition monitoring: System development and evaluation," *arXiv preprint arXiv:2310.05321*, 2023.
* [2] L. A. Arce-Saenz, L. A. Salazar-Calderón, R. Galluzzi, J. Izquierdo-Reyes, and R. Bustamante-Bello, "Real-time edge computing for road surface classification using multi-IMU data and a hybrid CNN-LSTM classification model," *Sensors*, vol. 26, no. 13, art. no. 4078, 2026. https://doi.org/10.3390/s26134078
* [3] M. Al-Sabbagh et al., "Spatial clustering and verification of crowdsensed road anomalies using machine learning," *IEEE Access*, vol. 11, pp. 45120–45133, 2023. https://doi.org/10.1109/ACCESS.2023.3273180
* [4] S. Sattar et al., "Integration of vehicular vibration sensors with municipal GIS platforms for automated road roughness heatmapping," *J. Mod. Transp. Infrastruct.*, vol. 32, no. 2, pp. 145–160, 2024. https://doi.org/10.1007/s42421-024-0012-8
* [5] J. Eriksson, L. Girod, B. Hull, R. Newton, S. Madden, and H. Balakrishnan, "The Pothole Patrol: Using a mobile sensor network for road anomaly detection," in *Proc. 6th Int. Conf. Mobile Syst., Appl., Services (MobiSys '08)*, 2008, pp. 29–39. https://doi.org/10.1145/1378600.1378605
* [6] M. R. Carlos, M. E. Aragón, L. C. González, H. J. Escalante, and F. Martínez, "Evaluation of detection approaches for road anomalies based on accelerometer readings—Addressing who's who," *IEEE Trans. Intell. Transp. Syst.*, vol. 19, no. 10, pp. 3334–3343, Oct. 2018. https://doi.org/10.1109/TITS.2017.2773084
* [7] S. A. R. Zaidi, A. M. Hayajneh, M. Hafeez, and Q. Z. Ahmed, "Unlocking edge intelligence through tiny Machine Learning (TinyML)," *IEEE Access*, vol. 10, pp. 100867–100877, 2022. https://doi.org/10.1109/ACCESS.2022.3207200
