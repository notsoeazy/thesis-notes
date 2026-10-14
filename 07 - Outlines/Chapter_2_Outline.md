---
title: "Chapter 2: Theoretical Background and Review of Related Literature — Detailed Outline & Drafting Guide"
document_type: thesis-outline
chapter: 2
status: approved-plan
created: 2026-09-06
tags:
  - thesis/outline
  - chapter-2
  - theoretical-background
  - literature-review
  - tinyml
  - iot
---

# CHAPTER 2: THEORETICAL BACKGROUND AND REVIEW OF RELATED LITERATURE

This document serves as the master structural outline and drafting guide for **Chapter 2** of the undergraduate thesis: **TrackSense: An IoT-Based Road Hazard Detection and Mapping System**. 

The chapter is divided into two primary divisions:
1. **Section 2.1 (Theoretical Background):** Objective technical exposition of the physical laws, mechanical dynamics, sensor hardware, digital signal processing algorithms, machine learning architectures, and spatial GIS technologies utilized in the system.
2. **Section 2.2 (Related Studies):** Thematic synthesis of empirical precedent studies, methodological benchmarks, and a formal research gap matrix justifying the TrackSense design.

---

## Master Chapter Architecture

```
CHAPTER 2: THEORETICAL BACKGROUND AND REVIEW OF RELATED LITERATURE

2.1 Theoretical Background
    2.1.1 Road Surface Anomalies and Classification
    2.1.2 Vehicle Suspension Dynamics: Sprung and Unsprung Mass
    2.1.3 Inertial Measurement Unit: ICM-20948
    2.1.4 Six Degrees of Freedom (6-DOF) Kinematics
    2.1.5 Road Incline and Pitch Angle Estimation
    2.1.6 Digital Signal Conditioning and Filtering
    2.1.7 Global Navigation Satellite System: NEO-6M GNSS Module
    2.1.8 Velocity Acquisition and Speed Normalization
    2.1.9 Signal Segmentation and Sliding Windowing
    2.1.10 Microcontroller Unit: ESP32
    2.1.11 One-Dimensional Convolutional Neural Networks (1D-CNN)
    2.1.12 Embedded TinyML and Model Quantization
    2.1.13 Spatial Data Clustering and Web GIS Visualization
2.2 Related Studies
    2.2.1 Edge Computing in Vehicular Road Sensing: Daud et al. (2023)
    2.2.2 Real-Time Embedded Deep Learning for Road Classification: Arce-Saenz et al. (2026)
    2.2.3 Speed and Terrain Incline Dynamics in Pavement Sensing: Carlos et al. (2018)
    2.2.4 Spatial Deduplication and Verification of Crowdsensed Anomalies: Al-Sabbagh et al. (2023)
    2.2.5 Synthesis and Research Gap Analysis
```

---

# SECTION 2.1: THEORETICAL BACKGROUND

---

### 2.1.1 Road Surface Anomalies and Classification
* **Drafting Purpose:** Establish the operational engineering definitions and characteristic vibration signatures of targeted pavement distresses according to standard road asset management frameworks (e.g., ASTM D6433 Pavement Condition Index).
* **Technical Content to Include:**
  * **Potholes:** Localized, bowl-shaped surface cavities with abrupt drop edges. Kinematic profile: rapid downward tire displacement (negative vertical acceleration drop) followed by a sharp positive rebound spike upon cavity lip impact ($\Delta t < 200\,\text{ms}$).
  * **Speed Bumps / Humps:** Engineered, convex asphalt elevations installed for traffic calming. Kinematic profile: gradual, symmetrical positive vertical displacement paired with forward pitch tilt ($\Delta t \approx 500\text{--}1500\,\text{ms}$). Classified as non-hazard road architecture.
  * **Transverse and Longitudinal Cracks:** Narrow surface fissures and expansion joints. Kinematic profile: low-amplitude, high-frequency vertical vibration bursts ($\Delta t < 80\,\text{ms}$).
  * **Uneven Pavement / Rough Road:** Continuous, irregular surface degradation, rutting, or cobblestone textures. Kinematic profile: sustained, elevated variance ($\sigma_z^2$) and Root Mean Square (RMS) energy over multiple window buffers without isolated impulse spikes.
  * **Normal / Smooth Pavement:** Baseline roadway surface exhibiting minimal dynamic excitation around the nominal static gravity baseline.
* **Drafting Notes:** Maintain a direct, objective technical tone. Define the classes based on physical dimensions, duration, and vibration profiles without colloquial language.

---

