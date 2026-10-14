# TrackSense: Comprehensive Project Knowledge Base (Chapters 1 to 3)

> **Document Type:** Master Thesis Knowledge Base & AI Reviewer Context  
> **System Name:** TrackSense (IoT Edge-Computed Road Hazard Detection, Mapping, and Visualization System)  
> **Target Geographic Setting:** Naga City and Camarines Sur, Philippines  
> **Academic Scope:** Chapters 1 (Introduction), 2 (Theoretical Background & Literature Review), and 3 (Methodology)  
> **Target Evaluation Vehicle:** Standard Passenger Sedan (Urban Speed Envelope: 5 to 40 km/h)  
> **Hardware Node Budget:** Sub-$50 IoT Edge Sensing Unit; $0.00 / ₱0.00 Cloud/Software Operational Costs  

---

## Table of Contents
1. [Project Executive Overview](#1-project-executive-overview)
2. [Chapter 1: Introduction](#2-chapter-1-introduction)
   - 1.1 [Background of the Study](#11-background-of-the-study)
   - 1.2 [Statement of the Problem & Research Questions](#12-statement-of-the-problem--research-questions)
   - 1.3 [Significance of the Study](#13-significance-of-the-study)
   - 1.4 [Objectives of the Study](#14-objectives-of-the-study)
   - 1.5 [Scope and Delimitations](#15-scope-and-delimitations)
3. [Chapter 2: Theoretical Background & Review of Related Literature](#3-chapter-2-theoretical-background--review-of-related-literature)
   - 2.1 [Theoretical Foundations & Mathematical Formulations](#21-theoretical-foundations--mathematical-formulations)
     - 2.1.1 [Road Surface Anomalies & Kinematic Signatures (ASTM D6433)](#211-road-surface-anomalies--kinematic-signatures-astm-d6433)
     - 2.1.2 [Suspension Dynamics: Sprung vs. Unsprung Mass (2-DOF Quarter-Car Model)](#212-suspension-dynamics-sprung-vs-unsprung-mass-2-dof-quarter-car-model)
     - 2.1.3 [Six Degrees of Freedom (6-DOF) Kinematics (SAE J670)](#213-six-degrees-of-freedom-6-dof-kinematics-sae-j670)
     - 2.1.4 [Road Incline, Pitch Angle & AASHTO Stopping Sight Distance](#214-road-incline-pitch-angle--aashto-stopping-sight-distance)
     - 2.1.5 [Digital Signal Conditioning: Frequency Regimes & Bandpass Filtering](#215-digital-signal-conditioning-frequency-regimes--bandpass-filtering)
     - 2.1.6 [Velocity Dynamics, Doppler GNSS Speed & Normalization](#216-velocity-dynamics-doppler-gnss-speed--normalization)
     - 2.1.7 [Temporal Sliding Windowing & Boundary Preservation](#217-temporal-sliding-windowing--boundary-preservation)
     - 2.1.8 [One-Dimensional Convolutional Neural Networks (1D-CNN)](#218-one-dimensional-convolutional-neural-networks-1d-cnn)
     - 2.1.9 [Embedded TinyML, Uniform Affine PTQ & Static Tensor Arena](#219-embedded-tinyml-uniform-affine-ptq--static-tensor-arena)
     - 2.1.10 [Spatial DBSCAN Clustering & Multi-Criteria Hazard Weighting](#2110-spatial-dbscan-clustering--multi-criteria-hazard-weighting)
   - 2.2 [Consolidated Hardware & Calibration Materials](#22-consolidated-hardware--calibration-materials)
   - 2.3 [Review of Related Studies, Thematic Synthesis & Research Gaps](#23-review-of-related-studies-thematic-synthesis--research-gaps)
     - 2.3.1 [Daud et al. (2023) — Microcontroller Roughness Regression](#231-daud-et-al-2023--microcontroller-roughness-regression)
     - 2.3.2 [Arce-Saenz et al. (2026) — Industrial Automotive PC Deep Learning](#232-arce-saenz-et-al-2026--industrial-automotive-pc-deep-learning)
     - 2.3.3 [Carlos et al. (2018) — Speed & Slope Confounding Dynamics](#233-carlos-et-al-2018--speed--slope-confounding-dynamics)
     - 2.3.4 [Al-Sabbagh et al. (2023) — Spatial Consensus DBSCAN Verification](#234-al-sabbagh-et-al-2023--spatial-consensus-dbscan-verification)
     - 2.3.5 [Comparative Synthesis Matrix & Three Core Research Gaps](#235-comparative-synthesis-matrix--three-core-research-gaps)
4. [Chapter 3: Methodology & System Engineering](#4-chapter-3-methodology--system-engineering)
   - 3.1 [System Model Overview & Architecture Pipeline](#31-system-model-overview--architecture-pipeline)
   - 3.2 [Phase 1: Data Acquisition & Preprocessing Pipeline](#32-phase-1-data-acquisition--preprocessing-pipeline)
   - 3.3 [Phase 2: 1D-CNN Model Architecture & Offline Training](#33-phase-2-1d-cnn-model-architecture--offline-training)
   - 3.4 [Phase 3: INT8 Model Quantization & FreeRTOS Dual-Core Deployment](#34-phase-3-int8-model-quantization--freertos-dual-core-deployment)
   - 3.5 [Phase 4: Event-Driven Telemetry & Cloud PostGIS Archival](#35-phase-4-event-driven-telemetry--cloud-postgis-archival)
   - 3.6 [Phase 5: Spatial DBSCAN Analytics & Web GIS Dashboard](#36-phase-5-spatial-dbscan-analytics--web-gis-dashboard)
   - 3.7 [Bill of Materials & Zero-Cost Software Architecture](#37-bill-of-materials--zero-cost-software-architecture)
   - 3.8 [Project Timeline, WBS & Gantt Schedule](#38-project-timeline-wbs--gantt-schedule)
   - 3.9 [Testing, Calibration & Performance Validation Framework](#39-testing-calibration--performance-validation-framework)
5. [Canonical Master Bibliography (IEEE Format)](#5-canonical-master-bibliography-ieee-format)

---

# 1. Project Executive Overview

* **Core Problem:** Municipal road networks in developing regions (such as Local Government Units in the Philippines) experience rapid surface degradation driven by heavy traffic, monsoon precipitation, and sub-base moisture infiltration. Current municipal road maintenance relies on manual surveys (DPWH ROCOND) or reactive citizen complaints, resulting in hazardous inspection conditions, delayed repairs, high vehicle operating costs, and traffic accidents.
* **Commercial Profilometer Barrier:** High-precision laser inspection vans cost between $150,000 and $300,000, making continuous local fleet monitoring impossible for LGUs.
* **Existing IoT Road Sensing Limitations:**
  1. *In-Cabin Mounting:* Smartphone or dashboard sensors suffer from vehicle suspension damping that attenuates pavement impact signals above 15 Hz.
  2. *Excessive Cellular Telemetry Overhead:* Streaming continuous raw vibration streams quickly consumes megabytes per minute, generating prohibitive cellular data charges.
  3. *Heuristic Thresholding Vulnerability:* Basic acceleration thresholds produce high false-positive rates by confusing routine maneuvers (braking, turning, idling) or benign traffic features (speed bumps) with severe hazards.
  4. *Speed & Slope Invariance Failure:* Variations in vehicle velocity and road grade distort impact durations and leak static gravity into sensing axes.
  5. *Lack of Closed-Loop Spatial Triage:* Academic systems output flat, unweighted coordinates or lack an operational Web GIS platform.
* **TrackSense Technological Solution:**
  - **Bilateral Unsprung Mass Sensing:** Dual 6-DOF IMUs (TDK InvenSense ICM-20948) mounted directly on the front-left and front-right wheel assemblies (steering knuckles/control arms) sampled synchronously at 100 Hz over Fast-Mode I²C.
  - **Embedded Edge Computing (TinyML):** An 8-bit quantized 1D Convolutional Neural Network (1D-CNN) running locally on an ESP32-WROOM-32 microcontroller under FreeRTOS, classifying 5 surface conditions within a static 30 KB SRAM Tensor Arena.
  - **Multimodal Feature Injection:** Fusing 12 bilateral IMU kinematic channels with normalized GPS Doppler velocity ($\hat{v}$) into a structured $[64 \times 13]$ 2D tensor, making classification invariant to driving speed (5–40 km/h).
  - **Event-Driven Telemetry:** Transmitting compact JSON payloads over MQTT (TLS v1.2, QoS 1) only when a defect is detected with confidence $P \ge 0.75$ and speed $v_{\text{gps}} \ge 5\text{ km/h}$.
  - **Cloud PostGIS Deduplication:** Native PostgreSQL `ST_ClusterDBSCAN` ($\varepsilon = 10\text{ m}$, $\text{MinPts} = 3$) filtering single-pass sensor drift and transient false alarms into unified defect centroids.
  - **2D Municipal Hazard Prioritization:** Evaluating physical shock severity ($|a_z|$ per ASTM D6433) against road slope grade ($G = \tan\theta \times 100\%$ per AASHTO) to output operational Priority 1 to 4 ratings.
  - **Zero-Cost Web GIS Dashboard:** A React.js + Leaflet.js single-page application over OpenStreetMap raster tiles featuring color-coded priority pins, `Leaflet.heat` corridor heatmaps, and an interactive 64-sample vertical shockwave verification modal (Chart.js), with strictly **zero work-order management** complexity.

---

# 2. Chapter 1: Introduction

## 1.1 Background of the Study
* **Infrastructure Significance:** Road networks underpin public safety, economic productivity, and regional mobility. Surface distresses—potholes, cracks/joints, and uneven pavement—cause continuous vehicle damage (tire punctures, bent rims, suspension wear) and elevate collision risks [1], [2].
* **Global and Local Burden:** The World Health Organization (WHO) *Global Status Report on Road Safety 2023* attributes approximately 1.19 million annual road fatalities globally to unsafe road infrastructure, heavily impacting vulnerable users (motorcyclists, cyclists, pedestrians) [2]. In the Philippines, the Department of Public Works and Highways (DPWH) *Road Condition and Inventory Survey Manual (ROCOND)* documents the accelerating effect of seasonal heavy rainfall and poor sub-surface drainage on asphalt fatigue [1].
* **Municipal Operational Bottleneck:** LGUs and city engineering offices rely on scheduled manual visual surveys or citizen complaint hotlines. Visual surveys are hazardous for field personnel, labor-intensive, infrequent, and subjective; citizen reports arrive only after vehicle damage or accidents have already occurred [1], [4].
* **Automated ITS Paradigms & The Processing Gap:**
  - *Computer Vision:* Dashcam/drone video processed via deep CNNs provides rich visual context [3]. However, vision systems require costly GPU hardware, degrade severely under poor lighting, night driving, rain, or glare, and raise public privacy concerns [3], [4].
  - *Vibration Sensing:* Vehicle-mounted accelerometers offer an energy-efficient, weather-resilient, low-cost alternative [4]. Yet existing systems either stream raw data over cellular networks (creating prohibitive bandwidth costs) or rely on rudimentary thresholding that cannot distinguish benign speed bumps or turning maneuvers from structural pavement cavities [1], [4].
* **Proposed Solution (*TrackSense*):** An edge-computed IoT vehicular sensing system combining dual unsprung inertial sensing, on-device TinyML inference on an ESP32, event-driven cellular telemetry, and an open-source municipal Web GIS platform.

## 1.2 Statement of the Problem & Research Questions
Existing vibration-based monitoring systems face five critical technical challenges: (1) in-cabin sensor attenuation from vehicle suspension dampers, (2) transient driving maneuvers causing false positives, (3) vehicle speed variations altering vibration amplitudes, (4) raw sensor data streaming congesting cellular bandwidth, and (5) a lack of operational municipal interfaces translating detections into prioritized maintenance triage.

### Research Questions (RQs):
1. **Hardware and Sensing Integration:** How can a vehicle-mounted embedded sensing system utilizing an ESP32 microcontroller, dual 6-DOF IMUs mounted on the unsprung front wheel assemblies, a GNSS module, and a 4G LTE wireless modem be integrated to reliably capture synchronous road surface kinematic excitations during transit?
2. **Dataset Acquisition and Characterization:** How can vehicular kinematic time-series data representing five distinct pavement conditions—potholes, speed bumps, road cracks, uneven roads (including depressions and surface corrugations), and normal baseline pavement—be systematically collected, preprocessed, and annotated under variable vehicle operating speeds?
3. **Edge TinyML Classification:** How can digital signal conditioning and an 8-bit quantized One-Dimensional Convolutional Neural Network (1D-CNN) running locally on the ESP32 via TinyML accurately classify road surface anomalies while rejecting non-hazard driving maneuvers (such as turning, braking, and engine idling vibrations)?
4. **Cellular Telemetry and Spatial Deduplication:** How can event-driven hazard telemetry payloads be reliably transmitted over cellular networks without bandwidth overhead, and how can the cloud database implement spatial DBSCAN clustering to automatically merge multi-pass GPS detections into verified, deduplicated hazard markers with composite hazard severity scoring?
5. **Municipal Web GIS Decision Support:** How can an interactive Web GIS dashboard present deduplicated spatial hazard maps, localized density heatmaps, and slope-weighted severity levels (Priority 1 to 4) tailored specifically for Local Government Unit (LGU) public works engineering offices?

## 1.3 Significance of the Study
* **Local Government Units (LGUs) & Municipal Engineering Offices:** Enables passive, continuous pavement monitoring using existing municipal service fleets (utility pickups, patrol vehicles, waste collection trucks), shifting maintenance from reactive crisis repair to proactive, data-driven scheduling.
* **Motorists, Commuters & Public Utility Vehicle (PUV) Operators:** Accelerates defect repair times, mitigating emergency braking, swerving collisions, motorcycle crashes, and reducing vehicle maintenance costs.
* **National Transportation Authorities (DPWH) & Planners:** Complements macro-level highway surveys with dense, granular data on municipal secondary and tertiary distributor roads.
* **Academic Community & TinyML Researchers:** Demonstrates unattenuated unsprung dual-IMU sensing, deterministic INT8 1D-CNN execution within a static 30 KB Tensor Arena on a sub-$50 node, and closed-loop PostGIS spatial consensus.

## 1.4 Objectives of the Study
* **General Objective:** Design, develop, and evaluate an edge-computed vehicular road hazard monitoring and mapping system (*TrackSense*) integrating vehicle-mounted inertial sensing, embedded TinyML classification, and an interactive municipal Web GIS dashboard.
* **Specific Objectives:**
  1. Design and develop a compact vehicle-mounted sensing unit continuously acquiring inertial and GPS data during transit.
  2. Collect and annotate a road surface vibration dataset across five classes (*Pothole*, *Speed Bump*, *Road Crack*, *Uneven Pavement*, *Normal Road*) at varying vehicle speeds across roads in Naga City, Camarines Sur.
  3. Train and deploy an INT8-quantized 1D-CNN TinyML classifier on the ESP32 for real-time edge inference without transmitting raw sensor data.
  4. Implement an event-driven Wi-Fi/cellular telemetry pipeline transmitting confirmed hazard payloads to a cloud PostGIS database that executes spatial DBSCAN clustering.
  5. Develop an interactive Web GIS dashboard visualizing deduplicated hazards, density heatmaps, and slope-weighted severity levels (Priority 1 to 4).

## 1.5 Scope and Delimitations
* **[A] Targeted Conditions (5 Classes):** Potholes, road cracks/joints, uneven pavement, speed bumps, and normal road.
* **[B] Geographic Area & Test Vehicle:** Public roads across Naga City and neighboring municipalities within Camarines Sur, Philippines, evaluated on a standard passenger sedan.
* **[C] Speed Envelope:** Operating speeds from $5\text{ to }40\text{ km/h}$. Standstill gate suppresses recordings below $3\text{ km/h}$.
* **[D] Sensor Placement:** Dual IMUs mounted on the unsprung mass of the front-left and front-right wheel assemblies.
* **[E] Localization:** GNSS coordinates and Doppler-derived ground speed.
* **[F] Edge AI Target:** 8-bit quantized 1D-CNN executed locally on ESP32; target Macro $F_1$-score $\ge 0.88$; zero raw data transmission.
* **[G] Environmental Boundary:** Dry pavement and normal weather conditions only. Rainy, wet, or flooded pavement is excluded.
* **[H] Diagnostic Delimitation:** Surface-level anomaly mapping based on vehicle kinematic response; no subsurface structural or ground-penetrating radar profiling.
* **[I] Operational Scope:** Research prototype for municipal hazard mapping and triage. Strictly **no** work-order management or repair status tracking (`Reported`, `Under Review`, `Repaired`).

---

# 3. Chapter 2: Theoretical Background & Review of Related Literature

## 2.1 Theoretical Foundations & Mathematical Formulations

### 2.1.1 Road Surface Anomalies & Kinematic Signatures (ASTM D6433)
Governed by ASTM D6433 (*Standard Practice for Roads and Parking Lots Pavement Condition Index Surveys*) [7]. Surface defects translate into dynamic mechanical excitations as tires traverse surface elevations or cavities.

*Table 2.1: Physical Characteristics and Kinematic Vibration Signatures of Road Conditions.*
| Class | Physical Description & Dimensions | ASTM D6433 Designation | Characteristic Kinematic Profile | Temporal Duration ($\Delta t$) | Operational Priority |
| :--- | :--- | :--- | :--- | :---: | :--- |
| **Pothole** | Localized cavity ($2\text{--}8\,\text{cm}$ depth, steep edges) | Potholes (Structural Distress) | Sharp downward wheel drop followed by high-$g$ rebound shock ($a_z$) | $< 200\,\text{ms}$ | Critical Structural Hazard |
| **Speed Bump** | Engineered asphalt mound ($5\text{--}12\,\text{cm}$ height, convex) | Traffic Calming Feature (Non-defect) | Smooth, symmetrical vertical heave ($a_z$) paired with forward pitch tilt ($\omega_y$) | $500\text{--}1500\,\text{ms}$ | Benign Infrastructure |
| **Road Crack / Joint** | Narrow fissure ($>1\,\text{cm}$ aperture width) | Longitudinal & Transverse Cracks | Low-amplitude, high-frequency vertical acceleration bursts ($a_z$); minimal pitch | $< 80\,\text{ms}$ | Low-Severity Defect |
| **Uneven Pavement** | Continuous rutting, corrugation, or sunken patches ($>2\,\text{s}$) | Rutting, Corrugation, Weathering | Sustained elevated vertical variance ($\sigma_z^2$) and RMS energy across consecutive windows | $> 2000\,\text{ms}$ | Cumulative Degradation |
| **Normal Road** | Undamaged planar asphalt or concrete roadway | Baseline Pavement Condition | Minimal dynamic excitation centered around static gravitational baseline ($1g$) | Continuous | Planar Baseline (Non-Hazard) |

### 2.1.2 Suspension Dynamics: Sprung vs. Unsprung Mass (2-DOF Quarter-Car Model)
* **Mathematical Model:** Formulated by Gillespie [8], the 2-DOF quarter-car model partitions vehicle dynamics into:
  - **Sprung Mass ($m_s$):** Vehicle body, chassis, passenger compartment ($\approx 1\text{--}2\text{ Hz}$ bounce resonance).
  - **Unsprung Mass ($m_u$):** Wheel hub, tire, brake assembly, steering knuckle ($\approx 10\text{--}15\text{ Hz}$ wheel-hop resonance).
* **Mechanical Low-Pass Filtering:** The vehicle suspension spring ($k_s$) and shock absorber damper ($c_s$) physically attenuate high-frequency road excitations above 15 Hz before they reach the cabin.
* **Instrumentation Rationale:** Mounting sensors directly on the **unsprung front wheel assemblies** captures unattenuated impact transients at the point of tire-road contact [9].
* **Bilateral Differential Observability:** Instrumenting both front wheels distinguishes unilateral impacts (potholes or edge cracks hit by a single wheel) from bilateral axle excitations (full-width speed bumps and transverse joints).

### 2.1.3 Six Degrees of Freedom (6-DOF) Kinematics (SAE J670)
Rigid-body vehicle motion is tracked across orthogonal translational and rotational coordinates defined by SAE J670 [10]:
$$\mathbf{a}(t) = \begin{bmatrix} a_x(t) \\ a_y(t) \\ a_z(t) \end{bmatrix}, \quad \mathbf{\omega}(t) = \begin{bmatrix} \omega_x(t) \\ \omega_y(t) \\ \omega_z(t) \end{bmatrix}$$
* $a_x$: Longitudinal (acceleration/braking).
* $a_y$: Lateral (cornering/centrifugal swerve).
* $a_z$: Vertical (road surface displacement).
* $\omega_x$: Roll rate (body roll during cornering or unilateral bump).
* $\omega_y$: Pitch rate (chassis pitch during braking or over speed bumps).
* $\omega_z$: Yaw rate (directional steering heading changes).
* *Significance:* Evaluating $a_z$ alone causes ambiguity; measuring all 6-DOF enables the model to reject non-hazard vehicle maneuvers (braking, turning).

### 2.1.4 Road Incline, Pitch Angle & AASHTO Stopping Sight Distance
* **Gravitational Leakage:** Road incline $\theta$ tilts the IMU reference frame, projecting static gravity into the longitudinal axis ($a_x = a_{x,\text{dynamic}} - g \sin\theta$) and reducing the vertical resting baseline ($a_z = a_{z,\text{dynamic}} + g \cos\theta$).
* **Complementary Filter Pitch Estimation:** Fusing low-frequency accelerometer tilt with high-frequency gyroscope angular rate [11]:
  $$\theta[k] = \alpha \cdot \left(\theta[k-1] + \omega_y[k] \Delta t\right) + (1 - \alpha) \cdot \arctan\left(\frac{a_x[k]}{\sqrt{a_y[k]^2 + a_z[k]^2}}\right)$$
  where $\Delta t = 0.01\text{ s}$ ($100\text{ Hz}$) and $\alpha = 0.98$ (blending time constant filtering impact shocks while tracking topographical incline).
* **Percent Road Grade ($G$):**
  $$G = \tan(\theta) \times 100\%$$
* **AASHTO Stopping Sight Distance ($d_{\text{stop}}$):** Per AASHTO Green Book [12]:
  $$d_{\text{stop}} = 0.278 V t_{\text{pr}} + \frac{V^2}{254 (f_b \pm G/100)}$$
  Downhill grades ($-G$) substantially increase braking distances, providing physical justification for elevating downhill defects to higher priority tiers.

### 2.1.5 Digital Signal Conditioning: Frequency Regimes & Bandpass Filtering
Vehicle vertical vibration spectrum partitions into three distinct regimes [13], [14]:
1. **Quasi-Static Gravitational & Gradient Band ($0\text{--}0.5\text{ Hz}$):** Constant $1g$ gravity, sustained road grade tilt, propulsion/braking forces.
2. **Pavement Anomaly & Suspension Band ($0.5\text{--}15\text{ Hz}$):** Transient road impact shocks, chassis bounce, and wheel-hop dynamics.
3. **High-Frequency Powertrain Noise Band ($>15\text{ Hz}$):** Engine cylinder combustion (20–50 Hz), transmission gear meshing, structural acoustic vibrations.
* **Cascaded Bandpass Filter:** A 1st-order High-Pass Filter ($f_c = 0.5\text{ Hz}$) decouples gravity, followed by a 1st-order Low-Pass Filter ($f_c = 15.0\text{ Hz}$) attenuating engine noise, isolating true road impact dynamics.

### 2.1.6 Velocity Dynamics, Doppler GNSS Speed & Normalization
* **Kinematic Velocity Effect:** Higher speeds compress impact duration into sharp high-$g$ spikes; lower speeds broaden the pulse across longer intervals with lower peak amplitude [16].
* **Doppler Velocity Measurement:** The u-blox NEO-M8N calculates ground velocity via satellite carrier frequency Doppler shift rather than coordinate differencing, achieving $0.05\text{ m/s}$ ($0.18\text{ km/h}$) accuracy without position jitter amplification [15].
* **Min-Max Feature Scaling:**
  $$\hat{v}[k] = \frac{v_{\text{gps}}[k]}{v_{\max}}, \quad v_{\max} = 40.0\text{ km/h}$$
* **Standstill Gating:** Recordings suppressed below $3\text{ km/h}$ to prevent engine idling vibrations or door slams from triggering false detections.

### 2.1.7 Temporal Sliding Windowing & Boundary Preservation
* Continuous time-series partitioned into structured windows of length $N = 64\text{ samples}$ ($0.64\text{ s}$ @ $100\text{ Hz}$) with $50\%$ stride ($S = 32\text{ samples} = 0.32\text{ s}$) [13], [14].
* **Boundary Truncation Prevention:** Overlapping buffers guarantee that brief transient events (potholes $<200\text{ ms}$) arriving at window borders are captured intact in at least one window.

### 2.1.8 One-Dimensional Convolutional Neural Networks (1D-CNN)
* 1D-CNNs slide temporal kernels across sequential time steps across all channels simultaneously [17].
* **Temporal Convolution Equation:**
  $$y_j[t] = f\left(\sum_{c=1}^C \sum_{\tau=0}^{k_w - 1} w_{j,c}[\tau] \cdot x_c[t - \tau] + b_j\right)$$
  where $C = 13$ channels, $k_w = 3$ kernel size, $f(z) = \max(0, z)$ ReLU activation.
* **Softmax Probability Distribution:**
  $$P(y = m \mid \mathbf{X}) = \frac{\exp(z_m)}{\sum_{k=1}^M \exp(z_k)}, \quad M = 5$$

### 2.1.9 Embedded TinyML, Uniform Affine PTQ & Static Tensor Arena
* **Uniform Affine Post-Training Quantization (PTQ):** Maps continuous floating-point values $r \in [\alpha, \beta]$ to signed 8-bit integers $q \in [-128, 127]$ [18], [19]:
  $$q = \text{round}\left(\frac{r}{S}\right) + Z$$
  $$S = \frac{\beta - \alpha}{q_{\max} - q_{\min}}, \quad Z = \text{round}\left(\frac{-\alpha}{S}\right) + q_{\min}$$
* **Memory & Performance Impact:** 75% memory footprint reduction ($293.7\text{ KB} \rightarrow 73.4\text{ KB}$), enabling single-cycle integer ALU operations.
* **Static Tensor Arena:** All model tensors execute within a pre-allocated static 30 KB SRAM buffer in TFLite Micro, eliminating dynamic heap fragmentation (`malloc`/`free`) and preventing memory exhaustion crashes [20].

### 2.1.10 Spatial DBSCAN Clustering & Multi-Criteria Hazard Weighting
* **Density-Based Spatial Clustering of Applications with Noise (DBSCAN):** Groups spatial coordinates using an epsilon radius $\varepsilon = 10\text{ m}$ and minimum core points $\text{MinPts} = 3$ [21], [22].
* Discards isolated single-pass false alarms as noise; computes geometric centroids $(\bar{\lambda}, \bar{\varphi})$ for confirmed clusters.
* Weighted by road gradient slope to support municipal risk triage.

---

## 2.2 Consolidated Hardware & Calibration Materials

*Table 2.2.1: Consolidated Hardware and Sensing Component Summary.*
| Category | Component | Technical Specifications & Role |
| :--- | :--- | :--- |
| **Edge Processing** | ESP32-WROOM-32 | Dual-core Xtensa LX6 @ 240 MHz, 520 KB SRAM, 4 MB Flash; executes FreeRTOS tasks, DSP filtering, and INT8 TFLite Micro inference [26]. |
| **Inertial Sensing** | Dual TDK InvenSense ICM-20948 (2 Units) | 6-DOF IMUs ($\pm 16g$ accel, $\pm 2000^\circ/\text{s}$ gyro) mounted on left (0x68) and right (0x69) front wheel steering knuckles; polled over Fast-Mode I²C (400 kHz) at 100 Hz [24]. |
| **Localization** | u-blox NEO-M8N GNSS Module | 72-channel concurrent GPS/GLONASS receiver; Doppler ground speed ($0.05\text{ m/s}$) and geodetic coordinates at 5–10 Hz over UART (38,400 bps) [25]. |
| **Cellular Uplink** | 4G LTE USB Wi-Fi Modem Stick | Autonomous 4G LTE cellular connection; broadcasts local 2.4 GHz 802.11 b/g/n Wi-Fi hotspot in-cabin for ESP32 MQTT telemetry. |
| **Power Management** | Automotive 12V-to-Dual 5V USB Adapter | Step-down buck regulator converting 12V DC cigarette lighter socket to dual 5.0V @ 2.4A USB ports (independent feeds for ESP32 and LTE modem). |
| **Enclosures** | Custom 3D-Printed Housings | Heat-resistant PETG/ABS enclosures; weatherproof wheel-mount pods and central cabin housing. |

*Table 2.2.2: Calibration and Benchtop Materials Summary.*
| Material | Specification | Role in Calibration (Section 3.5.1) |
| :--- | :--- | :--- |
| **Digital Inclinometer** | $0.02^\circ$ resolution spirit level | Ground-truth angular reference for static leveling and zero-plane alignment. |
| **Granite Surface Plate** | Certified laboratory grade | Vibration-isolated horizontal datum for zero-$g$ offset nulling and gyro bias drift calculation. |
| **Geodetic Benchmark** | Surveyed open-sky point | Reference coordinate to verify GNSS cold start TTFF ($\le 35\text{ s}$), satellite count ($N_{\text{sat}} \ge 6$), and CEP. |
| **Vernier Depth Gauge & Ruler** | Calibrated metric gauge ($0.05\text{ mm}$) | Measures physical defect depths ($2\text{--}8\text{ cm}$), crack widths ($>1\text{ cm}$), and bump heights ($5\text{--}12\text{ cm}$). |

---

## 2.3 Review of Related Studies, Thematic Synthesis & Research Gaps

### 2.3.1 Daud et al. (2023) — Microcontroller Roughness Regression
* **System Architecture:** ESP32 (LilyGO T-SIM7000G) + MPU-6050 mounted on the unsprung rear axle, sampling vertical acceleration at 365 Hz with GPS speed and coordinates [28].
* **Methodology:** C++ firmware computed statistical energy features to predict International Roughness Index (IRI) over 0.1-mile segments.
* **Findings:** Achieved 96.76% ride-quality accuracy on paved roads, declining to 63.15% on unpaved roads.
* **Limitations:** Scalar roughness only; cannot detect or classify discrete defects (potholes, cracks, bumps); did not decouple road incline or normalize velocity.

### 2.3.2 Arce-Saenz et al. (2026) — Industrial Automotive PC Deep Learning
* **System Architecture:** Multi-IMU array on vehicle suspension interfaced with an industrial automotive computer (dSPACE MicroAutoBox III) [29].
* **Methodology:** Hybrid 1D-CNN + LSTM classifying 5 surface categories (asphalt, uneven, cobblestone, potholes, speed bumps).
* **Findings:** Embedding in dSPACE hardware yielded an 88% latency reduction ($33.8\text{ ms} \rightarrow 4.05\text{ ms}$) with weighted-average $F_1$-score of 0.8751.
* **Limitations:** Cost-prohibitive ($several thousand dollars); high power draw; fixed speed; no integration of road incline or GPS velocity.

### 2.3.3 Carlos et al. (2018) — Speed & Slope Confounding Dynamics
* **System Architecture:** Tri-axial accelerometer in-cabin floor; evaluated across 30 real-world segments in the Pothole Lab dataset [16].
* **Methodology:** Investigated speed variations and road slope effects; compared time-domain, FFT, and DWT wavelet features with SVM and Random Forests.
* **Findings:** Speed alters impact shock duration and amplitude; road grade induces gravitational leakage. Supervised ML proved superior to heuristic thresholds.
* **Limitations:** Treated speed and slope as undesirable noise, suppressing them via wavelet decomposition rather than injecting them as contextual features.

### 2.3.4 Al-Sabbagh et al. (2023) — Spatial Consensus DBSCAN Verification
* **System Architecture:** In-cabin smartphone/fleet crowdsensing [22].
* **Methodology:** Applied DBSCAN ($\varepsilon = 10\text{--}15\text{ m}$, $\text{MinPts} \ge 3$) to aggregate multi-pass crowdsensed coordinates.
* **Findings:** Raw single-pass false positives were 20–30%; multi-pass DBSCAN achieved $>98\%$ verification accuracy, reducing residual false alarms to $<2\%$.
* **Limitations:** Offline coordinate deduplication only; lacked physical severity scoring, road grade risk weighting, or municipal GIS integration.

### 2.3.5 Comparative Synthesis Matrix & Three Core Research Gaps

*Table 2.3: Thematic Synthesis and Comparative Benchmark Matrix.*
| Architectural Dimension | Daud et al. (2023) [28] | Arce-Saenz et al. (2026) [29] | Carlos et al. (2018) [16] | Al-Sabbagh et al. (2023) [22] | TrackSense (Proposed System) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Sensing Hardware & Placement** | ESP32 + MPU-6050 (Unsprung Rear Axle) | Multi-IMU Array (Suspension Arms) | Tri-axial Accel (In-Cabin Floor) | Smartphone / Fleet Sensors (In-Cabin) | **ESP32 + Dual ICM-20948 (Front Wheel Unsprung) + NEO-M8N GNSS** |
| **Compute & Processing Tier** | Microcontroller (C++ Firmware) | Industrial PC (dSPACE MicroAutoBox) | Offline Desktop (MATLAB/Python) | Offline Cloud Server (Post-Processing) | **Low-Cost Microcontroller (ESP32 via TinyML INT8)** |
| **Classification Scope & Granularity** | Continuous IRI Roughness Index | 5 Surface Classes (Hybrid CNN-LSTM) | Multi-Class Anomalies (SVM/Random Forest) | Binary Anomaly Detection (Thresholding) | **5 Discrete Hazard Classes (Quantized 1D-CNN)** |
| **Velocity & Incline Handling** | Uncompensated Speed | Fixed Test Speed (Uncompensated) | Wavelet Filtering (Signals Suppressed) | Low-Speed Filtering Gating | **Multimodal Feature Injection ($v_{\text{gps}}$ & Pitch $\theta$)** |
| **Spatial Deduplication & GIS** | None (Local SD Card Logging) | None (In-Vehicle Controller) | None (Laboratory Tracks) | Offline DBSCAN Spatial Clustering | **Cloud PostGIS DBSCAN + 2D Priority Web GIS** |

### Three Core Research Gaps Addressed:
1. **The Cost-Compute Divide in Embedded Vehicular Edge AI:** Bridging the gap between primitive scalar regression on microcontrollers and cost-prohibitive deep learning on industrial PCs by running an INT8 1D-CNN within a 30 KB SRAM Tensor Arena on a sub-$50 ESP32.
2. **Context-Aware Dynamic Speed and Road Incline Modeling:** Shifting from lossy signal suppression to multimodal feature injection by feeding normalized Doppler speed ($\hat{v}$) directly into the input tensor and decoupling pitch-derived road grade via a Complementary Filter.
3. **Closed-Loop Cyber-Physical Integration and Municipal Actionability:** Connecting edge detection to municipal public works triage via automated PostGIS DBSCAN deduplication, 2D priority risk scoring, and an open-source Web GIS interface.

---

# 4. Chapter 3: Methodology & System Engineering

## 3.1 System Model Overview & Architecture Pipeline
The system operates through five sequential phases forming a closed-loop cyber-physical pipeline:

```mermaid
flowchart LR
    S1["1. Data Acquisition\n& Processing"] --> S2["2. 1D-CNN Model\nTraining (Offline)"]
    S2 --> S3["3. INT8 Quantization\n& Edge Deployment"]
    S3 --> S4["4. Event-Driven Telemetry\n& PostGIS Storage"]
    S4 --> S5["5. Spatial DBSCAN\n& Web GIS Dashboard"]
```

## 3.2 Phase 1: Data Acquisition & Preprocessing Pipeline
* **Sensor Polling:** Dual ICM-20948 IMUs on front-left (`0x68`) and front-right (`0x69`) wheel hubs polled synchronously at $100\text{ Hz}$ ($\Delta t = 10\text{ ms}$) over Fast-Mode I²C ($400\text{ kHz}$).
* **GNSS Ingestion:** u-blox NEO-M8N parsed over UART ($38,400\text{ bps}$) at 5–10 Hz for latitude, longitude, and Doppler speed ($v_{\text{gps}}$).
* **Two-Person Survey Protocol:** Driver operates vehicle in traffic ($5\text{ to }40\text{ km/h}$); passenger logs ground-truth labels via mobile interface.
* **Standstill Gate:** Data recording paused when $v_{\text{gps}} < 3\text{ km/h}$ to suppress engine idle vibration.
* **Target Dataset Composition (>2,800 events / 5,800–7,400 windows):**
  - *Pothole:* 400–500 events (1,200–1,500 windows)
  - *Speed Bump:* 300–400 events (900–1,200 windows)
  - *Road Crack / Joint:* 300–400 events (800–1,000 windows)
  - *Uneven Pavement:* 300 segments (900–1,200 windows)
  - *Normal Road:* >1,500 segments (2,000–2,500 windows)
* **Label Precedence Rule:**
  $$\mathcal{H}_{\text{precedence}}: \quad \text{Pothole} \succ \text{Speed Bump} \succ \text{Road Crack} \succ \text{Uneven Road} \succ \text{Normal Road}$$
* **Digital Filtering (0.5–15.0 Hz Bandpass):**
  - *Discrete High-Pass Filter ($f_c = 0.5\text{ Hz}$):*
    $$y_{\text{HPF}}[k] = \alpha_{\text{HPF}} \cdot \left( y_{\text{HPF}}[k-1] + x_{\text{raw}}[k] - x_{\text{raw}}[k-1] \right), \quad \alpha_{\text{HPF}} = \frac{1}{1 + 2\pi f_c \Delta t} \approx 0.9695$$
  - *Discrete Low-Pass Filter ($f_c = 15.0\text{ Hz}$):*
    $$y_{\text{LPF}}[k] = \beta_{\text{LPF}} \cdot y_{\text{HPF}}[k] + (1 - \beta_{\text{LPF}}) \cdot y_{\text{LPF}}[k-1], \quad \beta_{\text{LPF}} = \frac{2\pi f_c \Delta t}{1 + 2\pi f_c \Delta t} \approx 0.4849$$
* **Multi-Rate Velocity Synchronization & Normalization:** Zero-Order Hold (ZOH) holds 5–10 Hz GPS speed across 10 ms IMU samples; normalized as $\hat{v} = v_{\text{gps}} / 40.0$.
* **Tensor Formulation:** Structured 2D tensor $\mathbf{X} \in \mathbb{R}^{64 \times 13}$ combining 6 left IMU channels, 6 right IMU channels, and 1 normalized velocity channel across $N = 64$ samples ($0.64\text{ s}$) with $50\%$ stride ($S = 32$ samples).

## 3.3 Phase 2: 1D-CNN Model Architecture & Offline Training
* **Workstation Training:** Python 3.10, TensorFlow 2.x / Keras on NVIDIA RTX 3050 Laptop GPU (4GB VRAM).
* **Layer Topology & Parameter Distribution (Total: 73,413 parameters):**

*Table 3.2: 1D-CNN Layer Topology and Parameter Distribution.*
| Layer Index | Layer Type | Specification | Output Shape | Activation | Trainable Parameters |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 0 | Input Layer | 12 IMU axes + 1 Speed channel | `(None, 64, 13)` | — | 0 |
| 1 | Conv1D | $k_w = 3$, 32 filters, stride 1, 'same' | `(None, 64, 32)` | ReLU | 1,280 |
| 2 | MaxPooling1D | Pool size = 2, stride 2 | `(None, 32, 32)` | — | 0 |
| 3 | Conv1D | $k_w = 3$, 64 filters, stride 1, 'same' | `(None, 32, 64)` | ReLU | 6,208 |
| 4 | MaxPooling1D | Pool size = 2, stride 2 | `(None, 16, 64)` | — | 0 |
| 5 | Dropout | Rate $p = 0.25$ | `(None, 16, 64)` | — | 0 |
| 6 | Flatten | Flatten feature map | `(None, 1024)` | — | 0 |
| 7 | Dense | 64 hidden units | `(None, 64)` | ReLU | 65,600 |
| 8 | Dropout | Rate $p = 0.25$ | `(None, 64)` | — | 0 |
| 9 | Dense (Output) | 5 output classes | `(None, 5)` | Softmax | 325 |
| **Total** | — | — | — | — | **73,413** |

* **Loss & Optimization:** Categorical cross-entropy minimized via Adam ($\alpha = 0.001, \beta_1 = 0.9, \beta_2 = 0.999, \epsilon = 10^{-7}$) over batch size $B = 32$ for up to 50 epochs.
* **Backpropagation & Parameter Updates:** Gradients of the loss with respect to all 73,413 parameters ($\nabla_{\mathbf{w}} \mathcal{L}_{\text{CCE}} = \frac{\partial \mathcal{L}_{\text{CCE}}}{\partial \mathbf{w}}$) are computed via the calculus chain rule, propagating errors backward from the 5-unit Softmax output layer to the Conv1D filters. Adam uses these gradients to compute first moment ($m_t$) and second moment ($v_t$) running averages to update weights: $\mathbf{w}_t = \mathbf{w}_{t-1} - \frac{\alpha}{\sqrt{\hat{v}_t} + \epsilon} \hat{m}_t$. Through backpropagation, the 1D-CNN kernels learn optimal temporal patterns discriminating sharp pothole spikes, symmetrical speed bumps, and high-frequency crack vibrations.
* **Class Imbalance & Augmentation:** Inverse class frequency weights $w_m = N_{\text{total}} / (M \cdot N_m)$ applied during backpropagation; $\pm 5\%$ sensor jitter augmentation.
* **Callbacks:** EarlyStopping (patience = 8 epochs); ReduceLROnPlateau (factor = 0.5, patience = 4 epochs, min lr = $10^{-5}$).
* **Offline Quality Gate:** 5-fold stratified cross-validation on 80% split; must achieve Macro $F_1 \ge 0.90$ with no individual class $F_1 < 0.80$ on the 20% holdout test set.

## 3.4 Phase 3: INT8 Model Quantization & FreeRTOS Dual-Core Deployment
* **Post-Training Quantization (PTQ):** TensorFlow Lite Converter converts float32 weights and activations to signed 8-bit integers using 200 representative calibration windows.
* **Memory Footprint:** Unquantized model ($293.7\text{ KB}$) compresses to **$73.4\text{ KB}$** ($75.0\%$ reduction).
* **Firmware Deployment:** Serialized as C byte array (`model_data.h`) stored in ESP32 NOR Flash memory.
* **Runtime Memory Management:** Pre-allocated static **30 KB Tensor Arena** in internal SRAM executing TFLite Micro; zero dynamic heap allocation.
* **FreeRTOS Task Allocation (ESP32 @ 240 MHz):**
  - **Core 0:** Background communications (in-cabin Wi-Fi telemetry, GNSS UART parsing, MQTT client).
  - **Core 1:** Real-time 100 Hz I²C polling, DSP filtering, Complementary Filter pitch calculation, tensor windowing, and TFLite Micro inference.
* **Edge Benchmarks:**
  - *Numerical Parity:* Macro $F_1$ drop $\le 1.5\%$ (Target Macro $F_1 \ge 0.885$).
  - *Inference Latency:* 12 to 15 ms per window (evaluated every 320 ms stride $\rightarrow$ consumes $<5\%$ of available window, providing $>95\%$ CPU safety margin).
  - *Memory Stability:* Zero heap fragmentation verified over continuous multi-hour runs.

## 3.5 Phase 4: Event-Driven Telemetry & Cloud PostGIS Archival
* **Edge Transmission Gate:** Discards 'Normal Road' locally. Telemetry sent only if:
  1. $P(\text{hazard}) \ge 0.75$
  2. $v_{\text{gps}} \ge 5.0\text{ km/h}$
* **Standardized JSON Payload (Listing 3.1):**
  Includes `device_id`, satellite-atomic `timestamp` ($T_1$), `latitude`, `longitude`, `speed_kmh`, `hazard_class`, `confidence`, `peak_acceleration_g` ($|a_z|$), `pitch_angle` ($\theta$), and `waveform_z` (64 samples of vertical acceleration over 0.64 s).
* **Wireless Uplink:** ESP32 connects to 4G LTE USB modem's 2.4 GHz Wi-Fi hotspot; publishes via MQTT (TLS v1.2, port 8883, QoS 1) to `road/anomalies`.
* **Database Archival:** Cloud subscriber stores records in Supabase PostgreSQL:
  - Coordinates stored in `GEOMETRY(Point, 4326)` with a spatial `GIST` index.
  - 64-sample vibration waveform stored in a `jsonb` column for fast modal retrieval.

## 3.6 Phase 5: Spatial DBSCAN Analytics & Web GIS Dashboard
* **PostGIS DBSCAN Deduplication:** Executed via `ST_ClusterDBSCAN(geom, eps := 10, minpoints := 3)`:
  - $\varepsilon = 10\text{ m}$ search radius accommodates vehicle lane widths and GNSS drift.
  - $\text{MinPts} = 3$ requires at least 3 independent vehicle passes to promote a defect, eliminating single-pass transient noise.
  - Centroid $(\bar{\lambda}, \bar{\varphi})$ computed via `ST_Centroid` aggregating detection count, mean severity, and latest timestamp.
* **2D Municipal Road Hazard Priority Matrix (Table 3.3):**
  - *Physical Vibration Severity (ASTM D6433 / ISO 2631-1):* Low ($0.5g \le |a_z| < 1.0g$), Medium ($1.0g \le |a_z| < 1.8g$), High ($|a_z| \ge 1.8g$).
  - *Road Grade (AASHTO):* $G = \tan\theta \times 100\%$. Threshold: $|G| \ge 4\%$.

*Table 3.3: 2D Municipal Road Hazard Priority Matrix.*
| Physical Severity | Flat Terrain ($|G| < 4\%$) | Uphill ($G \ge +4\%$) | Downhill ($G \le -4\%$) |
| :--- | :---: | :---: | :---: |
| **High** ($|a_z| \ge 1.8g$) | Priority 2 — Urgent Repair | Priority 2 — Urgent Repair | **Priority 1 — Critical Hazard** |
| **Medium** ($1.0g \le |a_z| < 1.8g$) | Priority 3 — Moderate Maintenance | Priority 3 — Moderate Maintenance | Priority 2 — Urgent Repair |
| **Low** ($0.5g \le |a_z| < 1.0g$) | Priority 4 — Routine Monitoring | Priority 4 — Routine Monitoring | Priority 3 — Moderate Maintenance |

* **Web GIS Architecture & Flowchart:**

```mermaid
flowchart TD
    subgraph CLOUD["Cloud Spatial Backend"]
        RAW["Raw Telemetry Records"]
        DBSCAN["Spatial Deduplication"]
        CENTROID["Centroid Consolidation"]
    end

    subgraph EVAL["Risk Evaluation"]
        PRIORITY["2D Priority Matrix"]
    end

    subgraph CLIENT["Web GIS Dashboard"]
        MAP["Interactive Basemap"]
        MARKERS["Hazard Marker Layer"]
        HEATMAP["Density Heatmap Layer"]
    end

    subgraph INSPECT["Diagnostic Inspection"]
        MODAL["Shockwave Verification Modal"]
    end

    RAW --> DBSCAN
    DBSCAN --> CENTROID
    CENTROID --> PRIORITY
    PRIORITY --> MAP
    MAP --> MARKERS
    MAP --> HEATMAP
    MARKERS --> MODAL
```

* **Interactive Frontend Features (React.js + Leaflet.js):**
  - *Basemap:* OpenStreetMap standard raster tiles ($0.00 license fee).
  - *Hazard Pins:* Color-coded SVG markers: Red (Priority 1), Orange (Priority 2), Yellow (Priority 3), Blue (Priority 4).
  - *Density Heatmap:* `Leaflet.heat` overlay revealing systemic pavement deterioration corridors across city zones [23].
  - *Defect Inspection Modal:* Triggered on pin click; displays coordinates, slope, detection count, and plots the **64-sample vertical shockwave curve ($a_z$ time-series over 0.64 s)** via Chart.js to verify kinetic impact before dispatching maintenance teams.
  - *Scope Enforcement:* Pure hazard mapping; strictly **zero work-order management** status tracking.

---

## 3.7 Bill of Materials & Zero-Cost Software Architecture

*Hardware Bill of Materials (BOM) Estimate:*
| Item | Component | Model / Description | Qty | Unit Cost (Est.) | Subtotal |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | Microcontroller | ESP32-WROOM-32 Development Board | 1 | $5.00 / ₱280 | $5.00 |
| 2 | Inertial Sensors | TDK InvenSense ICM-20948 6-DOF IMU Breakout | 2 | $8.50 / ₱475 | $17.00 |
| 3 | Satellite Receiver | u-blox NEO-M8N GNSS Module with Ceramic Antenna | 1 | $12.00 / ₱670 | $12.00 |
| 4 | Wireless Uplink | 4G LTE USB Wi-Fi Modem Stick (Unlocked) | 1 | $14.00 / ₱780 | $14.00 |
| 5 | Power Supply | 12V-to-Dual 5V 2.4A USB Automotive Buck Adapter | 1 | $3.50 / ₱195 | $3.50 |
| 6 | Enclosure & Wiring | 3D-Printed PETG Enclosures, Shielded Wiring, Mounts | 1 set | $5.00 / ₱280 | $5.00 |
| **Total** | **Hardware Sensing Node** | **Complete Mobile Vehicular Edge Node** | — | — | **~$56.50 / ₱3,150** |

*Zero-Cost Cloud & Software Architecture ($0.00 / ₱0.00):*
| Service / Technology | Free-Tier Quota & Operational Role | License / Cost |
| :--- | :--- | :---: |
| **Supabase PostGIS** | Cloud PostgreSQL with native PostGIS extensions (500 MB database, 50,000 monthly active users) | Free Tier ($0.00) |
| **HiveMQ Cloud MQTT** | Serverless MQTT broker with TLS encryption (up to 100 concurrent IoT connections, 10 GB/month) | Free Tier ($0.00) |
| **Vercel Hosting** | Cloud edge hosting for the React.js single-page application (100 GB bandwidth) | Free Tier ($0.00) |
| **OpenStreetMap & Leaflet.js** | Open-source mapping tiles via public CDN; zero proprietary API fees | ODbL / Open-Source ($0.00) |
| **Chart.js & Leaflet.heat** | Open-source client-side charting and heatmap visualization | MIT License ($0.00) |

---

## 3.8 Project Timeline, WBS & Gantt Schedule
* **Total Project Duration:** 27 Weeks (October 2026 – April 2027)
* **Milestone Structure:**
  - *Phase 1 (W1–W4, Oct):* Hardware Procurement, Circuit Prototyping, Polling Firmware, Benchtop Calibration.
  - *Phase 2 (W4–W12, Late Oct–Dec):* Route Reconnaissance, Road Surveys (30–50 km), Mobile Annotation (>2,800 events), Signal Filtering & $[64 \times 13]$ Tensor Formation.
  - *Phase 3 (W10–W16, Dec–Jan):* 1D-CNN GPU Training, 5-Fold Cross-Validation, INT8 PTQ Quantization, TFLite Micro Firmware Deployment.
  - *Phase 4 (W9–W16, Dec–Jan):* Cloud MQTT Setup, Supabase PostGIS Schema, DBSCAN Routines, 2D Priority Logic, React + Leaflet Web GIS.
  - *Phase 5 (W15–W17, Jan–Early Feb):* End-to-End Wi-Fi Telemetry Integration, FreeRTOS Debugging, Telemetry Loss Stress Testing.
  - *Phase 6 (W18–W22, Feb–Early Mar):* Pre-Mapped Loop Survey (Answer Key), Controlled Multi-Speed Trials (20 runs), Benchmark Evaluation (Table 3.6), Broad Municipal Surveys.
  - *Phase 7 (W22–W27, Mar–Apr):* Results Synthesis & Chapter 4 Drafting, Chapter 5 Drafting, Thesis Compilation, Pre-Defense Review (End of March), **Oral Thesis Defense (Mid-April 2027)**.

---

## 3.9 Testing, Calibration & Performance Validation Framework

### 3.9.1 Benchtop Sensor Calibration & Zero-Reference Setup
1. **Accelerometer Leveling:** ICM-20948 mounted on a spirit-leveled granite plate ($0.02^\circ$ resolution). Requires X and Y axes reading $0.00g \pm 0.02g$ and Z axis reading $1.00g$ ($9.81\text{ m/s}^2$). Corrects physical bracket tilt before field deployment.
2. **Gyroscope Bias Nulling:** 1,000 samples collected at 100 Hz over 10 seconds while stationary. Mean offsets ($\bar{\omega}_x, \bar{\omega}_y, \bar{\omega}_z$) computed and stored in ESP32 non-volatile Flash (Preferences library). Stored bias subtracted from raw readings to prevent rotational drift from corrupting pitch calculations.
3. **GNSS Lock & Speed Baseline:** Cold-start test under open sky. Requires TTFF $\le 35\text{ s}$, satellite lock $N_{\text{sat}} \ge 6$ across GPS and GLONASS, valid `$GPRMC` and `$GPGGA` sentences, and stationary Doppler speed reading $0.00\text{ m/s}$.

### 3.9.2 Ground-Truth Field Testing on Pre-Mapped Test Routes
* **2–3 km Urban Route Loop:** Pre-surveyed on foot with a handheld GNSS receiver to catalogue a fixed reference answer key:
  - 5 Potholes ($3\text{--}10\text{ cm}$ depth)
  - 3 Speed Bumps ($5\text{--}12\text{ cm}$ height)
  - 2 Transverse Cracks / Joints ($>1\text{ cm}$ width)
  - 1 Uneven Road Segment ($>50\text{ m}$ corrugation)
  - 1 Smooth Control Segment ($>200\text{ m}$ new asphalt)
* **Controlled Multi-Speed Protocol:**
  - 4 Speed Bands: **5–10 km/h**, **10–20 km/h**, **20–30 km/h**, and **30–40 km/h**.
  - 5 repeated passes per speed band = **20 total validation passes**, conducted within the same half-day window.
* **True Positive Matching Criteria:**
  - Predicted label matches catalogued defect type.
  - PostGIS DBSCAN cluster centroid falls within a **10-meter geodesic radius** of the ground-truth coordinate.
  - Omissions across 5 passes recorded as False Negatives; alerts on the smooth control segment recorded as False Positives.

### 3.9.3 Quantitative Performance Metrics and Acceptance Criteria

* **Classification Quality (Macro $F_1$-Score):**
  $$\text{Precision}_m = \frac{\text{TP}_m}{\text{TP}_m + \text{FP}_m}, \quad \text{Recall}_m = \frac{\text{TP}_m}{\text{TP}_m + \text{FN}_m}$$
  $$\text{Macro } F_1 = \frac{1}{M} \sum_{m=1}^{M} 2 \cdot \frac{\text{Precision}_m \cdot \text{Recall}_m}{\text{Precision}_m + \text{Recall}_m} \ge 0.88$$
* **Speed-Band Invariance:** Variance of Macro $F_1$-scores across the 4 speed bands must be $\le 3.0\%$, verifying that normalized speed injection maintains consistent detection across driving speeds.
* **Spatial Localization Error ($d_{\text{error}}$):** Haversine geodesic distance between DBSCAN cluster centroid $(\bar{\lambda}, \bar{\varphi})$ and ground-truth reference $(\lambda_{\text{ref}}, \varphi_{\text{ref}})$ [45]:
  $$d_{\text{error}} = 2R \arcsin\left(\sqrt{\sin^2\!\left(\frac{\Delta\varphi}{2}\right) + \cos(\varphi_{\text{ref}})\cos(\bar{\varphi})\sin^2\!\left(\frac{\Delta\lambda}{2}\right)}\right) \le 3.0\text{ m}$$
  where $R = 6{,}371\text{ km}$ (Earth radius).
* **On-Device Inference Latency:** Microsecond timer (`esp_timer_get_time()`) on Core 1 from TFLite invocation to softmax output: $\le 15.0\text{ ms}$.
* **Edge-to-Cloud Latency:** $\Delta t = T_2 - T_1 \le 3.0\text{ s}$, where $T_1$ is satellite atomic time in the payload and $T_2$ is Supabase `received_at` timestamp.

*Table 3.6: System Evaluation Criteria and Target Performance Benchmarks.*
| Evaluation Dimension | Performance Metric | Testing Method | Target Benchmark | Literature Reference |
| :--- | :--- | :--- | :---: | :--- |
| **Classification Accuracy** | Macro $F_1$-Score | 20-run field dataset across 4 speed bands | $\ge 0.88$ | [14] |
| **Speed-Band Invariance** | $F_1$ Variance Across Speed Bands | Comparison across 5–10, 10–20, 20–30, 30–40 km/h | $\le 3.0\%$ | [7] |
| **Spatial Localization** | Mean Haversine Error ($d_{\text{error}}$) | DBSCAN centroid vs. ground-truth GNSS reference | $\le 3.0\text{ m}$ | [22] |
| **Edge Compute Latency** | On-Device Inference Time | Hardware timer on ESP32 Core 1 (`esp_timer_get_time`) | $\le 15.0\text{ ms}$ | [17], [29] |
| **Edge-to-Cloud Latency** | Transmission Latency ($\Delta t = T_2 - T_1$) | GNSS atomic `timestamp` vs. Supabase `received_at` | $\le 3.0\text{ s}$ | [14] |

---

# 5. Canonical Master Bibliography (IEEE Format)

[1] Department of Public Works and Highways (DPWH), *Road Condition and Inventory Survey Manual (ROCOND)*, vol. 9, Bureau of Maintenance, Manila, Philippines, 2009.

[2] World Health Organization, *Global Status Report on Road Safety 2023*, Geneva, Switzerland: World Health Organization, Dec. 2023. [Online]. Available: https://www.who.int/publications/i/item/9789240086517

[3] D. Arya, H. Maeda, S. K. Ghosh, D. Toshniwal, A. Mraz, T. Kashiyama, and Y. Sekimoto, "Deep learning-based road damage detection and classification for multiple countries," *Automation in Construction*, vol. 132, Art. no. 103935, Dec. 2021. doi: 10.1016/j.autcon.2021.103935.

[4] G. Loprencipe and P. Zoccali, "Use of accelerometers in mobile devices to evaluate traffic-induced vibrations on road pavements," *Applied Sciences*, vol. 7, no. 6, Art. no. 629, Jun. 2017. doi: 10.3390/app7060629.

[5] United Nations, "Goal 9: Build resilient infrastructure, promote inclusive and sustainable industrialization and foster innovation," Sustainable Development Goals Knowledge Platform, 2015. [Online]. Available: https://sdgs.un.org/goals/goal9

[6] United Nations, "Goal 11: Make cities and human settlements inclusive, safe, resilient and sustainable," Sustainable Development Goals Knowledge Platform, 2015. [Online]. Available: https://sdgs.un.org/goals/goal11

[7] *Standard Practice for Roads and Parking Lots Pavement Condition Index Surveys*, ASTM Standard D6433-20, ASTM International, West Conshohocken, PA, USA, 2020. doi: 10.1520/D6433-20.

[8] T. D. Gillespie, *Fundamentals of Vehicle Dynamics*, 1st ed. Warrendale, PA, USA: Society of Automotive Engineers (SAE), 1992.

[9] Z. Li, W. Yu, and X. Cui, "Online classification of road roughness conditions with vehicle unsprung mass acceleration by sliding time window," *Shock and Vibration*, vol. 2018, Art. no. 5131434, 2018. doi: 10.1155/2018/5131434.

[10] *Vehicle Dynamics Terminology*, SAE Standard J670_202206, SAE International, Warrendale, PA, USA, Reaffirmed Jun. 2022. doi: 10.4271/J670_202206.

[11] R. Mahony, T. Hamel, and J.-M. Pflimlin, "Nonlinear complementary filters on the special orthogonal group," *IEEE Transactions on Automatic Control*, vol. 53, no. 5, pp. 1203–1218, Jun. 2008. doi: 10.1109/TAC.2008.923738.

[12] American Association of State Highway and Transportation Officials (AASHTO), *A Policy on Geometric Design of Highways and Streets*, 7th ed. Washington, DC, USA: AASHTO, 2018.

[13] P. M. Harikrishnan and V. P. Gopi, "Vehicle vibration signal processing for road surface monitoring," *IEEE Sensors Journal*, vol. 17, no. 16, pp. 5192–5197, Aug. 2017. doi: 10.1109/JSEN.2017.2719865.

[14] J. M. Celaya-Padilla et al., "Deep learning on inertial sequences for automated pavement distress classification," *IEEE Transactions on Intelligent Transportation Systems*, vol. 24, no. 8, pp. 8912–8924, Aug. 2023. doi: 10.1109/TITS.2023.3265412.

[15] B. Hofmann-Wellenhof, H. Lichtenegger, and J. Collins, *Global Positioning System: Theory and Practice*, 5th ed. Vienna, Austria: Springer-Verlag, 2001.

[16] M. R. Carlos, M. E. Aragón, L. C. González, H. J. Escalante, and F. Martínez, "Evaluation of detection approaches for road anomalies based on accelerometer readings—Addressing who's who," *IEEE Transactions on Intelligent Transportation Systems*, vol. 19, no. 10, pp. 3334–3343, Oct. 2018. doi: 10.1109/TITS.2017.2773084.

[17] S. Kiranyaz, O. Avci, O. Abdeljaber, T. Ince, M. Gabbouj, and D. J. Inman, "1D convolutional neural networks and applications: A survey," *Mechanical Systems and Signal Processing*, vol. 151, Art. no. 107398, Apr. 2021. doi: 10.1016/j.ymssp.2020.107398.

[18] B. Jacob et al., "Quantization and training of neural networks for efficient integer-arithmetic-only inference," in *Proc. IEEE/CVF Conf. Computer Vision and Pattern Recognition (CVPR)*, Salt Lake City, UT, USA, 2018, pp. 2704–2713. doi: 10.1109/CVPR.2018.00286.

[19] S. A. R. Zaidi, A. M. Hayajneh, M. Hafeez, and Q. Z. Ahmed, "Unlocking edge intelligence through tiny Machine Learning (TinyML)," *IEEE Access*, vol. 10, pp. 100867–100877, 2022. doi: 10.1109/ACCESS.2022.3207200.

[20] P. Warden and D. Situnayake, *TinyML: Machine Learning with TensorFlow Lite on Arduino and Ultra-Low-Power Microcontrollers*, 1st ed. Sebastopol, CA, USA: O'Reilly Media, 2019.

[21] M. Ester, H.-P. Kriegel, J. Sander, and X. Xu, "A density-based algorithm for discovering clusters in large spatial databases with noise," in *Proc. 2nd Int. Conf. Knowledge Discovery and Data Mining (KDD '96)*, Portland, OR, USA, 1996, pp. 226–231.

[22] M. Al-Sabbagh et al., "Spatial clustering and verification of crowdsensed road anomalies using machine learning," *IEEE Access*, vol. 11, pp. 45120–45133, 2023. doi: 10.1109/ACCESS.2023.3273180.

[23] S. Sattar et al., "Integration of vehicular vibration sensors with municipal GIS platforms for automated road roughness heatmapping," *Journal of Modern Transportation & Infrastructure*, vol. 32, no. 2, pp. 145–160, 2024. doi: 10.1007/s42421-024-0012-8.

[24] TDK InvenSense, "ICM-20948 Automotive/Industrial 9-Axis MotionTracking Device Product Specification," Document DS-000189, Rev. 1.3, San Jose, CA, USA, 2017.

[25] u-blox AG, "NEO-M8: u-blox M8 Concurrent GNSS Modules Data Sheet," Document UBX-15031086, Rev. R05, Thalwil, Switzerland, 2016.

[26] Espressif Systems, "ESP32-WROOM-32 Datasheet," Document Version 3.9, Shanghai, China, 2023.

[27] National Marine Electronics Association (NMEA), *Standard for Interfacing Marine Electronic Devices*, NMEA 0183 Version 4.11, Severna Park, MD, USA, 2018.

[28] A. Daud, M. Amo-Boateng, N. J. Owor, A. Aboah, and Y. Adu-Gyamfi, "Edge computing-enabled road condition monitoring: System development and evaluation," arXiv:2310.05321, 2023.

[29] L. A. Arce-Saenz, L. A. Salazar-Calderón, R. Galluzzi, J. Izquierdo-Reyes, and R. Bustamante-Bello, "Real-time edge computing for road surface classification using multi-IMU data and a hybrid CNN-LSTM classification model," *Sensors*, vol. 26, no. 13, Art. no. 4078, 2026. doi: 10.3390/s26134078.

[30] J. Eriksson, L. Girod, B. Hull, R. Newton, S. Madden, and H. Balakrishnan, "The Pothole Patrol: Using a mobile sensor network for road anomaly detection," in *Proc. 6th Int. Conf. Mobile Systems, Applications, and Services (MobiSys '08)*, Breckenridge, CO, USA, 2008, pp. 29–39. doi: 10.1145/1378600.1378605.

[31] P. Mohan, V. N. Padmanabhan, and R. Ramjee, "Nericell: Rich monitoring of road and traffic conditions using mobile smartphones," in *Proc. 6th ACM Conf. Embedded Networked Sensor Systems (SenSys '08)*, Raleigh, NC, USA, 2008, pp. 323–336. doi: 10.1145/1460412.1460444.

[32] R. Bhoraskar, N. Vankadhara, B. Raman, and P. Kulkarni, "Wolverine: Traffic and road condition estimation using smartphone sensors," in *Proc. 4th Int. Conf. Communication Systems and Networks (COMSNETS)*, Bangalore, India, 2012, pp. 1–6. doi: 10.1109/COMSNETS.2012.6151382.

[33] G. Baldini, R. Giuliani, and F. Geib, "On the application of time frequency convolutional neural networks to road anomalies' identification with accelerometers and gyroscopes," *Sensors*, vol. 20, no. 22, Art. no. 6425, 2020. doi: 10.3390/s20226425.

[34] C. Wu et al., "An automated machine-learning approach for road pothole detection using smartphone sensor data," *Sensors*, vol. 20, no. 19, Art. no. 5564, 2020. doi: 10.3390/s20195564.

[35] V. Surblys, E. Kozłowski, J. Matijošius, P. Gołda, A. Laskowska, and A. Kilikevičius, "Accelerometer-based pavement classification for vehicle dynamics analysis using neural networks," *Applied Sciences*, vol. 14, no. 21, Art. no. 10027, 2024. doi: 10.3390/app142110027.

[36] L. A. Arce-Saenz, J. Izquierdo-Reyes, and R. Bustamante-Bello, "Exploring single-head and multi-head CNN and LSTM-based models for road surface classification using on-board vehicle multi-IMU data," *Scientific Reports*, vol. 15, no. 1, Art. no. 24595, 2025. doi: 10.1038/s41598-025-10573-2.

[37] A. Mednis, G. Strazdins, R. Zviedris, G. Kanonirs, and L. Selavo, "Real time pothole detection using Android smartphones with accelerometers," in *Proc. 2011 Int. Conf. Distributed Computing in Sensor Systems and Workshops (DCOSS)*, Barcelona, Spain, 2011, pp. 1–6. doi: 10.1109/DCOSS.2011.5982206.

[38] A. Aguilar-González and A. Medina Santiago, "CNN-based road event detection using multiaxial vibration and acceleration signals," *Applied Sciences*, vol. 15, no. 18, Art. no. 10203, 2025. doi: 10.3390/app151810203.

[39] D. P. Kingma and J. Ba, "Adam: A method for stochastic optimization," in *Proc. 3rd Int. Conf. Learning Representations (ICLR)*, San Diego, CA, USA, 2015.

[40] G. King and L. Zeng, "Logistic regression in rare events data," *Political Analysis*, vol. 9, no. 2, pp. 137–163, 2001. doi: 10.1093/oxfordjournals.pan.a004868.

[41] R. Kohavi, "A study of cross-validation and bootstrap for accuracy estimation and model selection," in *Proc. 14th Int. Joint Conf. Artificial Intelligence (IJCAI)*, Montreal, QC, Canada, 1995, vol. 2, pp. 1137–1143.

[42] M. Sokolova and G. Lapalme, "A systematic analysis of performance measures for classification tasks," *Information Processing & Management*, vol. 45, no. 4, pp. 427–437, Jul. 2009. doi: 10.1016/j.ipm.2009.03.002.

[43] *Information Technology — Message Queuing Telemetry Transport (MQTT) v3.1.1*, ISO/IEC Standard 20922:2016, International Organization for Standardization, Geneva, Switzerland, 2016.

[44] *Mechanical Vibration and Shock — Evaluation of Human Exposure to Whole-Body Vibration — Part 1: General Requirements*, ISO Standard 2631-1:1997, International Organization for Standardization, Geneva, Switzerland, 1997.

[45] R. W. Sinnott, "Virtues of the Haversine," *Sky and Telescope*, vol. 68, no. 2, p. 159, 1984.
