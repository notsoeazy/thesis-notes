---
title: "Chapter 3: Methodology — Detailed Outline & Drafting Guide"
document_type: thesis-outline
chapter: 3
status: approved-plan
created: 2026-09-06
tags:
  - thesis/outline
  - chapter-3
  - methodology
  - systems-model
  - physical-setup
  - testing-evaluation
---

# CHAPTER 3: METHODOLOGY

This document serves as the master structural outline and drafting guide for **Chapter 3 (Methodology)** of the undergraduate thesis: **TrackSense: An IoT-Based Road Hazard Detection and Mapping System**.

The chapter establishes the operational cyber-physical system model, the physical vehicle instrumentation setup, the bill of materials, the project development timeline, and the quantitative testing and evaluation framework used to validate the system.

---

## Master Chapter Architecture

```
CHAPTER 3: METHODOLOGY

3.1 System's Model
    (Introductory Overview & Figure 3.1: Project Implementation Flowchart)
    3.1.1 Data Acquisition and Processing
    3.1.2 Machine Learning Model Training
    3.1.3 Model Quantization and Deployment
    3.1.4 Data Telemetry and Storage
    3.1.5 Web GIS Visualization
3.2 Physical Setup and Instrumentation
    3.2.1 Sensor Placement and Vehicle Mounting Configuration
    3.2.2 Weatherproof Enclosure and Mechanical Fixtures
    3.2.3 Power Distribution Subsystem and Electrical Wiring
3.3 Bill of Materials and Project Cost Breakdown
3.4 Development Schedule and Project Gantt Chart
3.5 Testing, Evaluation, and Validation Framework
    3.5.1 Benchtop Sensor Calibration and Zero-Reference Setup
    3.5.2 Ground-Truth Field Testing on Pre-Mapped Test Routes
    3.5.3 Quantitative Performance Metrics and Evaluation Criteria
```

---

# SECTION 3.1: SYSTEM'S MODEL

* **Section Overview:** Establishes the end-to-end implementation architecture of TrackSense. The section opens with **Figure 3.1**, a linear implementation flowchart representing the five sequential lifecycle phases of the project across hardware, software, and operational domains. Following the figure, each phase is elaborated in paragraph form.

### Figure 3.1: Project Implementation Flowchart

```mermaid
flowchart LR
    S1["Data Acquisition\n& Processing"] --> S2["Machine Learning\nModel Training"]
    S2 --> S3["Model Quantization\n& Deployment"]
    S3 --> S4["Data Telemetry\n& Storage"]
    S4 --> S5["Web GIS\nVisualization"]
```
*Fig. 3.1. End-to-end project implementation flowchart of TrackSense.*

---