### 2.1.2 Vehicle Suspension Dynamics: Sprung and Unsprung Mass
* **Drafting Purpose:** Formulate the physical response of a moving vehicle traversing pavement profiles and mathematically explain why vibration responses differ based on sensor mounting locations.
* **Technical Content to Include:**
  * **The 2-Degree-of-Freedom (2-DOF) Quarter-Car Suspension Model:**
    $$\begin{aligned}
    m_s \ddot{z}_s + c_s (\dot{z}_s - \dot{z}_u) + k_s (z_s - z_u) &= 0 \\
    m_u \ddot{z}_u + c_s (\dot{z}_u - \dot{z}_s) + k_s (z_u - z_s) + k_t (z_u - z_r) &= 0
    \end{aligned}$$
    * $m_s$: Sprung mass (vehicle chassis, cabin, and powertrain).
    * $m_u$: Unsprung mass (wheel, tire assembly, brake rotor, and lower control arm).
    * $k_s, c_s$: Suspension spring stiffness and shock absorber damping coefficient.
    * $k_t$: Equivalent tire stiffness.
    * $z_s, z_u$: Vertical displacements of the sprung and unsprung masses.
    * $z_r(t)$: Road elevation excitation profile.
  * **Mechanical Transfer Function:** Explain how the vehicle suspension acts as a mechanical low-pass filter:
    * *Unsprung Mass Sensing:* Mounting sensors on or near wheel hubs/control arms directly measures $z_u(t)$ and unfiltered tire-road excitations ($z_r$), capturing sharp high-frequency impact peaks.
    * *Sprung Mass Sensing:* Mounting inside the passenger cabin measures $z_s(t)$, where high-frequency shocks are damped by $c_s$ and $k_s$.
* **Drafting Notes:** Avoid making claims about which mounting location is universally "superior"; instead, explain the mechanical filtering effect of the suspension and justify the digital filtering requirements needed to process the resulting signals.

---

### 2.1.3 Inertial Measurement Unit: ICM-20948
* **Drafting Purpose:** Provide the formal electrical and architectural profile of the primary motion sensor utilized in the edge IoT unit.
* **Technical Content to Include:**
  * **Component Architecture:** TDK InvenSense ICM-20948 low-power 9-axis MotionTracking device integrating a 3-axis MEMS accelerometer, 3-axis MEMS gyroscope, and 3-axis AK09916 compass/magnetometer.
  * **Key Operational Specifications:**
    * Operating voltage: $1.71\,\text{V}$ to $3.6\,\text{V}$.
    * Programmable Accelerometer Full-Scale Range (FSR): $\pm 2g, \pm 4g, \pm 8g, \pm 16g$.
    * Programmable Gyroscope FSR: $\pm 250^\circ/\text{s}, \pm 500^\circ/\text{s}, \pm 1000^\circ/\text{s}, \pm 2000^\circ/\text{s}$.
    * Accelerometer noise spectral density: $100\,\mu g/\sqrt{\text{Hz}}$.
    * Sampling bandwidth: Output Data Rate (ODR) programmable up to $1.125\,\text{kHz}$ (accelerometer) and $9\,\text{kHz}$ (gyroscope).
  * **On-Chip Subsystems:** 512-byte hardware FIFO buffer for batched burst reads, auxiliary $\text{I}^2\text{C}$ bus, and embedded Digital Motion Processor (DMP3) offloading orientation arithmetic.
  * **Host Interface:** Standard Fast-Mode $\text{I}^2\text{C}$ ($400\,\text{kHz}$) and high-speed SPI ($7\,\text{MHz}$) serial buses.
* **Drafting Notes:** Direct component specification summary; factual and concise.

---

### 2.1.4 Six Degrees of Freedom (6-DOF) Kinematics
* **Drafting Purpose:** Define the orthogonal kinematic coordinate reference frame and explain what each spatial axis measures during vehicular motion.
* **Technical Content to Include:**
  * **Vector Formulation in Vehicle Body Coordinates:**
    $$\mathbf{a}(t) = \begin{bmatrix} a_x(t) \\ a_y(t) \\ a_z(t) \end{bmatrix}, \quad \boldsymbol{\omega}(t) = \begin{bmatrix} \omega_x(t) \\ \omega_y(t) \\ \omega_z(t) \end{bmatrix}$$
  * **Translational Linear Accelerations:**
    * *Longitudinal ($a_x$):* Measures forward throttle acceleration and braking deceleration forces.
    * *Lateral ($a_y$):* Measures centrifugal and cornering forces during vehicle turns, lane changes, and swerves.
    * *Vertical ($a_z$):* Directly measures roadway surface roughness, pothole drops, bump rebounds, and pavement textures.
  * **Rotational Angular Rates:**
    * *Roll Rate ($\omega_x$):* Measures angular velocity around the longitudinal axis (body roll during cornering or asymmetric single-wheel impacts).
    * *Pitch Rate ($\omega_y$):* Measures angular velocity around the lateral axis (chassis dive during braking, squat during acceleration, and traversal over speed humps).
    * *Yaw Rate ($\omega_z$):* Measures angular velocity around the vertical axis (vehicle directional heading changes).
