---
title: TrackSense Manuscript Revision Task Checklist & Assignment Matrix
type: tracker
project: TrackSense
institution: Ateneo de Naga University
degree: BS Computer Engineering
date: 2026-10-14
team_members:
  - John Ezekiel L. Gonzales
  - Matt Rayner P. Santiago
  - Manuel Gian A. Tipay
tags:
  - thesis/tasks
  - assignment-matrix
  - chapters-1-to-3
  - errata-fixes
---

# TrackSense: Revision Task Checklist & Team Assignment Matrix (Chapters 1 to 3)

> **Document Purpose:** Actionable, assignable task tracker for distributing manuscript revisions, hardware updates, ML re-verification, and Web App engineering among co-researchers.  
> **Master Reference:** [[TrackSense_Chapters_1_to_3_Revision_Plan]]  
> **Team Members:** John Ezekiel L. Gonzales, Matt Rayner P. Santiago, Manuel Gian A. Tipay  

---

## 4-Week Working Order & Assignment Overview

| Timeline | Focus Area | Recommended Lead | Status |
| :--- | :--- | :--- | :---: |
| **Week 1** | **Foundations, Scope & Inconsistency Errata (Tasks 15, 1, 2, 4, Errata E1–E11)** | All Co-Researchers | `Pending` |
| **Week 2** | **Literature & Theory Batch (Tasks 3, 5/7, 9, 13, 14, Synthesis Matrix)** | Research & ML Leads | `Pending` |
| **Week 3** | **Technical Redesign (Tasks 11, 10, 8: ESP32-S3, CNN Ablation, Power Budget)** | Hardware & ML Leads | `Pending` |
| **Week 4** | **Web App Re-engineering & Final Tables (Tasks 6, 12, BOM, Benchmarks, Refs)** | Cloud & Systems Leads | `Pending` |

---

## Phase 0: Critical Draft Inconsistencies & Errata Fixes (Immediate)

- [ ] **Task E1: Harmonize Operating Speed Range Contradiction**
  - **Issue:** Scope 1.5.D says $5\text{--}30\text{ km/h}$; Section 3.1.1.B says $5\text{--}40\text{ km/h}$; Eq. 3.5 uses $v_{max}=40$; Table 3.8 has a $30\text{--}40\text{ km/h}$ band.
  - **Resolution:** Standardize text: Nominal operating range is $5\text{--}30\text{ km/h}$ (aligned with RA 4136 and Naga City speed limit laws); full evaluation envelope extends to $40\text{ km/h}$ for stress-testing. Eq. 3.5 uses $v_{max}=40\text{ km/h}$.
  - **Assignee:** `[ ] John  [ ] Matt  [ ] Manuel`

- [ ] **Task E2: Resolve Standstill Threshold Conflict**
  - **Issue:** Section 3.1.1.B states $< 3\text{ km/h}$; Section 3.1.4.A header labels $v > 3\text{ km/h}$ but body states "at least 5 km/h".
  - **Resolution:** Define distinct operational roles: $3\text{ km/h}$ is the standstill gate for pausing raw sensor logging during stops/traffic; $5\text{ km/h}$ is the minimum speed threshold for event-driven telemetry transmission.
  - **Assignee:** `[ ] John  [ ] Matt  [ ] Manuel`

- [ ] **Task E3: Correct Flatten Layer Size & Table 3.2 Error**
  - **Issue:** Section 3.1.2.B says 1,024; figure description says 1,280. Table 3.2 row 3 says "32 filters" when it should be 64.
  - **Resolution:** Verify mathematics: input 64 downsampled twice by pool size 2 yields 16. For 64 filters, $16 \times 64 = 1,024$. Correct figure description and Table 3.2 row 3.
  - **Assignee:** `[ ] John  [ ] Matt  [ ] Manuel`