### 3.1.1 Data Acquisition and Processing
* **Drafting Purpose:** Detail the initial telemetry collection protocol using the edge device, sensor polling mechanisms, signal conditioning, sliding-window tensor construction, and estimated dataset sample requirements for each road anomaly.
* **Technical Content to Include:**
  * **Hardware Setup & Streaming Mode:** ESP32 microcontroller operating in raw telemetry streaming mode, reading tri-axial acceleration and angular rate from the ICM-20948 IMU at a deterministic hardware rate of $100\,\text{Hz}$ ($\Delta t = 10\,\text{ms}$) via Fast-Mode $\text{I}^2\text{C}$, and spatial coordinates and ground speed from the NEO-6M GNSS module at $5\,\text{Hz}$ via UART.
  * **Ground-Truth Data Annotation:** Survey vehicle driven across diverse pavement conditions. Sensor streams are timestamp-synchronized with a mobile logging application and a high-definition windshield dashcam to accurately label road distress events.
  * **Target Sample Size Requirements:** Based on empirical vehicular vibration benchmarks, data collection will span $30\text{ to }50\text{ km}$ of urban road networks targeting the physical event and window counts:
    * *Potholes:* 400–500 physical events ($1,200\text{--}1,500$ sliding windows).
    * *Speed Bumps:* 300–400 physical events ($900\text{--}1,200$ sliding windows).
    * *Road Cracks & Joints:* 300–400 physical events ($800\text{--}1,000$ sliding windows).
    * *Uneven Pavement:* 300 road segments ($900\text{--}1,200$ sliding windows).
    * *Normal / Smooth Road:* $>1,500$ baseline segments ($2,000\text{--}2,500$ sliding windows).
    * *Total Dataset:* $>2,800$ physical events yielding $5,800\text{--}7,400$ labeled temporal windows.
  * **Digital Signal Conditioning:**
    * *High-Pass Filter (HPF):* $f_c = 0.5\,\text{Hz}$ to eliminate static $1g$ gravitational bias and terrain road grades:
      $$y[k] = \alpha \cdot (y[k-1] + x[k] - x[k-1]), \quad \alpha = \frac{1}{1 + 2\pi f_c \Delta t}$$
    * *Low-Pass Filter (LPF):* $f_c = 15.0\,\text{Hz}$ to strip high-frequency engine vibration and acoustic noise:
      $$y[k] = \beta \cdot x[k] + (1 - \beta) \cdot y[k-1], \quad \beta = \frac{2\pi f_c \Delta t}{1 + 2\pi f_c \Delta t}$$
  * **Sliding Window Buffer:** Conditioned time-series are segmented into temporal buffers of length $N = 64\,\text{samples}$ ($0.64\,\text{seconds}$) with $50\%$ stride ($S = 32\,\text{samples} = 0.32\,\text{seconds}$).
  * **Speed Feature Injection:** Instantaneous vehicle velocity $v_{\text{gps}}$ is normalized relative to operational bounds ($v_{\max} = 40\,\text{km/h}$):
    $$\hat{v}[k] = \frac{v_{\text{gps}}[k]}{v_{\max}}$$
    Normalized velocity is appended as a dedicated 7th channel alongside the 6 IMU axes ($a_x, a_y, a_z, \omega_x, \omega_y, \omega_z$), yielding a standardized $[64 \times 7]$ 2D input tensor $\mathbf{X} \in \mathbb{R}^{64 \times 7}$.
* **Drafting Notes:** Direct technical exposition of data acquisition, estimated sample quotas, and tensor formulation.

---

### 3.1.2 Machine Learning Model Training
* **Drafting Purpose:** Formulate the neural network architecture, hyperparameter selection, training protocol, and offline validation/verification executed in the development environment.
* **Technical Content to Include:**
  * **Development Environment:** Python 3.10, TensorFlow 2.x, and Keras on a workstation PC.
  * **Target Surface Taxonomy ($M = 5$ Classes):**
    $$\mathcal{Y} = \{\text{Pothole}, \text{Speed Bump}, \text{Road Crack}, \text{Uneven Road}, \text{Normal Road}\}$$
  * **Multi-Channel 1D-CNN Architecture:**
    * *Input Layer:* Input tensor shape $[64, 7]$.
    * *Convolutional Blocks:* Sequential 1D Convolutional layers (Conv1D) with 32 and 64 filters respectively, kernel size $k_w = 3$, utilizing ReLU activation:
      $$f(z) = \max(0, z)$$
    * *Pooling & Regularization:* 1D Max-Pooling layers downsampling temporal dimensions (pool size = 2), paired with Dropout ($p = 0.25$) to prevent overfitting.
    * *Dense Classification Head:* Flatten layer followed by a Dense layer (64 units) and a Softmax output layer generating posterior class probabilities across the 5 target categories:
      $$P(y = m \mid \mathbf{X}) = \frac{e^{z_m}}{\sum_{j=1}^5 e^{z_j}}$$
  * **Training Protocol:** Categorical cross-entropy loss function optimized via the Adam optimizer ($\text{learning rate} = 0.001$, batch size $= 32$, training epochs $= 50$).
  * **Offline Model Validation and Verification:**
    * *Validation Scheme:* 5-fold stratified cross-validation alongside an independent $80/20$ train-test split on labeled field data.
    * *Performance Evaluation:* Confusion matrix analysis to confirm minimal cross-talk between classes, paired with Precision, Recall, and Macro $F_1$-score benchmarks:
      $$F_1 = 2 \cdot \frac{\text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}$$
    * *Purpose:* Serves as the formal quality gate verifying that the floating-point model achieves high discriminative capability across all anomaly categories prior to embedded quantization.