* **Drafting Notes:** Focus on explaining how 6-DOF data provides complete rigid-body motion state information, allowing multi-axis feature extraction to separate road impacts from normal driving maneuvers.

---

### 2.1.5 Road Incline and Pitch Angle Estimation
* **Drafting Purpose:** Detail the kinematic principles of detecting road upslopes and downslopes using IMU data, and explain how orientation estimation decouples gravitational leakage from dynamic impact signals.
* **Technical Content to Include:**
  * **Gravity Vector Leakage Decomposition:** On an inclined roadway of pitch angle $\theta$ and roll angle $\phi$, Earth's gravitational vector $\mathbf{g} = [0, 0, 9.81\,\text{m/s}^2]^T$ projects across all body axes:
    $$\begin{aligned}
    a_{x,\text{measured}} &= a_{x,\text{dynamic}} - g \sin\theta \\
    a_{y,\text{measured}} &= a_{y,\text{dynamic}} + g \sin\phi \cos\theta \\
    a_{z,\text{measured}} &= a_{z,\text{dynamic}} + g \cos\phi \cos\theta
    \end{aligned}$$
    * Consequence: On a $10^\circ$ incline, $g \sin(10^\circ) \approx 1.70\,\text{m/s}^2$ leaks into the longitudinal axis ($a_x$), while vertical baseline $a_z$ drops to $g \cos(10^\circ) \approx 9.66\,\text{m/s}^2$.
  * **Pitch Angle ($\theta$) Extraction:** Deriving instantaneous slope from the low-frequency accelerometer gravity distribution:
    $$\theta_{\text{acc}} = \text{atan2}\left(a_x, \sqrt{a_y^2 + a_z^2}\right)$$
  * **Dynamic True Vertical Acceleration ($a_{z,\text{true}}$):** Decoupling static tilt to isolate pure pavement dynamic impact:
    $$a_{z,\text{true}} = a_x \sin\theta - a_y \sin\phi \cos\theta + a_z \cos\phi \cos\theta - g$$
* **Drafting Notes:** Strictly adhere to kinematics, trigonometric vector projections, and sensor-based incline extraction. Avoid extraneous discussions on accident statistics.

---

### 2.1.6 Digital Signal Conditioning and Filtering
* **Drafting Purpose:** Present the mathematical formulation and parameter selection of the digital filtering algorithms applied to raw sensor time-series.
* **Technical Content to Include:**
  * **High-Pass Filter (HPF) — Static Gravity Decoupling:**
    * Purpose: Strips the static $1g$ gravitational offset and slow chassis pitch variations below road anomaly excitation frequencies ($f_c = 0.5\,\text{Hz}$):
      $$y[k] = \alpha \cdot \left(y[k-1] + x[k] - x[k-1]\right), \quad \alpha = \frac{1}{1 + 2\pi f_c \Delta t}$$
  * **Low-Pass Filter (LPF) — Engine & Acoustic Noise Attenuation:**
    * Purpose: Suppresses high-frequency engine vibration (15–40 Hz), drivetrain harmonics, and structural acoustic chatter ($f_c = 15.0\text{--}20.0\,\text{Hz}$):
      $$y[k] = \beta \cdot x[k] + (1 - \beta) \cdot y[k-1], \quad \beta = \frac{2\pi f_c \Delta t}{1 + 2\pi f_c \Delta t}$$
  * **Complementary Filter — Orientation Tracking:**
    * Purpose: Fuses drift-free low-frequency accelerometer tilt with high-rate gyroscope integration ($\Delta t = 0.01\,\text{s}$ at $100\,\text{Hz}$):
      $$\theta[k] = 0.98 \cdot (\theta[k-1] + \omega_y[k]\Delta t) + 0.02 \cdot \theta_{\text{acc}}[k]$$
* **Drafting Notes:** State formulas with precise filter cut-off frequencies ($f_c$), sampling intervals ($\Delta t$), and recurrence coefficients.

---