- [ ] **Task E4: Correct Haversine Earth Radius Typo**
  - **Issue:** Page 69, Eq. 3.13 uses $R = 6731\text{ km}$.
  - **Resolution:** Correct equation and text to Earth's mean radius: $R = 6,371\text{ km}$ ($6,371,000\text{ m}$).
  - **Assignee:** `[ ] John  [ ] Matt  [ ] Manuel`

- [ ] **Task E5: Correct Sensor Location in Section 2.1.5**
  - **Issue:** Page 17 states "acquired from in-cabin motion sensors", contradicting wheel assembly unsprung mounting.
  - **Resolution:** Change to "acquired from vehicle unsprung wheel-assembly motion sensors".
  - **Assignee:** `[ ] John  [ ] Matt  [ ] Manuel`

- [ ] **Task E6: Add In-Cabin Logging Setup to Physical Setup Section 3.2**
  - **Issue:** Section 3.5.2 mentions passenger mobile logging software and dashcam, but Section 3.2 omits them.
  - **Resolution:** Include the passenger smartphone logging setup and dashcam verification unit in Section 3.2.
  - **Assignee:** `[ ] John  [ ] Matt  [ ] Manuel`

- [ ] **Task E7: Clarify Spare Hardware in BOM (Table 3.4)**
  - **Issue:** Table 3.4 lists 4 ICMs and 3 ESP32s for two nodes without explaining the extras.
  - **Resolution:** Add note: 2 IMUs in service + 2 calibration/benchtop spares; 1 active vehicle MCU + 1 lab development unit + 1 offline training unit.
  - **Assignee:** `[ ] John  [ ] Matt  [ ] Manuel`

- [ ] **Task E8: Audit and Reconcile Master References**
  - **Issue:** References [30]–[38] are in the bibliography but never cited in text; references [5] and [6] (UN SDGs) are never cited; check citations [4], [14], [22], [23].
  - **Resolution:** Integrate [30]–[38] into Chapter 2 narrative and Table 2.2 matrix. Add citations for [5] and [6] in Section 1.1. Verify all DOIs.
  - **Assignee:** `[ ] John  [ ] Matt  [ ] Manuel`

---

## Work Package 1: Chapter 1 Alignment & Scope Refinement (Week 1)

### - [ ] Task 1.1: Streamline to 3 Core Objectives with Anomaly Safety Net
- **Target Section:** Section 1.4 (`08 - Chapter Drafts/Chapter 1/1.4_Objectives_of_the_Study.md`)
- **Priority:** `Crucial`
- **Assignee:** `[ ] John  [ ] Matt  [ ] Manuel`
- **Actions Required:**
  1. Revise General Objective to emphasize collecting vehicular road vibration signatures, classifying common road surface anomalies, and providing spatial mapping and real-time driver hazard alerts via a Web App.
  2. Consolidate Specific Objectives from 5 to 3:
     - **Obj 1:** Develop an embedded sensing unit using ESP32-S3, dual unsprung 6-DOF IMUs, and GNSS to synchronously collect road vibration and GPS data.
     - **Obj 2:** Collect, augment, and annotate a dataset to train, quantize (INT8), and deploy an on-device 1D-CNN classifier for road surface conditions.
     - **Obj 3:** Develop an accessible Web Application that maps road hazards and provides real-time driver proximity alerts (including steep slope warnings).
  3. **Safety Net:** Add explicit reporting of a binary **Normal vs. Anomaly** detection metric in the evaluation criteria as an academic fallback.
- **Deliverable:** Approved Section 1.4 draft.

---

### - [ ] Task 1.2: Realign Problem Statement & Specific Questions
- **Target Section:** Section 1.2 (`08 - Chapter Drafts/Chapter 1/1.2_Statement_of_the_Problem.md`)
- **Priority:** `High`
- **Assignee:** `[ ] John  [ ] Matt  [ ] Manuel`
- **Actions Required:**
  1. Update RQ2 to state: *"How accurately can the proposed edge signal processing and TinyML classification approach distinguish the four defined road surface classes using multi-axis IMU data and vehicle speed?"*
  2. Update RQ4 to focus on event-driven telemetry efficiency and cloud spatial deduplication.
  3. Update RQ5 to evaluate the accessible Web App's driver proximity alert navigation system.