* **Drafting Notes:** Comprehensive section covering network topology, training hyper-parameters, loss optimization, and offline validation benchmarks.

---

### 3.1.3 Model Quantization and Deployment
* **Drafting Purpose:** Detail the model compression process via post-training quantization, integration into the ESP32 firmware, and edge runtime verification.
* **Technical Content to Include:**
  * **Post-Training Quantization (PTQ):** The trained 32-bit floating-point ($\text{float32}$) model is converted using the TensorFlow Lite Converter with representative dataset calibration:
    $$q = \text{round}\left(\frac{r}{S}\right) + Z$$
    * Weights and activations are quantized to signed 8-bit integers ($\text{int8}$).
    * Footprint reduction: Model memory size decreases by $\approx 75\%$ (down to $\approx 25\,\text{KB}$), enabling it to execute within the ESP32's internal SRAM.
  * **C Byte Array Serialization:** The quantized `.tflite` model is converted into a C header file (`model_data.h`) using the `xxd` command-line utility.
  * **Firmware Deployment (TFLite Micro):**
    * The C array is compiled into the ESP32 C++ firmware using the TensorFlow Lite for Microcontrollers runtime.
    * Static memory allocation: A pre-allocated **Tensor Arena** ($\approx 28\,\text{KB}$) is declared in internal SRAM, preventing dynamic heap fragmentation.
    * Task scheduling: Real-time inference task pinned to **Core 1** under FreeRTOS, executing full 1D-CNN inference in sub-$10\,\text{ms}$.
  * **On-Device Accuracy and Latency Verification:** Verifying that the INT8 quantized model on the ESP32 produces output predictions consistent with the offline FP32 model with minimal quantization loss.
* **Drafting Notes:** Focus on the TinyML workflow, INT8 quantization mechanics, static memory allocation, and edge runtime testing.

---

### 3.1.4 Data Telemetry and Storage
* **Drafting Purpose:** Formulate the event-triggered communication architecture that minimizes cellular bandwidth by transmitting only confirmed hazard occurrences to the cloud database.
* **Technical Content to Include:**
  * **Edge Trigger Logic:** Real-time inference output probabilities are evaluated against confidence and velocity thresholds:
    $$\text{Trigger Condition: } P(\text{hazard}) \ge 0.75 \quad \text{and} \quad v_{\text{gps}} \ge 10\,\text{km/h}$$
    * Normal road segments and speed bumps are discarded locally from the buffer.
    * Validated road hazards (*Pothole, Road Crack, Uneven Road*) trigger payload creation.
  * **Compact Telemetry JSON Payload:** Formatted by the ESP32:
    ```json
    {
      "device_id": "TS-ESP32-01",
      "timestamp": "2026-09-06T10:15:30Z",
      "latitude": 13.13912,
      "longitude": 123.74381,
      "speed_kmh": 32.4,
      "pitch_angle": -5.8,
      "hazard_class": "Pothole",
      "severity_score": 0.88
    }
    ```
  * **Cellular Telemetry Transmission:** Transmitted over UART via the onboard SIM7600 LTE Cat-4 modem using secure HTTPS POST requests to the cloud ingestion API.
  * **Cloud Spatial Database:** Incoming records are stored in a **Supabase** managed PostgreSQL database utilizing native **PostGIS** spatial extensions (`GEOMETRY(Point, 4326)`).
* **Drafting Notes:** Short, concise title capturing both wireless transmission and database storage.

---