### 2.1.7 Global Navigation Satellite System: NEO-6M GNSS Module
* **Drafting Purpose:** Provide the technical profile and communication protocol of the spatial localization module.
* **Technical Content to Include:**
  * **Receiver Architecture:** u-blox NEO-6M standalone GNSS receiver module with high-performance 50-channel u-blox 6 positioning engine.
  * **Operational Specifications:**
    * Position accuracy: $2.5\,\text{m}$ Circular Error Probable (CEP).
    * Configurable navigation update rate: $1\,\text{Hz}$ to $5\,\text{Hz}$.
    * Velocity accuracy: $0.1\,\text{m/s}$.
    * Time-To-First-Fix (TTFF): Cold start $27\,\text{s}$, Hot start $1\,\text{s}$.
  * **Communication Protocol:** Standard NMEA-0183 serial output over asynchronous UART ($9600\text{--}38400\,\text{bps}$):
    * `$GPRMC` (Recommended Minimum Specific GNSS Data): Latitude, longitude, ground speed over ground, UTC timestamp, and navigation status.
    * `$GPGGA` (Global Positioning System Fix Data): Fix quality, number of tracked satellites, and horizontal dilution of precision (HDOP).
* **Drafting Notes:** Direct technical summary of the GNSS subsystem.

---

### 2.1.8 Velocity Acquisition and Speed Normalization
* **Drafting Purpose:** Explain how vehicle ground speed is obtained, its physical effect on impact duration, and how it is formatted for algorithmic processing.
* **Technical Content to Include:**
  * **Doppler-Derived Velocity Acquisition:** Velocity is acquired directly via the satellite carrier frequency Doppler shift calculated by the GNSS baseband processor and extracted from the `$GPRMC` NMEA sentence ($v_{\text{gps}}$ in knots converted to $\text{km/h}$):
    $$v_{\text{km/h}} = v_{\text{knots}} \times 1.852$$
  * **Speed-to-Impact Duration Relationship:** Impact duration $\Delta t$ is inversely proportional to forward velocity over a defect of physical length $L_{\text{defect}}$:
    $$\Delta t = \frac{L_{\text{defect}}}{v_{\text{gps}}}$$
    * Higher velocities compress the temporal signature into a brief, violent impulse.
    * Lower velocities expand the temporal signature across multiple window frames with lower peak amplitude.
  * **Speed Feature Normalization:** Normalizing instantaneous speed against the system's operational upper bound ($v_{\max} = 40\,\text{km/h}$):
    $$\hat{v}[k] = \frac{v_{\text{gps}}[k]}{v_{\max}} \quad \text{for } v_{\text{gps}} \le 40\,\text{km/h}$$
* **Drafting Notes:** Frame speed not as an error source to be eliminated, but as an essential physical variable that contextualizes vibration duration and amplitude.

---

### 2.1.9 Signal Segmentation and Sliding Windowing
* **Drafting Purpose:** Detail the temporal partitioning of continuous vibration streams into structured input buffers for machine learning inference.
* **Technical Content to Include:**
  * **Sliding Window Parameters:**
    * Window Length ($N$): $64\,\text{samples}$ ($0.64\,\text{seconds}$ at $100\,\text{Hz}$ sampling frequency).
    * Overlap Factor ($W_O$): $50\%$ stride ($S = 32\,\text{samples} = 0.32\,\text{seconds}$), ensuring transient anomalies crossing buffer boundaries are fully captured.
  * **Input Tensor Representation:** Formulates the $[64 \times 7]$ 2D tensor matrix $\mathbf{X}$ combining the 6 filtered IMU channels and the normalized speed channel:
    $$\mathbf{X} = \begin{bmatrix} 
    a_x[1] & a_y[1] & a_z[1] & \omega_x[1] & \omega_y[1] & \omega_z[1] & \hat{v}[1] \\
    \vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \vdots \\
    a_x[64] & a_y[64] & a_z[64] & \omega_x[64] & \omega_y[64] & \omega_z[64] & \hat{v}[64]
    \end{bmatrix} \in \mathbb{R}^{64 \times 7}$$
  * **Event Cooldown Logic:** Post-trigger suppression window ($W_{\text{cooldown}}$) to prevent vehicle suspension oscillation and shock rebound from registering duplicate detections for a single physical anomaly.
* **Drafting Notes:** Simple, research-compliant description of sliding window mechanics and tensor dimensionality.

---