- **Deliverable:** Revised Section 1.2.

---

### - [ ] Task 1.3: Refine Scope & Delimitation (IMU Knuckle Mounting & Rain Removal)
- **Target Section:** Section 1.5 (`08 - Chapter Drafts/Chapter 1/1.5_Scope_and_Delimitation.md`)
- **Priority:** `Crucial`
- **Assignee:** `[ ] John  [ ] Matt  [ ] Manuel`
- **Actions Required:**
  1. **Define Exact IMU Location:** Specify that dual 6-DOF IMUs are rigidly mounted directly onto the unsprung mass of the vehicle's front suspension, specifically attached to the left and right front steering knuckles (or lower control arms). Cite Gillespie (1992) [8] and Li et al. (2018) [9].
  2. **Delete Rain Exclusion:** **Completely delete Scope H.** Remove all statements excluding rain or wet pavement.
  3. Update target conditions to 4 classes.
  4. Clarify speed envelope ($5\text{--}30\text{ km/h}$ nominal urban range, tested to $40\text{ km/h}$).
- **Deliverable:** Cleaned Section 1.5.

---

## Work Package 2: Literature Review Expansion & Theoretical Grounding (Week 2)

### - [ ] Task 2.1: Add Philippine Statutory Speed Limits (RA 4136, JMC 2018-001 & Naga City Ordinance)
- **Target Section:** Section 2.1.6 (`06 - Drafts/Chapter_2_Theoretical_Background.md`)
- **Priority:** `High`
- **Assignee:** `[ ] John  [ ] Matt  [ ] Manuel`
- **Actions Required:**
  1. Cite **Republic Act No. 4136** (1964), Section 35 ($40\text{ km/h}$ on through boulevards; $30\text{ km/h}$ on city streets; $20\text{ km/h}$ in crowded/school zones).
  2. Cite DOTr-DPWH-DILG **Joint Memorandum Circular (JMC) No. 2018-001**.
  3. Cite **Naga City Ordinance No. 2019-099** (enacted Dec 5, 2019, amending Ordinance 93-049), setting default $30\text{ km/h}$ city street speed limits.
  4. Use these legal citations to formally justify TrackSense's operating speed range.
- **Deliverable:** New statutory speed limit subsection in Section 2.1.6.

---

### - [ ] Task 2.2: Add Speed-Banding Kinematic Dynamics Review
- **Target Section:** Section 2.1.6 (`06 - Drafts/Chapter_2_Theoretical_Background.md`)
- **Priority:** `High`
- **Assignee:** `[ ] John  [ ] Matt  [ ] Manuel`
- **Actions Required:**
  1. Review Carlos et al. [16], Eriksson [30], and Harikrishnan & Gopi [13].
  2. Detail the low-speed quasi-static roll phenomenon: at $5\text{--}10\text{ km/h}$, the tire rolls into and out of defects quasi-statically without exciting suspension bounce/hop resonance ($\approx 10\text{--}15\text{ Hz}$), resulting in negligible amplitude variation.
  3. Detail dynamic amplification at higher bands ($10\text{--}20$, $20\text{--}30$, $30\text{--}40\text{ km/h}$).
- **Deliverable:** Theoretical section explaining speed-banding behavior.

---

### - [ ] Task 2.3: Expand 1D-CNN Mathematical Formulation & Structural Theory
- **Target Section:** Section 2.1.8 (`06 - Drafts/Chapter_2_Theoretical_Background.md`)
- **Priority:** `Crucial`
- **Assignee:** `[ ] John  [ ] Matt  [ ] Manuel`
- **Actions Required:**
  1. Detail 1D discrete temporal convolution equations:
     $$y_k(t) = \sigma \left( \sum_{c=1}^{C_{in}} \sum_{m=-K/2}^{K/2} x_c(t - m) \cdot w_{k,c}(m) + b_k \right)$$
  2. Explain receptive fields, downsampling via 1D max-pooling, and Global Average Pooling (GAP) vs. Flatten.
  3. Compare computational complexity against LSTMs/RNNs and 2D-CNNs.
  4. Add schematic diagram of a 1D kernel sliding over a $[64 \times 13]$ tensor.