### 3.1.5 Web GIS Visualization
* **Drafting Purpose:** Detail the backend spatial clustering algorithms, slope-weighted severity scoring, and the interactive municipal mapping interface.
* **Technical Content to Include:**
  * **Spatial Deduplication via PostGIS DBSCAN:** Multiple vehicle passes over the same physical road defect generate clustered GPS coordinates. The cloud backend executes the DBSCAN clustering query:
    $$N_\epsilon(p) = \{q \in D \mid \text{Distance}_{\text{Haversine}}(p, q) \le 10\,\text{meters}\}$$
    * Minimum detections: $\text{MinPts} = 3$ passes to confirm a persistent physical hazard.
    * Centroid calculation: Computes the mean latitude and longitude $(\bar{\lambda}, \bar{\varphi})$ to generate a single deduplicated map pin.
  * **Composite Slope-Weighted Severity Score:** Multiplies raw impact severity ($S_{\text{raw}}$) by a slope multiplier ($w_{\text{slope}}$) calculated from the IMU pitch angle ($\theta$):
    $$S_{\text{composite}} = S_{\text{raw}} \cdot w_{\text{slope}}(\theta)$$
    $$w_{\text{slope}}(\theta) = \begin{cases} 
    1.0 & \text{if } |\theta| < 3^\circ \quad (\text{Flat Terrain}) \\
    1.0 + 0.1 \cdot (|\theta| - 3^\circ) & \text{if } \theta > 3^\circ \quad (\text{Uphill Incline}) \\
    1.0 + 0.2 \cdot (|\theta| - 3^\circ) & \text{if } \theta < -3^\circ \quad (\text{Downhill Incline — High Risk})
    \end{cases}$$
    * Downhill potholes receive elevated repair prioritization due to front-axle load transfer and increased vehicle braking distances.
  * **Interactive Web GIS Dashboard:** Developed using **React.js** with **Leaflet.js** / **MapLibre GL JS** rendering **OpenStreetMap** tile layers:
    * Color-coded hazard markers (Red = Critical Downhill Pothole, Orange = Standard Pothole, Yellow = Uneven Road, Blue = Crack).
    * Dynamic defect density heatmaps representing localized pavement degradation.
    * Work-order status toggles (*Reported, Under Review, Repaired*) used by municipal engineers to direct repair crews and close the cyber-physical loop.
* **Drafting Notes:** Direct technical description of the cloud deduplication equations, slope-weighting logic, and web interface controls.

---

# SECTION 3.2: PHYSICAL SETUP AND INSTRUMENTATION

---

### 3.2.1 Sensor Placement and Vehicle Mounting Configuration
* **Drafting Purpose:** Detail the physical placement, coordinate axis alignment, and mechanical coupling of the sensing unit on the vehicle.
* **Technical Content to Include:**
  * **Mounting Location:** Rigidly affixed to the passenger cabin floor / chassis cross-member near the vehicle's center of mass (or alternatively at the front lower control arm for unsprung mass capture).
  * **Axis Orientation Alignment:**
    * $X$-axis: Aligned with the vehicle's forward longitudinal travel axis.
    * $Y$-axis: Aligned with the vehicle's lateral (left-right) axis.
    * $Z$-axis: Aligned perpendicular to the roadway plane (vertical motion).
  * **Mechanical Coupling:** Secured via heavy-duty magnetic mounts and rigid bolted brackets to prevent bracket flexing or relative vibration noise from corrupting true pavement impact signals.

---

### 3.2.2 Weatherproof Enclosure and Mechanical Fixtures
* **Drafting Purpose:** Present the physical housing specifications protecting the electronic instrumentation from automotive environmental factors.
* **Technical Content to Include:**
  * **Enclosure Specifications:** High-impact poly-carbonate enclosure rated at **IP65** (Ingress Protection: complete dust protection and water-jet resistance).
  * **Internal Mechanical Assembly:** Custom 3D-printed internal chassis with brass PCB standoffs, vibration-absorbing silicone dampeners, and isolated component bays for the ESP32, IMU, and power converter.
  * **External Interconnects:** Weather-sealed rubber cable glands (PG7/PG9) for external GPS patch antenna and auxiliary 12V automotive power cabling.

---

### 3.2.3 Power Distribution Subsystem and Electrical Wiring
* **Drafting Purpose:** Detail the power regulation, battery buffering, and electrical interconnects ensuring uninterrupted operation during vehicle engine cranking.
* **Technical Content to Include:**
  * **Input Power Source:** Vehicle auxiliary 12V DC power socket ($11.8\,\text{V}$ to $14.4\,\text{V}$ operational range).
  * **Voltage Regulation:** LM2596 high-efficiency step-down switching buck converter stepping down 12V DC to a regulated $5.0\,\text{V}$ DC system rail at up to $3\,\text{A}$.
  * **Uninterruptible Power Supply (UPS) Buffer:** TP4056 lithium-ion battery charge/boost management module paired with a 3.7V 18650 Li-ion battery ($2600\,\text{mAh}$). 
    * Function: Automatically buffers the system during automotive ignition cranking (where vehicle 12V drops below 9V), eliminating sudden microcontroller resets and sensor re-initialization delays.
  * **Wiring Topology:** Power rails routed to the ESP32 development board, with dedicated $3.3\,\text{V}$ regulated lines powering the ICM-20948 and NEO-6M, and the $5.0\,\text{V}$ rail supplying the SIM7600 LTE cellular module.

