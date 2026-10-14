---
title: TrackSense Chapters 1 to 3 Revision Implementation Plan
type: plan
project: TrackSense
institution: Ateneo de Naga University
degree: BS Computer Engineering
date: 2026-10-14
authors:
  - John Ezekiel L. Gonzales
  - Matt Rayner P. Santiago
  - Manuel Gian A. Tipay
tags:
  - thesis/plan
  - revisions
  - chapters-1-to-3
  - errata-fixes
---

# TrackSense: Chapters 1 to 3 Manuscript Revision & Engineering Implementation Plan

> **Project Name:** TrackSense: An ESP32-S3-Based Road Hazard Detection and Mapping System Using Inertial Sensors and Convolutional Neural Networks  
> **Authors:** John Ezekiel L. Gonzales, Matt Rayner P. Santiago, Manuel Gian A. Tipay  
> **Affiliation:** Department of Computer Engineering, Ateneo de Naga University  
> **Target Geographic Setting:** Naga City and Camarines Sur, Philippines  
> **Scope:** Manuscript Chapters 1 (Introduction), 2 (Theoretical Background & Literature Review), and 3 (Methodology)

---

## 1. Executive Summary & Synthesis of Revisions

Following internal reviews, adviser feedback, and deep manuscript analysis across Chapters 1 to 3, this implementation plan establishes the architectural corrections, theoretical expansions, and draft inconsistency resolutions required before finalizing the manuscript.

### Three Foundational Decisions (Locked):
1. **Consolidated 4-Class Taxonomy (Safety Net):**
   - *Previous (5 Classes):* Pothole, Speed Bump, Road Crack/Joint, Uneven Pavement, Normal Road.
   - *Revised (4 Classes):* **Normal Road**, **Pothole**, **Speed Bump**, and **Bad Road Surface / Uneven Surface** (merging cracks, joints, corrugations, and rutting).
   - *Academic Safety Net:* Grouping cracks and surface degradation into a unified "Bad Road Surface / Uneven Surface" prevents edge classifier failure while retaining high diagnostic value. In the evaluation, a secondary binary metric (**Normal vs. Anomaly**) will be reported as an ultimate safety net.
2. **Harmonized Speed Envelope ($5\text{ to }30\text{ km/h}$, evaluated to $40\text{ km/h}$):**
   - Resolves internal draft contradictions across Scope, Methodology, and Field Testing.
   - Grounded in Philippine National Law (**Republic Act No. 4136**, Section 35), DOTr-DPWH-DILG **JAO 2018-001**, and **Naga City Ordinance No. 2019-099** (default $30\text{ km/h}$ speed limit on city streets).
3. **Hardware Platform: ESP32-S3:**
   - Dual-core Xtensa 32-bit LX7 CPU up to $240\text{ MHz}$ with dedicated **AI SIMD Vector Instructions** accelerated via Espressif's `esp-nn` library.
   - Enables scaling 1D-CNN architectures up to 128 filters while maintaining sub-$12\text{ ms}$ on-device inference latency.

---

## 2. Manuscript Errata & Inconsistency Resolutions

The following contradictions and technical inaccuracies identified in the current draft must be resolved:

| Item # | Identified Draft Inconsistency | Location in Draft | Corrected Standard | Rationale / Fix |
| :---: | :--- | :--- | :--- | :--- |
| **E1** | **Speed Range Contradiction** | Scope 1.5.D says $5\text{--}30\text{ km/h}$; 3.1.1.B says $5\text{--}40\text{ km/h}$; Eq. 3.5 uses $v_{max} = 40$; Table 3.8 has a $30\text{--}40$ band. | Unified: $5\text{--}30\text{ km/h}$ nominal operating range; $5\text{--}40\text{ km/h}$ full evaluation envelope. | Standardize narrative: statutory urban limit in Naga City is $\le 30\text{ km/h}$ (RA 4136 / Ord. 2019-099), while field evaluation extends up to $40\text{ km/h}$ for high-speed stress-testing. Update Eq. 3.5 to $v_{max} = 40\text{ km/h}$. |
| **E2** | **Standstill Threshold Conflict** | Section 3.1.1.B states $< 3\text{ km/h}$; Section 3.1.4.A header labels $v > 3\text{ km/h}$ but body states "at least 5 km/h". | Harmonize to: $v < 3\text{ km/h}$ pauses logging; $v \ge 5\text{ km/h}$ triggers telemetry. | Clarify distinct operational roles: $3\text{ km/h}$ is the raw data logging standstill gate (filtering idle vibration); $5\text{ km/h}$ is the minimum speed threshold for event-driven hazard transmission. |
| **E3** | **Flatten Layer & Table 3.2 Error** | Section 3.1.2.B states $1,024$; figure description says $1,280$. Table 3.2 row 3 incorrectly lists "32 filters" instead of 64. | Correct to $16 \times 64 = 1,024$ (for 64-filter model) or $8 \times 128 = 1,024$ (for 128-filter model). Fix Table 3.2. | Mathematical parity: with input 64 and two MaxPool(2) downsamplings, temporal length is 16. With 64 filters, $16 \times 64 = 1,024$. Fix row 3 label to "64 filters". |
| **E4** | **Haversine Earth Radius Typo** | Page 69, Eq. 3.13 uses $R = 6731\text{ km}$. | Correct to $R = 6371\text{ km}$. | Earth's volumetric mean radius is mathematically $6,371\text{ km}$ ($6,371,000\text{ m}$). $6731$ is a severe typographical error. |
| **E5** | **Sensor Location Description Conflict** | Section 2.1.5 (Page 17) states "acquired from in-cabin motion sensors". | Correct to "acquired from unsprung wheel-assembly motion sensors". | Section 2.1.5 contradicts Section 2.1.2, 1.5, and 3.2. Correct all text to unsprung mass mounting. |
| **E6** | **I²C Bus Long Cable Vulnerability** | Section 3.2.1 routes 400 kHz Fast-Mode I²C over long chassis wiring from wheels to cabin. | Add I²C active bus buffer (e.g. PCA9615 / LTC4311 differential I²C) or shielded wiring. | Standard single-ended I²C cannot reliably exceed 400 pF bus capacitance. Document active differential bus buffering or shielded twisted-pair cabling for wheel-to-cabin runs. |
| **E7** | **In-Cabin Data Logger Omission in Setup** | Section 3.5.2 mentions passenger mobile logging software and dashcam, but Section 3.2 omits it. | Include mobile logging phone and dashcam in Section 3.2 physical setup diagram. | Harmonizes testing methodology with hardware architecture. |
| **E8** | **BOM Spare Units Unexplained** | Table 3.4 lists 4 IMUs and 3 ESP32s for 2 mobile nodes. | Add explanatory note in BOM text. | Explicitly state: 2 IMUs per vehicle $\times$ 1 active vehicle = 2 in-service IMUs + 2 benchtop/calibration spares; 1 active ESP32-S3 + 1 laboratory development unit + 1 offline training unit. |
| **E9** | **Uncited References in Current Bibliography** | References [30]–[38] (Pothole Patrol, Nericell, Wolverine, Baldini, Wu, Surblys, Arce-Saenz 2025, Mednis, Aguilar-González) are listed in Chapter 5 but not cited in Chapter 2 text. | Integrate and cite all [30]–[38] directly into Section 2.3 narrative and Table 2.2 matrix. | Eliminates orphaned citations and strengthens literature review. |
| **E10** | **Unused UN SDG References** | References [5] and [6] (UN SDGs 9 and 11) are not cited in Chapter 1 text. | Add direct citations in Section 1.1 or remove from references. | Link directly to sustainable infrastructure and road safety targets in Section 1.1. |
| **E11** | **Reference Verification & DOI Integrity** | References [14], [22], [23], and [4] need verification. | Audit all references for authentic metadata, correct DOIs, and accurate citation contexts. | Ensure Loprencipe [4] is cited for vibration analysis, not cellular streaming. Verify Celaya-Padilla [14] and Al-Sabbagh [22]. |