### 2.1.10 Microcontroller Unit: ESP32
* **Drafting Purpose:** Detail the computational architecture, memory hierarchy, and real-time operating system supporting edge processing.
* **Technical Content to Include:**
  * **Silicon Architecture:** Espressif ESP32-WROOM-32 system-on-chip featuring dual-core 32-bit Xtensa LX6 microprocessors operating at adjustable clock frequencies up to $240\,\text{MHz}$.
  * **Memory Subsystem:** $520\,\text{KB}$ internal SRAM ($~320\,\text{KB}$ available for user application runtime) and $4\,\text{MB}$ external Quad-SPI Flash memory.
  * **Communication Peripherals:** Hardware $\text{I}^2\text{C}$ controller (supporting Fast-Mode up to $400\,\text{kHz}$), three hardware UART interfaces, SPI controller, and integrated $2.4\,\text{GHz}$ Wi-Fi ($802.11\,\text{b/g/n}$) and Bluetooth v4.2 BR/EDR/BLE.
  * **Real-Time Task Scheduling (FreeRTOS):** Symmetrical multiprocessing architecture:
    * *Core 0:* High-priority, deterministic sensor polling ($100\,\text{Hz}$ IMU via $\text{I}^2\text{C}$, $5\,\text{Hz}$ GNSS via UART), digital filtering, and window buffer construction.
    * *Core 1:* Machine learning tensor processing, TinyML quantized inference execution, and cellular AT-command telemetry transmission.
* **Drafting Notes:** Direct technical specification summary establishing the embedded platform's capability to execute real-time digital signal processing and inference.

---

### 2.1.11 One-Dimensional Convolutional Neural Networks (1D-CNN)
* **Drafting Purpose:** Explain the theoretical operation and layer architecture of a multi-channel 1D-CNN applied to multi-sensor time-series classification.
* **Technical Content to Include:**
  * **1D Temporal Convolution Operation:** For an input tensor $\mathbf{X} \in \mathbb{R}^{N \times C}$, a 1D convolution layer slides $K$ learnable kernels of temporal size $k_w$ along the time dimension across all $C$ input channels simultaneously:
    $$y_j[t] = f\left(\sum_{c=1}^C \sum_{\tau=0}^{k_w - 1} w_{j,c}[\tau] \cdot x_c[t - \tau] + b_j\right)$$
    where $w_{j,c}$ is the kernel weight, $b_j$ is the layer bias, and $f(\cdot)$ is the non-linear activation function.
  * **Activation Function:** Rectified Linear Unit (ReLU), $f(z) = \max(0, z)$, introducing non-linearity with minimal computational complexity.
  * **Temporal Pooling:** 1D Max-Pooling layers downsampling temporal length by selecting the maximum activation within a sub-window, providing translational invariance across minor timing shifts.
  * **Dense Classification & Softmax Layer:** Fully connected output layer generating normalized posterior class probabilities across $M = 5$ target classes:
    $$P(y = m \mid \mathbf{X}) = \frac{e^{z_m}}{\sum_{j=1}^M e^{z_j}}$$
* **Drafting Notes:** Describe the mechanics of the 1D-CNN straightforwardly without comparative arguments against 2D-CNNs.

---

### 2.1.12 Embedded TinyML and Model Quantization
* **Drafting Purpose:** Formulate the mathematical principles of post-training quantization and the embedded runtime environment for microcontrollers.
* **Technical Content to Include:**
  * **TinyML Paradigm:** Running machine learning inference directly on low-power microcontrollers at the sensor edge, eliminating continuous raw data telemetry.
  * **Post-Training Quantization (PTQ) Formulation:** Transforming 32-bit floating-point ($\text{float32}$) weights and activations to 8-bit signed integers ($\text{int8}$):
    $$q = \text{round}\left(\frac{r}{S}\right) + Z$$
    * $r \in \mathbb{R}$: Real floating-point value.
    * $q \in [-128, 127]$: Quantized 8-bit signed integer.
    * $S \in \mathbb{R}^+$: Positive floating-point scale factor ($S = \frac{r_{\max} - r_{\min}}{q_{\max} - q_{\min}}$).
    * $Z \in \mathbb{Z}$: Integer zero-point offset representing real zero.
  * **Computational Benefits:** 75% reduction in model storage footprint, accelerated execution utilizing Xtensa single-cycle integer arithmetic, and elimination of floating-point emulation overhead.
  * **Embedded Runtime Execution (TFLite Micro):** TensorFlow Lite for Microcontrollers C++ runtime operating without dynamic memory allocation; all model tensors, intermediate layer buffers, and inputs/outputs execute within a pre-allocated static SRAM array (**Tensor Arena**).
* **Drafting Notes:** Provide clear mathematical formulas and explain static memory execution.

---