- **Deliverable:** Expanded 1D-CNN theoretical section.

---

### - [ ] Task 2.4: Add Review on Synthetic Data Generation & Time-Series Augmentation
- **Target Section:** Section 2.1.11 [NEW] (`06 - Drafts/Chapter_2_Theoretical_Background.md`)
- **Priority:** `Medium`
- **Assignee:** `[ ] John  [ ] Matt  [ ] Manuel`
- **Actions Required:**
  1. Address class imbalance in vibration data.
  2. Review augmentation methods: Gaussian jittering ($\mathcal{N}(0, \sigma^2)$), amplitude scaling, time-warping (DTW), window slicing, and generative models (TimeGAN, VAE, SMOTE for time-series).
  3. Define boundary: synthetic data supplements training only; test and holdout sets strictly use 100% real empirical field data.
- **Deliverable:** New Section 2.1.11.

---

### - [ ] Task 2.5: Reorganize Road Surface Anomalies into 4 Consolidated Classes
- **Target Section:** Section 2.1.1 (`06 - Drafts/Chapter_2_Theoretical_Background.md`)
- **Priority:** `High`
- **Assignee:** `[ ] John  [ ] Matt  [ ] Manuel`
- **Actions Required:**
  1. Reorganize Section 2.1.1 and Table 2.1 into 4 classes: Normal Road, Pothole, Speed Bump, Bad Road Surface / Uneven Surface.
  2. Define the Bad Road Surface class by sustained/repeated vibration variance and energy (incorporating cracks, joints, and corrugations).
- **Deliverable:** Updated Section 2.1.1 and Table 2.1.

---

## Work Package 3: Hardware Transition, Mounting & Power Budget (Week 3)

### - [ ] Task 3.1: Update Microcontroller Specifications to ESP32-S3
- **Target Section:** Section 2.2.1 and Section 3.1.3 (`06 - Drafts/Chapter_2_Review_of_Related_Literature.md`)
- **Priority:** `Crucial`
- **Assignee:** `[ ] John  [ ] Matt  [ ] Manuel`
- **Actions Required:**
  1. Update MCU specifications from ESP32-WROOM-32 (LX6) to **ESP32-S3** (dual-core 32-bit Xtensa LX7 @ $240\text{ MHz}$, $512\text{ KB}$ SRAM).
  2. Detail the **ESP32-S3 Vector Instructions (SIMD)** and how `esp-nn` hardware-accelerates INT8 convolution and matrix multiplication.
  3. Frame the $12\text{--}15\text{ ms}$ inference latency as a target benchmark to be validated on hardware.
- **Deliverable:** ESP32-S3 hardware specifications across Chapters 2 and 3.

---

### - [ ] Task 3.2: I²C Bus Reliability & Long-Cable Mitigation
- **Target Section:** Section 3.2.1 (`Chapter_3_Drafts/`)
- **Priority:** `High`
- **Assignee:** `[ ] John  [ ] Matt  [ ] Manuel`
- **Actions Required:**
  1. Address long-cable capacitance and noise on the 400 kHz I²C bus between wheels and in-cabin MCU.
  2. Specify shielded twisted-pair cabling or an active differential I²C bus buffer (PCA9615 / LTC4311).
- **Deliverable:** Robust bus design documented in Section 3.2.1.

---