---

## 3. Detailed Work Packages (WPs)

```mermaid
graph TD
    WP1[WP1: Chapter 1 Alignment & Scope Refinement] --> WP3[WP3: 1D-CNN Architecture & Synthetic Data]
    WP2[WP2: Chapter 2 Literature Review Expansion] --> WP3
    WP3 --> WP4[WP4: ESP32-S3 Hardware & Power Computation]
    WP4 --> WP5[WP5: Web App Hazard Navigation & Alert System]
    WP5 --> WP6[WP6: Chapter 3 Methodology Revisions]
    WP6 --> WP7[WP7: Verification, Synthesis Matrix & Bibliography]
```

### Work Package 1: Chapter 1 Streamlining & 3 Core Objectives
* **Task 1.1: Consolidate Objectives into 3 Core Objectives (Section 1.4):**
  - *General Objective:* Design, develop, and evaluate TrackSense, an IoT-based road hazard detection and mapping system that utilizes vehicle-mounted inertial sensors, GPS localization, edge signal processing, and a 1D Convolutional Neural Network (1D-CNN) deployed on an ESP32-S3 via TinyML to collect vehicular vibration signatures, classify common road surface anomalies, and provide spatial mapping and real-time driver hazard notifications through a web application.
  - *Specific Objectives (Streamlined from 5 to 3):*
    1. **Objective 1 (Embedded Sensing & Telemetry):** Design and construct a vehicle-mounted embedded sensing unit utilizing an ESP32-S3 microcontroller, dual unsprung 6-DOF IMUs, and GNSS to synchronously acquire vehicular road vibration data and transmit event-driven hazard records.
    2. **Objective 2 (Model Training & Edge TinyML):** Collect, augment, and annotate a vehicular vibration dataset to train, quantize (INT8), and deploy a 1D-CNN classifier on the ESP32-S3 for on-device road surface condition classification across operational speed ranges.
    3. **Objective 3 (Web Application & Proximity Navigation):** Develop an accessible Web Application that aggregates deduplicated hazard data on an interactive map and provides real-time driver proximity alerts (including steep slope warnings) as vehicles approach road hazards.
  - *Safety Net Clause:* Add an explicit binary classification metric (**Normal Road vs. Anomaly**) in the evaluation criteria to guarantee academic deliverables even if fine-grained multi-class discrimination faces edge challenges.
* **Task 1.2: Statement of the Problem & Research Questions (Section 1.2):**
  - Realign the 5 Specific Questions to match the streamlined objectives and 4-class taxonomy.
* **Task 1.3: Scope and Delimitation (Section 1.5):**
  - **4 Classes:** Normal Road, Pothole, Speed Bump, Bad Road Surface / Uneven Surface.
  - **Sensor Placement:** Rigidly mounted on front-left and front-right steering knuckles / lower control arms on the unsprung mass (citing Gillespie [8] and Li et al. [9]).
  - **Rain & Waterproofing Removal:** Delete Scope H completely. Remove all mentions of rain, wet, or flooded conditions. Describe enclosure as dust/debris/impact protection without waterproofing claims.
  - **Speed Envelope:** $5\text{ to }30\text{ km/h}$ statutory urban operating range, tested up to $40\text{ km/h}$.

---