### 2.1.13 Spatial Data Clustering and Web GIS Visualization
* **Drafting Purpose:** Outline the cloud backend spatial data processing algorithms and interactive web mapping stack.
* **Technical Content to Include:**
  * **Cloud Spatial Database:** **Supabase** (managed PostgreSQL with **PostGIS** spatial engine) for geospatial indexing, coordinate storage, and spatial querying (`ST_Point`, `ST_DWithin`, `ST_ClusterDBSCAN`).
  * **Spatial Deduplication via DBSCAN Algorithm:** Groups multi-pass coordinates $p = (\text{lat}, \text{lon})$ of the same physical defect into unified spatial clusters:
    $$N_\epsilon(p) = \{q \in D \mid \text{Distance}_{\text{Haversine}}(p, q) \le \epsilon\}$$
    * Parameter specifications: Neighborhood search radius $\epsilon = 10\,\text{meters}$, minimum detection count $\text{MinPts} = 3$.
    * Cluster Centroid Calculation: Mean geographic center $(\bar{\lambda}, \bar{\varphi})$ representing the deduplicated defect marker.
  * **Composite Slope-Weighted Severity Score:** Server-side calculation multiplying raw impact severity by a road grade penalty factor $w_{\text{slope}}$ derived from IMU pitch angle $\theta$:
    $$S_{\text{composite}} = S_{\text{raw}} \cdot w_{\text{slope}}(\theta)$$
  * **Web GIS Frontend Architecture:** Interactive web dashboard developed in **React.js** utilizing **Leaflet.js** / **MapLibre GL JS** with **OpenStreetMap** tile layers, rendering color-coded hazard markers, dynamic density heatmaps, and municipal maintenance status controls (*Reported, Under Review, Repaired*).
* **Drafting Notes:** Direct summary of the cloud database, spatial clustering parameters, and web GIS interface.

---

# SECTION 2.2: RELATED STUDIES

---

### 2.2.1 Edge Computing in Vehicular Road Sensing: Daud et al. (2023)
* **Study Overview:** *Edge Computing-Enabled Road Condition Monitoring: System Development and Evaluation* (Daud, Amo-Boateng, Owor, Aboah, & Adu-Gyamfi, 2023).
* **Objective & Methodology:**
  * Developed an autonomous vehicular edge unit utilizing an **ESP32 microcontroller (LilyGO T-SIM7000G)**, an **MPU-6050 6-DOF IMU**, and a **GPS module**.
  * Mounted the unit directly on the vehicle's axle (unsprung mass) to acquire vertical vibrations ($a_z$) and satellite telemetry at a high sampling rate of $365\,\text{Hz}$.
  * Compiled machine learning regression routines directly into the ESP32's non-volatile firmware in C++, generating real-time International Roughness Index (IRI) predictions per 0.1-mile roadway segment without cloud connectivity.
* **Empirical Findings:**
  * Validated against a commercial automated road inspection vehicle, achieving a pavement ride-quality classification accuracy of **$96.76\%$** on standard urban test routes.
  * Proved that low-power microcontrollers possess sufficient processing bandwidth to execute real-time road condition inference on moving vehicles.
* **Direct Relevance & Gap Addressed by TrackSense:**
  * *Relevance:* Serves as the primary hardware precedent for TrackSense, validating that an ESP32 microcontroller paired with an IMU and GPS module can operate deterministically under vehicular dynamic conditions.
  * *TrackSense Extension / Gap:* Daud et al. restricted classification to continuous linear roughness regression (IRI). TrackSense expands this paradigm into **discrete multi-class hazard identification** (*Potholes, Speed Bumps, Road Cracks, Uneven Pavement, and Normal Road*) while integrating speed and incline feature injection.

---

### 2.2.2 Real-Time Embedded Deep Learning for Road Classification: Arce-Saenz et al. (2026)
* **Study Overview:** *Real-Time Edge Computing for Road Surface Classification Using Multi-IMU Data and a Hybrid CNN-LSTM Classification Model* (Arce-Saenz, Salazar-Calderón, Galluzzi, Izquierdo-Reyes, & Bustamante-Bello, 2026).
* **Objective & Methodology:**
  * Addressed the deployment of a validated deep learning road surface classification model from an offline research environment into real-time automotive embedded hardware.
  * Deployed a hybrid **CNN-LSTM** architecture onto an industrial automotive embedded PC (**dSPACE MicroAutoBox III**) interfaced with multi-IMU vehicle telemetry.
  * Executed real-time inference across 5 distinct road surface profiles (*smooth asphalt, uneven road, cobblestone, potholes, and speed bumps*).