### - [ ] Task 3.3: Comprehensive Electrical Power Budget & Computation
- **Target Section:** Section 2.2.5 & Section 3.2.3 (`06 - Drafts/Chapter_2_Review_of_Related_Literature.md`)
- **Priority:** `High`
- **Assignee:** `[ ] John  [ ] Matt  [ ] Manuel`
- **Actions Required:**
  1. Add full electrical calculation:
     - 12V auxiliary DC socket ($11.8\text{V--}14.4\text{V}$) $\rightarrow$ Buck converter ($\eta = 88\%$) $\rightarrow$ Regulated 5.0V bus.
  2. Construct Itemized Electrical Power Budget Table:
     - ESP32-S3: $3.3\text{V}$, $95\text{ mA}$ typ / $310\text{ mA}$ peak ($1.02\text{ W}$).
     - Dual ICM-20649: $3.3\text{V}$, $7\text{ mA}$ total ($0.023\text{ W}$).
     - NEO-M8N GNSS: $3.3\text{V}/5\text{V}$, $35\text{ mA}$ typ / $45\text{ mA}$ peak ($0.225\text{ W}$).
     - 4G LTE USB Modem: $5.0\text{V}$, $220\text{ mA}$ typ / $850\text{ mA}$ peak ($4.25\text{ W}$).
     - Total 5V Bus: $450\text{ mA}$ typ / $1,350\text{ mA}$ peak ($\approx 5.53\text{ W}$).
     - Total 12V Current: $\approx 213\text{ mA}$ typ / $\approx 524\text{ mA}$ peak ($\approx 6.28\text{ W}$).
  3. Validate vehicle alternator/battery loading (less than $5\%$ of typical $120\text{ W}$ accessory port capacity).
  4. Specify an in-line USB power meter check during physical evaluation.
- **Deliverable:** Complete power budget section and calculation table.

---

### - [ ] Task 3.4: Enclosure Physical Protection (Remove Waterproofing)
- **Target Section:** Section 2.2.6 & Section 3.2.2 (`06 - Drafts/Chapter_2_Review_of_Related_Literature.md`)
- **Priority:** `Normal`
- **Assignee:** `[ ] John  [ ] Matt  [ ] Manuel`
- **Actions Required:**
  1. Remove "moisture" and "waterproofing" claims.
  2. Frame 3D-printed enclosure as a rigid mechanical mount for unsprung mass attachment, dust deflection, and cable strain relief.
- **Deliverable:** Accurate enclosure descriptions.

---

## Work Package 4: 1D-CNN Architecture Verification, Ablation & Balancing (Week 3)

### - [ ] Task 4.1: Verify & Solidify 1D-CNN Architecture (128 Filters & Ablation Plan)
- **Target Section:** Section 3.1.2 (`Chapter_3_Drafts/`)
- **Priority:** `Crucial`
- **Assignee:** `[ ] John  [ ] Matt  [ ] Manuel`
- **Actions Required:**
  1. Parameter calculation verification:
     - 4-class output: Dense output is $64 \times 4 + 4 = 260$ parameters.
     - Baseline 64-filter total: 73,348 parameters (~73.3 KB INT8).
     - 128-filter 3-block total: $\approx 105,000$ parameters (~105 KB INT8). Fits Flash easily, requires $<45\text{ KB}$ SRAM Tensor Arena.
  2. Design an **Ablation Study Plan**:
     - Filter topologies: 32/64 vs. 64/128 vs. 32/64/128.
     - Kernel size: 3 vs. 5.
     - Pooling: Flatten vs. Global Average Pooling.
     - Regularization: with and without Batch Normalization.
     - Baselines: Feature-based Random Forest and CNN-LSTM.
     - Metrics: Macro $F_1$, model size, Tensor Arena size, and measured latency on ESP32-S3 with `esp-nn`.
  3. Update Table 3.2 for 4 classes.
- **Deliverable:** Verified 1D-CNN architecture specification and ablation plan.

---

### - [ ] Task 4.2: Implement Synthetic Data Augmentation Protocol
- **Target Section:** Section 3.1.1 & 3.1.2 (`Chapter_3_Drafts/`)
- **Priority:** `High`
- **Assignee:** `[ ] John  [ ] Matt  [ ] Manuel`
- **Actions Required:**
  1. Define synthetic augmentation parameters: Gaussian jittering ($\sigma = 0.05$), time-warping ($\alpha \in [0.9, 1.1]$).
  2. Formulate class balancing loss weighting ($w_m = N_{total} / (4 \cdot N_m)$).
  3. Recompute Table 3.1 target dataset quotas for 4 classes.