---

# SECTION 3.3: BILL OF MATERIALS AND PROJECT COST BREAKDOWN

* **Drafting Purpose:** Provide an itemized, fully budgeted breakdown of all hardware components, development tools, and cloud infrastructure required to construct the TrackSense prototype.

### Table 3.1: Itemized Bill of Materials (BOM) & Hardware Costs

| Item No. | Component Description | Model / Technical Specification | Qty | Unit Cost (PHP) | Total Cost (PHP) | Unit Cost (USD) |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: |
| 1 | Microcontroller Unit (MCU) | ESP32-WROOM-32 Development Board (Dual-Core, 240 MHz) | 1 | ₱280.00 | ₱280.00 | \$5.00 |
| 2 | Inertial Measurement Unit (IMU) | TDK InvenSense ICM-20948 (9-Axis MEMS Breakout) | 1 | ₱450.00 | ₱450.00 | \$8.00 |
| 3 | Global Navigation Satellite System | u-blox NEO-6M GNSS Module with Ceramic Patch Antenna | 1 | ₱320.00 | ₱320.00 | \$5.70 |
| 4 | Cellular Telemetry Modem | SIM7600G-H LTE Cat-4 Module / Breakout Board | 1 | ₱1,450.00 | ₱1,450.00 | \$26.00 |
| 5 | DC-DC Step-Down Buck Converter | LM2596 Adjustable Switching Voltage Regulator (12V to 5V, 3A) | 1 | ₱65.00 | ₱65.00 | \$1.15 |
| 6 | Battery Management & Buffer | TP4056 1A Li-Ion Charger with Protection Circuit | 1 | ₱35.00 | ₱35.00 | \$0.60 |
| 7 | Backup Battery Cell | 18650 3.7V 2600 mAh Rechargeable Lithium-Ion Cell | 1 | ₱160.00 | ₱160.00 | \$2.85 |
| 8 | Weatherproof Enclosure | IP65 Polycarbonate Project Box ($115 \times 90 \times 55\,\text{mm}$) | 1 | ₱220.00 | ₱220.00 | \$3.90 |
| 9 | Mechanical Fixtures & Mounts | Heavy-Duty Magnetic Base, Neoprene Padding, Hardware Screws | 1 Set | ₱180.00 | ₱180.00 | \$3.20 |
| 10 | Wiring Harness & Connectors | Automotive 12V Adapter, Cable Glands, Shielded I2C/UART Wires | 1 Set | ₱150.00 | ₱150.00 | \$2.70 |
| **Total** | **Hardware Prototype Cost** | | | **₱3,310.00** | **₱3,310.00** | **\$59.10** |

### Table 3.2: Cloud Infrastructure & Software Service Cost Breakdown

| Service Layer | Platform / Technology | Plan Tier | Incurred Monthly Cost | Incurred Project Cost |
| :--- | :--- | :--- | :---: | :---: |
| **Spatial Database & API** | Supabase (PostgreSQL + PostGIS Extension) | Free Tier (500 MB DB, 50k monthly active users) | \$0.00 / ₱0.00 | \$0.00 / ₱0.00 |
| **Web Application Hosting** | Vercel / Cloudflare Pages (Frontend React Hosting) | Hobby / Free Tier (Unlimited bandwidth, CI/CD) | \$0.00 / ₱0.00 | \$0.00 / ₱0.00 |
| **Map Tiles & GIS Engine** | OpenStreetMap (OSM) via Leaflet.js / MapLibre GL | Open-Source Public License (No API Key Required) | \$0.00 / ₱0.00 | \$0.00 / ₱0.00 |
| **Cellular IoT Connectivity** | Prepaid LTE SIM Card (Data Telemetry) | Pay-per-MB / Event-Driven Telemetry (<50 MB/month) | ₱100.00 | ₱300.00 (\$5.35) |
| **Total Software/Cloud** | | | **₱100.00 / mo** | **₱300.00 (\$5.35)** |