* **Empirical Findings:**
  * Achieved an **$88\%$ reduction in inference latency** (decreasing from $33.8\,\text{ms}$ in desktop Python to **$4.05\,\text{ms}$** on embedded hardware).
  * Maintained a high weighted-average $F_1$-score of **$0.8751$**, confirming that deep temporal models can classify surface distresses in real time.
* **Direct Relevance & Gap Addressed by TrackSense:**
  * *Relevance:* Confirms that convolutional architectures capture the temporal-spatial dynamics of multi-class road anomalies under real vehicular transit.
  * *TrackSense Extension / Gap:* Arce-Saenz et al. relied on an expensive industrial embedded computer (\$5,000+) consuming substantial power. TrackSense explores whether comparable real-time deep learning classification can be accomplished on an **ultra-low-cost ESP32 microcontroller (\$5) via 1D-CNN INT8 quantization**, drastically reducing per-unit cost for scalable municipal fleet deployment.

---

### 2.2.3 Speed and Terrain Incline Dynamics in Pavement Sensing: Carlos et al. (2018)
* **Study Overview:** *Evaluation of Detection Approaches for Road Anomalies Based on Accelerometer Readings — Addressing Who's Who (RoADS)* (Carlos, Aragón, González, Escalante, & Martínez, 2018).
* **Objective & Methodology:**
  * Established the standardized **Pothole Lab** benchmark to evaluate road anomaly detection techniques across 30 distinct road segments containing known potholes and speed bumps.
  * Evaluated various signal representations (time-domain statistics, FFT, Discrete Wavelet Transforms) and supervised classifiers (Support Vector Machines, Random Forests).
  * Formally investigated how **vehicle speed and road slope** confound inertial signals.
* **Empirical Findings:**
  * Demonstrated that fixed heuristic thresholds degrade significantly across varying driving speeds and road gradients.
  * Proved that supervised machine learning classifiers achieve substantially higher multi-class $F_1$-scores than heuristic thresholding.
* **Direct Relevance & Gap Addressed by TrackSense:**
  * *Relevance:* Establishes the formal theoretical justification for incorporating vehicle velocity and road incline into the detection pipeline.
  * *TrackSense Extension / Gap:* Carlos et al. attempted to filter out and eliminate speed and slope variations using wavelet decomposition prior to classification. In contrast, TrackSense adopts a **multimodal feature-injection architecture**: instantaneous GPS velocity and IMU pitch angle are preserved as explicit parallel input channels, enabling the neural network to learn speed-invariant and incline-conditioned classification boundaries.

---

### 2.2.4 Spatial Deduplication and Verification of Crowdsensed Anomalies: Al-Sabbagh et al. (2023)
* **Study Overview:** *Spatial Clustering and Verification of Crowdsensed Road Anomalies Using Machine Learning* (Al-Sabbagh et al., 2023).
* **Objective & Methodology:**
  * Investigated the spatial aggregation and false-positive filtering of crowdsensed road anomalies collected across mobile vehicular sensor fleets.
  * Implemented the **DBSCAN (Density-Based Spatial Clustering of Applications with Noise)** algorithm to group redundant, spatially proximate GPS coordinates reported across repeated vehicle passes.
* **Empirical Findings:**
  * Demonstrated that single-vehicle edge detections suffer from isolated false-positive rates of $20\text{--}30\%$ due to driver maneuvers and external vibrations.
  * Verified that multi-pass spatial clustering ($\epsilon = 10\text{--}15\,\text{m}$, $\text{MinPts} \ge 3$) successfully eliminates isolated false alarms, achieving a confirmed defect localization accuracy of $>98\%$ ($<2\%$ false-positive rate).
* **Direct Relevance & Gap Addressed by TrackSense:**
  * *Relevance:* Provides the theoretical and algorithmic basis for TrackSense's cloud-side spatial deduplication engine.
  * *TrackSense Extension / Gap:* While Al-Sabbagh et al. focused solely on clustering coordinate points, TrackSense couples PostGIS DBSCAN deduplication with a **dynamic slope-weighted composite severity score** ($S_{\text{comp}} = S_{\text{raw}} \cdot w_{\text{slope}}$), rendering prioritized hazard clusters directly onto an open-source municipal Web GIS dashboard.

---

### 2.2.5 Synthesis and Research Gap Analysis

#### A. Thematic Synthesis Matrix
Table 2.1 provides a structured comparison of the four core precedent studies against TrackSense across five essential architectural dimensions.

*Table 2.1. Thematic Synthesis and Comparative Benchmark Matrix.*