- **Deliverable:** Synthetic data contingency protocol documented in methodology.

---

## Work Package 5: Web Application Re-engineering (Week 4)

### - [ ] Task 5.1: Remove Priority Matrix & De-emphasize DBSCAN
- **Target Section:** Section 2.1.10 & Section 3.1.5 (`Chapter_3_Drafts/`)
- **Priority:** `Crucial`
- **Assignee:** `[ ] John  [ ] Matt  [ ] Manuel`
- **Actions Required:**
  1. Completely remove Table 3.3 (2D Municipal Road Hazard Priority Matrix) and related narrative.
  2. De-emphasize DBSCAN: treat it purely as an automated PostGIS deduplication query (`ST_ClusterDBSCAN(eps=10m, minpoints=3)`).
- **Deliverable:** Cleaned manuscript text.

---

### - [ ] Task 5.2: Redesign as Accessible Web App with Driver Alert Navigation
- **Target Section:** Section 3.1.5 (`Chapter_3_Drafts/`)
- **Priority:** `Crucial`
- **Assignee:** `[ ] John  [ ] Matt  [ ] Manuel`
- **Actions Required:**
  1. Re-architect the Web App (React.js + Leaflet.js / PWA) to feature two primary modes:
     - **Mode 1: Interactive Road Hazard Map:** Visualizing confirmed hazard points, color-coded by the 4 classes, with clickable waveform inspectors.
     - **Mode 2: Real-Time Driver Proximity Alert Navigation ("Drive Mode"):**
       - Uses device GPS (`navigator.geolocation.watchPosition`).
       - Tracks vehicle heading (`coords.heading`) to filter out opposite carriageways.
       - Dynamic speed-dependent look-ahead distance ($d_{alert} = v \cdot t_{reaction} + d_{buffer}$).
       - Visual warning banner + auditory chime within $50\text{--}80\text{ m}$ buffer.
  2. **Slope-Aware Hazard Warning:** Query stored road grade ($G = \tan\theta \times 100\%$). If $|G| \ge 4\%$, trigger:
     - *"Caution: Steep downhill with road surface hazard ahead - Brake early."*
  3. Document iOS WebKit background execution limitations.
- **Deliverable:** Comprehensive Section 3.1.5 detailing the dual-mode Web App.

---

## Work Package 6: Literature Review Expansion & Synthesis Matrix (Week 2/4)

### - [ ] Task 6.1: Add Recent & Pertinent Related Studies
- **Target Section:** Section 2.3 (`06 - Drafts/Chapter_2_Review_of_Related_Literature.md`)
- **Priority:** `High`
- **Assignee:** `[ ] John  [ ] Matt  [ ] Manuel`
- **Actions Required:**
  1. Write detailed analytical reviews for:
     - Celaya-Padilla et al. (2023) [14] (Deep learning on inertial sequences)
     - Aguilar-González & Medina Santiago (2025) [38] (CNN road event detection)
     - Surblys et al. (2024) [35] (Vehicle dynamics & pavement classification)
     - Bulut et al. (2025) (Lightweight IMU pipeline)
     - Harikrishnan & Gopi (2017) [13] (Signal processing & frequency bands)
     - Sattar et al. (2024) [23] (Vibration sensing & GIS mapping)
     - Foundational mobile sensing: Eriksson et al. (2008) [30], Mohan et al. (2008) [31], Bhoraskar et al. (2012) [32].
- **Deliverable:** Expanded Section 2.3.

---