### Work Package 2: Literature Review Expansion & Theoretical Grounding
* **Task 2.1: Statutory Speed Limits in the Philippines & Naga City (Section 2.1.6):**
  - Cite **Republic Act No. 4136** (Land Transportation and Traffic Code, 1964), Section 35:
    - $40\text{ km/h}$ for passenger cars on designated through streets and boulevards.
    - $30\text{ km/h}$ on city and municipal streets with light traffic.
    - $20\text{ km/h}$ on crowded streets, blind corners, and school zones.
  - Cite DOTr-DPWH-DILG **Joint Memorandum Circular (JMC) No. 2018-001** authorizing LGUs to set local speed limits.
  - Cite **Naga City Ordinance No. 2019-099** (Naga City Speed Limit Ordinance, enacted Dec 5, 2019, amending Ordinance 93-049), setting a default $30\text{ km/h}$ speed limit on city streets and $20\text{ km/h}$ on crowded/school streets.
  - Justify why TrackSense's nominal $5\text{--}30\text{ km/h}$ operating range reflects authentic driving realities in Naga City.
* **Task 2.2: Speed-Banding Dynamics in Vehicular Vibration Sensing (Section 2.1.6):**
  - Review speed dependence from Carlos et al. (2018) [16], Eriksson et al. (2008) [30], and Harikrishnan & Gopi (2017) [13].
  - Explain the physical rationale for speed banding:
    - At low speeds ($5\text{--}10\text{ km/h}$), tire transit duration across cavities is relatively long, and the wheel rolls in and out quasi-statically without exciting the unsprung mass into bounce/hop resonance ($\approx 10\text{--}15\text{ Hz}$). Thus, vertical acceleration variance within the $5\text{--}10\text{ km/h}$ band is negligible.
    - As speed exceeds $15\text{ km/h}$, kinetic shock energy scales sharply, compressing impact durations into high-amplitude transient spikes.
    - Validates evaluating performance across discrete speed bands ($5\text{--}15$, $15\text{--}30$, $30\text{--}40\text{ km/h}$).
* **Task 2.3: In-Depth 1D-CNN Mathematical Formulation & Structural Theory (Section 2.1.8):**
  - Provide full mathematical equations for 1D temporal convolution:
    $$y_k(t) = \sigma \left( \sum_{c=1}^{C_{in}} \sum_{m=-K/2}^{K/2} x_c(t - m) \cdot w_{k,c}(m) + b_k \right)$$
  - Cover receptive field expansion, temporal feature extraction across $13$ kinematic channels, pooling downsampling, Global Average Pooling (GAP) vs. Flatten, and parameter efficiency compared to recurrent networks (LSTMs).
  - Add schematic diagram showing kernel sliding over a $[64 \times 13]$ tensor.
  - Anchor in Kiranyaz et al. [17], Arce-Saenz et al. [36], and Aguilar-González & Medina Santiago [38].
* **Task 2.4: Synthetic Data Generation & Time-Series Augmentation Literature (Section 2.1.11 [NEW]):**
  - Review methods to counter severe class imbalance in vibration datasets:
    - Jittering (Gaussian noise injection).
    - Scaling (amplitude scaling for suspension stiffness variations).
    - Dynamic Time Warping (DTW) and time-warping.
    - Generative models (TimeGAN, VAE, SMOTE for time-series).
  - Define strict boundary: synthetic data is used solely to supplement underrepresented minority classes (potholes, speed bumps) during training; **test and holdout sets must strictly contain 100% real empirical field data to prevent data leakage**.
* **Task 2.5: Reorganize Road Surface Anomalies into 4 Consolidated Classes (Section 2.1.1):**
  - Restructure Section 2.1.1 and Table 2.1 into 4 classes per ASTM D6433.

---

### Work Package 3: Hardware Architecture Transition & Electrical Power Budget
* **Task 3.1: ESP32-S3 Microcontroller Unit Specifications (Section 2.2.1 & 3.1.3):**
  - Detail ESP32-S3 architecture: dual Xtensa LX7 cores @ $240\text{ MHz}$, $512\text{ KB}$ SRAM, native USB OTG, vector SIMD instructions (`esp-nn` acceleration for INT8 MAC).
  - Re-verify GPIO assignments: Dual I²C buses (or shared bus with different addresses), UART for NEO-M8N GNSS.