| Architectural Dimension | Daud et al. (2023) | Arce-Saenz et al. (2026) | Carlos et al. (2018) | Al-Sabbagh et al. (2023) | **TrackSense (Proposed)** |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Sensing Hardware** | ESP32 + MPU-6050 + GPS | Multi-IMU Setup | Tri-axial Accelerometer | Mobile Fleet Sensors | **ESP32 + ICM-20948 (6-DOF) + NEO-6M GNSS** |
| **Edge Hardware Tier** | Low-Cost Microcontroller | Industrial PC (dSPACE) | Offline Desktop Benchmark | Offline Mobile Logging | **Low-Cost Microcontroller (ESP32 via TinyML)** |
| **Classification Scope** | Continuous Roughness (IRI) | 5 Surface Classes | Multi-Class Anomalies | Binary Anomaly Detection | **5 Discrete Hazard Classes (Multi-Class)** |
| **Velocity & Incline Handling** | Uncompensated Speed | Fixed Testing Speed | Wavelet Filtering (Removed) | Spatial Filtering Only | **Parallel Feature Injection ($v_{\text{gps}}$ & Pitch $\theta$)** |
| **Spatial Deduplication & GIS** | None (Local Logging) | None (In-Vehicle Active) | None (Virtual Road Lab) | Offline DBSCAN Clustering | **PostGIS DBSCAN + Slope-Weighted Web GIS** |

#### B. Identified Research Gaps Addressed by TrackSense
The synthesis of the four foundational studies highlights three critical research gaps in current automated road condition monitoring:

1. **The Cost-Compute Divide in Edge AI:** Prior works either deploy simple regression/heuristics on low-cost microcontrollers (*Daud et al., 2023*) or require expensive, power-heavy industrial embedded computers to execute deep convolutional models (*Arce-Saenz et al., 2026*). TrackSense bridges this divide by deploying a **quantized INT8 1D-CNN directly on a low-cost ESP32 microcontroller via TinyML**, achieving high-fidelity multi-class classification within a sub-\$50 hardware envelope.
2. **Context-Aware Speed and Incline Modeling:** While the literature acknowledges that vehicle velocity and terrain incline distort vibration profiles (*Carlos et al., 2018*), existing solutions attempt to filter these variables out or ignore slope entirely. TrackSense preserves these signals as **contextual inputs**, decoupling static gravity via orientation filtering while feeding normalized speed directly into the neural network.
3. **End-to-End Cyber-Physical Loop:** Existing studies frequently stop at classification accuracy or offline spatial clustering (*Al-Sabbagh et al., 2023*). TrackSense realizes a **complete closed-loop architecture**: integrating edge sensing, event-driven cellular telemetry, PostGIS DBSCAN deduplication, downhill-weighted hazard prioritization, and an interactive municipal Web GIS dashboard for public works decision-makers.

---

## Complete Bibliographic Reference List

1. Al-Sabbagh, M., et al. (2023). Spatial clustering and verification of crowdsensed road anomalies using machine learning. *IEEE Access, 11*, 45120–45133. https://doi.org/10.1109/ACCESS.2023.3273180
2. Arce-Saenz, L. A., Salazar-Calderón, L. A., Galluzzi, R., Izquierdo-Reyes, J., & Bustamante-Bello, R. (2026). Real-time edge computing for road surface classification using multi-IMU data and a hybrid CNN-LSTM classification model. *Sensors, 26*(13), Article 4078. https://doi.org/10.3390/s26134078
3. ASTM International. (2020). *Standard practice for roads and parking lots pavement condition index surveys* (ASTM Standard D6433-20). ASTM International. https://doi.org/10.1520/D6433-20
4. Carlos, M. R., Aragón, M. E., González, L. C., Escalante, H. J., & Martínez, F. (2018). Evaluation of detection approaches for road anomalies based on accelerometer readings—Addressing who's who. *IEEE Transactions on Intelligent Transportation Systems, 19*(10), 3334–3343. https://doi.org/10.1109/TITS.2017.2773084
5. Daud, A., Amo-Boateng, M., Owor, N. J., Aboah, A., & Adu-Gyamfi, Y. (2023). *Edge computing-enabled road condition monitoring: System development and evaluation*. arXiv. https://arxiv.org/abs/2310.05321
6. Zaidi, S. A. R., Hayajneh, A. M., Hafeez, M., & Ahmed, Q. Z. (2022). Unlocking edge intelligence through tiny Machine Learning (TinyML). *IEEE Access, 10*, 100867–100877. https://doi.org/10.1109/ACCESS.2022.3207200