### - [ ] Task 6.2: Construct the Comprehensive Synthesis Matrix Table
- **Target Section:** Section 2.3.5 (`06 - Drafts/Chapter_2_Review_of_Related_Literature.md`)
- **Priority:** `Crucial`
- **Assignee:** `[ ] John  [ ] Matt  [ ] Manuel`
- **Actions Required:**
  1. Construct Table 2.2 (Comparative Synthesis Matrix):
     - Columns: Author(s) & Year, Hardware / Sensing Setup, Edge vs. Cloud Processing, ML / Classification Algorithm, Target Classes, Operating Speed Range, Reported Performance, Limitations & Gaps, and TrackSense Differentiation ("Our Take").
  2. Synthesize how TrackSense bridges unsprung dual-IMU sensing, low-cost vector-accelerated TinyML on ESP32-S3, and consumer-accessible hazard navigation.
- **Deliverable:** Completed Table 2.2 synthesis matrix.

---

## Work Package 7: Chapter 3 Methodology Revisions & Validation Benchmarks (Week 4)

### - [ ] Task 7.1: Update System Model & Implementation Diagrams
- **Target Section:** Section 3.1 (`Chapter_3_Drafts/`)
- **Priority:** `High`
- **Assignee:** `[ ] John  [ ] Matt  [ ] Manuel`
- **Actions Required:**
  1. Update Figure 3.1 (System Model Block Diagram).
  2. Update Figure 3.2 (1D-CNN Architecture Diagram).
  3. Update Figure 3.4 (Edge Telemetry Pipeline).
  4. Update Figure 3.5 (Web Application Architecture).
- **Deliverable:** Synchronized figures reflecting ESP32-S3, 4 classes, and the Web App alert system.

---

### - [ ] Task 7.2: Update Bill of Materials (BOM) & Software Breakdown
- **Target Section:** Section 3.3 (`Chapter_3_Drafts/`)
- **Priority:** `Normal`
- **Assignee:** `[ ] John  [ ] Matt  [ ] Manuel`
- **Actions Required:**
  1. Update Table 3.4: Replace ESP32 with ESP32-S3 boards ($\approx \text{PHP } 500\text{ ea}$). Total hardware budget $\approx \text{PHP } 8,260$.
  2. Confirm zero-cost software architecture in Table 3.6 (Supabase, HiveMQ, Vercel, Leaflet.js).
- **Deliverable:** Updated BOM tables in Section 3.3.

---

### - [ ] Task 7.3: Update Field Testing & Quantitative Performance Benchmarks
- **Target Section:** Section 3.5 (`Chapter_3_Drafts/`)
- **Priority:** `High`
- **Assignee:** `[ ] John  [ ] Matt  [ ] Manuel`
- **Actions Required:**
  1. Update Table 3.8 speed bands: $5\text{--}15$, $15\text{--}30$, and $30\text{--}40\text{ km/h}$.
  2. Correct Haversine formula ($R = 6,371\text{ km}$).
  3. Update Table 3.9 (System Evaluation Criteria and Target Benchmarks):
     - Multi-Class Macro $F_1 \ge 0.88$ across 4 classes.
     - Binary Anomaly Detection Macro $F_1 \ge 0.94$ (Safety Net).
     - Speed-band invariance ($\le 3.0\%$ variance across bands).
     - ESP32-S3 on-device inference latency: benchmark target $\le 12.0\text{ ms}$.
     - Proximity alert trigger response latency: $< 500\text{ ms}$ upon entering geofence buffer.
- **Deliverable:** Updated evaluation criteria and target benchmarks in Section 3.5.

---

### - [ ] Task 7.4: Master Reference & Bibliography Synchronization
- **Target Section:** References Section (`05 - Research Papers/Master_Project_References.md`)
- **Priority:** `High`
- **Assignee:** `[ ] John  [ ] Matt  [ ] Manuel`
- **Actions Required:**
  1. Add IEEE citation for Republic Act No. 4136.
  2. Add IEEE citation for DOTr-DPWH-DILG JMC No. 2018-001.
  3. Add IEEE citation for Naga City Ordinance No. 2019-099.
  4. Ensure all newly added related studies are indexed with full DOIs and IEEE formatting.
- **Deliverable:** Complete and valid master IEEE bibliography.