* **Task 3.2: I²C Bus Reliability & Long-Cable Mitigation (Section 3.2.1):**
  - Address the vulnerability of routing 400 kHz I²C over long vehicle chassis wires: specify shielded twisted-pair cabling or an active differential I²C bus buffer (PCA9615 / LTC4311) to eliminate capacitive signal degradation and EMI from the engine bay.
* **Task 3.3: Comprehensive Electrical Power Budget & Computation (Section 2.2.5 & 3.2.3):**
  - Add itemized power calculation table:
    | Component | Operating Voltage ($V$) | Typical Current ($I_{typ}$) | Peak Current ($I_{peak}$) | Max Power ($P_{max}$) |
    | :--- | :---: | :---: | :---: | :---: |
    | **ESP32-S3 MCU** | $3.3\text{ V}$ (via LDO from 5V) | $95\text{ mA}$ | $310\text{ mA}$ (Wi-Fi TX burst) | $1.02\text{ W}$ |
    | **Dual ICM-20649 IMUs** | $3.3\text{ V}$ | $7.0\text{ mA}$ (dual) | $10.0\text{ mA}$ | $0.033\text{ W}$ |
    | **u-blox NEO-M8N GNSS** | $3.3\text{ V} / 5.0\text{ V}$ | $35\text{ mA}$ | $45\text{ mA}$ (tracking/acquisition) | $0.225\text{ W}$ |
    | **4G LTE USB Wi-Fi Modem** | $5.0\text{ V}$ | $220\text{ mA}$ | $850\text{ mA}$ (cellular TX burst) | $4.25\text{ W}$ |
    | **Total Regulated 5V Bus** | **$5.0\text{ V}$** | **$450\text{ mA}$** | **$1,350\text{ mA}$** | **$5.53\text{ W}$** |
    | **Total Draw from 12V Socket**| **$12.0\text{ V}$** | **$\approx 213\text{ mA}$** | **$\approx 524\text{ mA}$** | **$\approx 6.28\text{ W}$** |
  - Buck regulator efficiency: $\eta = 88\%$. Safety margin: $40\%$.
  - Confirm that total peak draw ($\approx 6.3\text{ W}$) is well below the vehicle's $120\text{ W}$ accessory socket limit and alternator capacity.
  - Plan for measured-vs-calculated verification using an in-line USB power meter.
* **Task 3.4: Enclosure Redesign Description (Section 2.2.6 & 3.2.2):**
  - Remove all waterproofing claims. Describe 3D-printed enclosure (PETG/ABS) as rigid mechanical mounting fixtures for unsprung mass attachment, cable strain relief, and dust/grit deflection.

---

### Work Package 4: 1D-CNN Architecture Verification, Ablation Plan & Synthetic Balancing
* **Task 4.1: Verify & Solidify 1D-CNN Architecture (Section 3.1.2):**
  - Parameter calculation check:
    - Input: $[64 \times 13]$ tensor.
    - 64-Filter Baseline: $16 \times 64 = 1,024 \rightarrow$ Dense(64) $\rightarrow$ Dense(4) = **73,348 parameters** (~73.3 KB INT8).
    - 128-Filter Topology: Conv1D(13 $\rightarrow$ 32) $\rightarrow$ MaxPool $\rightarrow$ Conv1D(32 $\rightarrow$ 64) $\rightarrow$ MaxPool $\rightarrow$ Conv1D(64 $\rightarrow$ 128) $\rightarrow$ MaxPool $\rightarrow$ Flatten ($8 \times 128 = 1,024$) $\rightarrow$ Dense(64) $\rightarrow$ Dense(4) = **$\approx 105,000$ parameters** (~105 KB INT8). Fits easily into ESP32-S3 Flash with $<45\text{ KB}$ SRAM Tensor Arena.
  - Formalize an **Ablation Study Plan**:
    - Filter topologies: 32/64 vs. 64/128 vs. 32/64/128.
    - Kernel size: $k=3$ vs. $k=5$.
    - Pooling / Head: Flatten vs. Global Average Pooling (GAP).
    - Regularization: with and without Batch Normalization.
    - Baselines for comparison: Random Forest (time-domain features) and CNN-LSTM (Arce-Saenz [29]).
    - Benchmark metric: Macro $F_1$, INT8 model size, Tensor Arena RAM, and inference latency on ESP32-S3 Core 1.