* **Economic Justification:** Highlights that the complete physical edge unit costs approximately **₱3,310.00 (\$59.10)** with zero cloud software licensing costs. This proves that TrackSense provides a viable, low-cost municipal crowdsensing alternative to commercial road survey vehicles which cost upwards of \$50,000.00.

---

# SECTION 3.4: DEVELOPMENT SCHEDULE AND PROJECT GANTT CHART

* **Drafting Purpose:** Present the project development schedule, work breakdown structure (WBS), and milestones across the 15-week research timeline.

### Work Breakdown Structure (WBS) by Phase:
1. **Phase 1: Hardware Assembly & Bench Interfacing (Weeks 1–3):** Component procurement, circuit soldering, I2C/UART communication testing, and zero-$g$ calibration.
2. **Phase 2: Data Gathering & Ground-Truth Annotation (Weeks 4–6):** Equipping the survey vehicle, executing road collection runs over smooth/rough asphalt, speed humps, and potholes, and labeling data via dashcam video frames.
3. **Phase 3: 1D-CNN Development & Model Quantization (Weeks 7–9):** Dataset structuring ($[64 \times 7]$ tensors), model training in Keras, 5-fold cross-validation, INT8 quantization via TFLite, and C header generation.
4. **Phase 4: Firmware Flashing & Cloud Web GIS Development (Weeks 10–12):** Embedding TFLite Micro on ESP32 Core 1, FreeRTOS task scheduling, Supabase PostGIS setup, DBSCAN query development, and React + Leaflet map dashboard coding.
5. **Phase 5: Field Testing, Multi-Speed Benchmark & Reporting (Weeks 13–15):** Field trials on pre-mapped routes across speed tiers (20, 30, 40 km/h), statistical metric evaluation, and thesis manuscript finalization.

### Mermaid Project Gantt Chart

```mermaid
gantt
    title TrackSense Project Development Timeline (15 Weeks)
    dateFormat  YYYY-MM-DD
    section Phase 1: Hardware Setup
    Component Procurement & BOM Verification   :done,    p1_1, 2026-09-01, 7d
    Circuit Assembly & Power UPS Integration    :done,    p1_2, after p1_1, 7d
    Sensor Bus Interfacing & Bench Calibration  :active,  p1_3, after p1_2, 7d
    section Phase 2: Data Collection
    Vehicle Installation & Road Survey Routing  :         p2_1, after p1_3, 7d
    Raw Telemetry Logging Across Road Features  :         p2_2, after p2_1, 7d
    Synchronized Dashcam Video Ground-Truth Tagging :     p2_3, after p2_2, 7d
    section Phase 3: Model Pipeline
    Tensor Buffer Formatting & Speed Injection  :         p3_1, after p2_3, 5d
    Multi-Channel 1D-CNN Training (TensorFlow)  :         p3_2, after p3_1, 7d
    Offline Model Validation & F1 Verification  :         p3_3, after p3_2, 5d
    INT8 Post-Training Quantization (TFLite)    :         p3_4, after p3_3, 4d
    section Phase 4: Integration
    ESP32 TFLite Micro Firmware Compilation     :         p4_1, after p3_4, 7d
    SIM7600 LTE Telemetry & REST API Ingestion   :         p4_2, after p4_1, 7d
    Supabase PostGIS DBSCAN & Web GIS Dashboard :         p4_3, after p4_2, 7d
    section Phase 5: Testing & Analysis
    Controlled Route Field Trials (20, 30, 40 km/h):      p5_1, after p4_3, 7d
    Accuracy, F1-Score & GPS Offset Benchmarking :        p5_2, after p5_1, 7d
    Final Thesis Manuscript & Defense Preparation :       p5_3, after p5_2, 7d
```

---

# SECTION 3.5: TESTING, EVALUATION, AND VALIDATION FRAMEWORK

---