* **Task 4.2: Synthetic Data Augmentation Protocol (Section 3.1.1 & 3.1.2):**
  - Implement Gaussian jittering ($\sigma = 0.05$) and time-warping ($\alpha \in [0.9, 1.1]$) to balance training batches.
  - Weighted loss function:
    $$w_m = \frac{N_{total}}{4 \cdot N_m}$$
  - Update Table 3.1 target dataset quotas for 4 classes.

---

### Work Package 5: Web Application Re-engineering (Hazard Map + Driver Navigation Alerts)
* **Task 5.1: Remove Priority Matrix & De-emphasize DBSCAN (Section 2.1.10 & 3.1.5):**
  - Completely remove Table 3.3 (2D Municipal Road Hazard Priority Matrix) and related narrative.
  - De-emphasize DBSCAN: treat it purely as an automated PostGIS deduplication query (`ST_ClusterDBSCAN(eps=10m, minpoints=3)`).
* **Task 5.2: Redesign as Accessible Web App (PWA) with Real-Time Driver Proximity Alert Navigation (Section 3.1.5):**
  - **Technology:** Progressive Web App (React.js + Leaflet.js / OpenStreetMap), HTML5 Geolocation API, Web Speech API / Web Audio API.
  - **Feature 1: Interactive Road Hazard Map:**
    - Visualizes confirmed hazard points, color-coded by the 4 classes.
    - Interactive modal inspecting vertical shockwave waveform (Chart.js) and road grade.
  - **Feature 2: Real-Time Driver Proximity Alert Navigation ("Drive Mode"):**
    - Tracks vehicle coordinates and **heading direction** (`position.coords.heading`) to prevent false alarms from opposing carriageways.
    - Calculates speed-dependent dynamic alert distance:
      $$d_{alert} = v \cdot t_{reaction} + d_{buffer}$$
      (e.g., $50\text{--}80\text{ m}$ ahead at urban driving speeds).
    - Audio chime / voice prompt: *"Caution: Pothole 60 meters ahead - Please slow down."*
  - **Feature 3: Slope-Aware Hazard Warning:**
    - Queries stored road grade ($G = \tan\theta \times 100\%$) associated with the upcoming road segment.
    - If $|G| \ge 4\%$ (steep downhill/uphill per AASHTO standards [12]), issues specialized warning:
      - *"Caution: Steep downhill with road surface hazard ahead - Brake early."*
  - **Limitation Documentation:** Explicitly state browser background execution limitations on mobile OS (especially iOS WebKit constraints).

---

### Work Package 6: Comprehensive Review of Related Studies & Synthesis Matrix
* **Task 6.1: Integrate Uncited References [30]–[38] and Recent Literature (Section 2.3):**
  - Integrate and critically analyze:
    - Celaya-Padilla et al. (2023) [14] (Deep learning on inertial sequences)
    - Aguilar-González & Medina Santiago (2025) [38] (CNN road event detection)
    - Surblys et al. (2024) [35] (Vehicle dynamics & pavement classification)
    - Bulut et al. (2025) (Lightweight IMU pipeline)
    - Harikrishnan & Gopi (2017) [13] (Signal processing & frequency regimes)
    - Sattar et al. (2024) [23] (Vibration sensing & GIS mapping)
    - Eriksson et al. (2008) [30], Mohan et al. (2008) [31], Bhoraskar et al. (2012) [32] (Foundational mobile crowdsensing)