### 3.5.1 Benchtop Sensor Calibration and Zero-Reference Setup
* **Drafting Purpose:** Formulate the baseline laboratory calibration procedures to eliminate sensor bias before vehicle deployment.
* **Technical Content to Include:**
  * **Static Accelerometer Calibration:** Orienting the ICM-20948 on a precision spirit-leveled flat surface to calibrate zero-$g$ offsets on the $X$ and $Y$ axes and verify $1.0g$ ($9.81\,\text{m/s}^2$) on the vertical $Z$-axis.
  * **Gyroscope Bias Nulling:** Logging 1,000 stationary rotational rate samples to compute static DC drift offsets ($\bar{\omega}_x, \bar{\omega}_y, \bar{\omega}_z$) subtracted from all subsequent runtime readings.
  * **GNSS Fix Verification:** Benchtop testing of the NEO-6M receiver verifying cold-start acquisition, satellite constellation count ($N_{\text{sat}} \ge 6$), and valid `$GPRMC` NMEA sentence streaming.

---

### 3.5.2 Ground-Truth Field Testing on Pre-Mapped Test Routes
* **Drafting Purpose:** Detail the real-world experimental protocol used to evaluate the system under controlled vehicular operating conditions.
* **Technical Content to Include:**
  * **Test Route Selection:** A designated urban roadway loop containing pre-identified, physically measured, and marked anomalies:
    * 5 distinct potholes of varying depth ($3\,\text{cm}$ to $10\,\text{cm}$).
    * 3 standardized asphalt speed bumps.
    * 2 sections of transverse pavement cracks / expansion joints.
    * 1 extended segment of uneven/damaged pavement.
    * 1 control section of smooth, newly paved asphalt.
  * **Controlled Multi-Speed Testing Protocol:**
    * The test vehicle traverses the surveyed route across three controlled speed tiers: **20 km/h**, **30 km/h**, and **40 km/h**.
    * Repeated trials: A minimum of 5 independent vehicle passes per speed tier (totaling 15 evaluation runs) to provide sufficient statistical samples for spatial clustering and detection evaluation.

---

### 3.5.3 Quantitative Performance Metrics and Evaluation Criteria
* **Drafting Purpose:** Define the formal statistical equations and benchmarks used to evaluate the system's classification, spatial accuracy, and embedded performance.
* **Technical Content to Include:**
  * **1. Classification Performance Metrics:**
    * *Confusion Matrix:* Tabulating True Positives ($TP$), False Positives ($FP$), True Negatives ($TN$), and False Negatives ($FN$) across all 5 classes.
    * *Precision ($P$):* $\text{Precision} = \frac{TP}{TP + FP}$
    * *Recall ($R$):* $\text{Recall} = \frac{TP}{TP + FN}$
    * *Macro $F_1$-Score:* Unweighted mean of $F_1$-scores across all classes:
      $$\text{Macro } F_1 = \frac{1}{M} \sum_{m=1}^M F_{1, m}$$
  * **2. Speed-Tier Sensitivity Benchmark:**
    * Evaluating $F_1$-score variance across the 20, 30, and 40 km/h test tiers to verify that normalized speed feature injection achieves speed-invariant hazard detection.
  * **3. GPS Positional Tagging Accuracy:**
    * Measuring the mean geodesic error distance between the cluster centroid coordinates $(\bar{\lambda}, \bar{\varphi})$ generated by PostGIS DBSCAN and the ground-truth physical GPS coordinates of each defect measured with a handheld reference receiver:
      $$d_{\text{error}} = \text{Haversine}\left((\lambda_{\text{ground\_truth}}, \varphi_{\text{ground\_truth}}), (\bar{\lambda}, \bar{\varphi})\right)$$
    * Evaluation benchmark: Mean positional offset $\le 3.0\,\text{meters}$.
  * **4. Embedded Runtime & Resource Footprint:**
    * *Inference Latency:* Execution time of TFLite Micro on the ESP32 (benchmark: $<15\,\text{ms}$).
    * *Static Memory Usage:* Total SRAM consumption of the Tensor Arena ($\le 32\,\text{KB}$).
    * *End-to-End Latency:* Elapsed time from physical vehicle tire impact to visual marker rendering on the Web GIS map (benchmark: $<3.0\,\text{seconds}$ over LTE).
* **Drafting Notes:** Direct, formula-based presentation of the evaluation framework; concise and mathematically rigorous.