* **Task 6.2: Build Comprehensive Comparative Synthesis Matrix Table (Table 2.2 [NEW]):**
  - Structure an 8-column benchmark table:
    1. Study (Author & Year)
    2. Sensor & Placement (Unsprung vs. In-Cabin)
    3. Hardware Platform (Edge MCU vs. Automotive PC vs. Smartphone)
    4. Method / Model Architecture
    5. Classified Surface Conditions
    6. Operating Speed Range
    7. Reported Performance
    8. Limitations & "Our Take" (TrackSense Differentiation)

---

### Work Package 7: Chapter 3 Methodology Revisions & Validation Benchmarks
* **Task 7.1: Synchronize System Model Diagrams (Section 3.1):**
  - Update Figures 3.1, 3.2, 3.4, and 3.5 to reflect ESP32-S3, 4 classes, and the Web App proximity navigation system.
* **Task 7.2: Physical Setup Details (Section 3.2):**
  - Detail exact mounting of ICM-20649 on Mazda 3 front steering knuckles.
  - Include dashcam and passenger mobile phone logging setup in Section 3.2.
* **Task 7.3: Bill of Materials (BOM) & Costs (Section 3.3):**
  - Update Table 3.4 for ESP32-S3 boards ($\approx \text{PHP } 500\text{ ea}$). Total hardware budget $\approx \text{PHP } 8,260$.
  - State the purpose of spare IMUs and development MCUs.
* **Task 7.4: Field Testing & Quantitative Performance Benchmarks (Section 3.5):**
  - Revise Table 3.8 speed bands: $5\text{--}15$, $15\text{--}30$, and $30\text{--}40\text{ km/h}$.
  - Correct Haversine formula ($R = 6,371\text{ km}$).
  - Table 3.9 Target Benchmarks:
    - Multi-Class Macro $F_1 \ge 0.88$ across 4 classes.
    - Binary Anomaly Detection Macro $F_1 \ge 0.94$ (Safety Net).
    - Speed-band invariance: variance $\le 3.0\%$ across bands.
    - ESP32-S3 on-device inference latency: benchmark target $\le 12.0\text{ ms}$.
    - Proximity alert trigger response latency: $< 500\text{ ms}$ upon entering geofence buffer.
* **Task 7.5: Master IEEE Bibliography Audit & Synchronization:**
  - Verify and resolve DOIs and citations for all references.
  - Add primary citations for RA 4136, JMC 2018-001, and Naga City Ordinance 2019-099.

---

## 4. Suggested 4-Week Execution Schedule

- **Week 1: Foundations & Errata Fixes**
  - Lock 3 core decisions (4 classes, speed envelope, ESP32-S3).
  - Resolve errata E1 through E11 across all chapters.
  - Rewrite Objectives (3 core objectives + safety net) and Scope (Task 1.1, 1.2, 1.3).
  - Remove all rain and waterproofing references.
- **Week 2: Literature & Theory Expansion**
  - Write statutory speed limit subsection (RA 4136, Naga City Ordinance 2019-099).
  - Write speed-banding dynamics section (Task 2.2).
  - Expand 1D-CNN mathematical theory and diagram (Task 2.3).
  - Write synthetic data augmentation review (Task 2.4).
  - Build the comprehensive Related Studies Synthesis Matrix (Table 2.2).
- **Week 3: Hardware, Embedded AI & Power Redesign**
  - Update MCU specifications to ESP32-S3 with `esp-nn` vector acceleration.
  - Complete the itemized electrical power budget calculations (Task 3.3).
  - Address I²C bus cable buffering/shielding (Task 3.2).
  - Formalize the 1D-CNN architecture verification and ablation study plan (Task 4.1).
- **Week 4: Web Application Redesign & Final Manuscript Polish**
  - Redesign Web App specifications: Hazard Map + Real-Time Driver Proximity Alert Navigation with heading filter and slope warnings (Task 5.2).
  - Remove 2D Priority Matrix and de-emphasize DBSCAN (Task 5.1).
  - Update all Chapter 3 diagrams, BOM, and Table 3.9 benchmark metrics.
  - Final audit of the IEEE master bibliography and complete the Abstract.
