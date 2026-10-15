# Chapter 3 (Methodology) Comprehensive Revision Plan

This document establishes the systematic engineering plan to overhaul Chapter 3 of the *TrackSense* thesis manuscript. The plan reconciles the current baseline (derived 1:1 from the defense PDF) with the updated architectural decisions, vehicle dynamics principles, sensor hardware capabilities, and focused evaluation metrics.

---

## User Review Required

> [!IMPORTANT]
> **Summary of Strategic Decisions Incorporated:**
> 1. **Operating Speed Envelope ($5\text{--}30\,\text{km/h}$):** Standardized on five $5\,\text{km/h}$ discrete test bands ($5\text{--}10$, $11\text{--}15$, $16\text{--}20$, $21\text{--}25$, $26\text{--}30\,\text{km/h}$) grounded in urban statutory limits (RA 4136, Naga City Ordinance 2019-099). Intra-band kinematic stability justifies these increments.
> 2. **Sensor Polling Rate ($375\,\text{Hz}$):** Verified as the hardware-native Output Data Rate of the ICM-20649 ($\text{SMPLRT\_DIV} = 2$). At $400\,\text{kHz}$ Fast-Mode $\text{I}^2\text{C}$, reading both knuckle IMUs takes $\approx 750\,\mu\text{s}$, consuming only $28.1\%$ of the $2.667\,\text{ms}$ cycle, leaving $>70\%$ bus headroom.
> 3. **Relocation of Benchtop Calibration:** Moved from Section 3.5 (Testing & Evaluation) to Chapter 2 (Component 2: System Components / Hardware Integration), reserving Section 3.5 exclusively for model validation and field trials.
> 4. **Target Dataset Quota & Synthetic Padding:** Defined a balanced target quota of **100 physical spatial windows per class per speed band** ($4 \text{ classes} \times 5 \text{ bands} \times 100 = 2,000\text{ windows}$). Any class-band deficit is padded via synthetic data augmentation (Gaussian jittering $\sigma = 0.05$, spatial scaling $\alpha \in [0.9, 1.1]$) with a dedicated methodology subsection.
> 5. **Distance-Based Spatial Windowing:** Fully aligned with Chapter 2 Section 2.1.8 ($L = 3.2\,\text{m}$ span, $N = 64$ spatial steps at $\Delta s = 5\,\text{cm}$, $50\%$ spatial stride $S = 1.6\,\text{m}$), replacing legacy fixed temporal windowing.
> 6. **Testing & Benchmark Streamlining:** 
>    - **Removed:** Spatial localization (Haversine error) and End-to-End cloud transmission latency (which depend on external GPS constellation drift and cellular carrier handover rather than the embedded classifier).
>    - **Retained & Refined:** Multi-class Macro $F_1 \ge 0.88$, Binary Safety Net Macro $F_1 \ge 0.94$, Speed-Band Invariance ($\le 3.0\%$ variance across bands), On-Device Inference Latency $\le 10.0\,\text{ms}$ on ESP32-S3 with `esp-nn`, and Driver Proximity Alert Latency $< 500\,\text{ms}$ in Web App Drive Mode.
> 7. **Removal of 2D Priority Matrix:** Completely removed Table 3.3 and related text; replaced by the **Dual-Mode Web Application** (Mode 1: Municipal Hazard Map; Mode 2: Real-Time Drive Mode navigation).

---

## Technical Feasibility & Architectural Analysis

### 1. Polling Rate & $\text{I}^2\text{C}$ Bus Timing Analysis ($375\,\text{Hz}$ vs. $>400\,\text{Hz}$)
* **ICM-20649 Hardware Registers:** The gyroscope and accelerometer output data rate is derived from an internal $1.125\,\text{kHz}$ base clock via the sample rate divider:
  $$\text{ODR} = \frac{1.125\,\text{kHz}}{1 + \text{SMPLRT\_DIV}}$$
  Integer divider options:
  - $\text{SMPLRT\_DIV} = 0 \longrightarrow 1,125\,\text{Hz}$ ($T_s = 0.889\,\text{ms}$)
  - $\text{SMPLRT\_DIV} = 1 \longrightarrow 562.5\,\text{Hz}$ ($T_s = 1.778\,\text{ms}$)
  - $\text{SMPLRT\_DIV} = 2 \longrightarrow 375.0\,\text{Hz}$ ($T_s = 2.667\,\text{ms}$)
  - $\text{SMPLRT\_DIV} = 3 \longrightarrow 281.25\,\text{Hz}$ ($T_s = 3.556\,\text{ms}$)
  *Conclusion:* The sensor cannot natively generate $400\,\text{Hz}$. Attempting software-timed $400\,\text{Hz}$ introduces severe sampling jitter and aliasing. **$375\,\text{Hz}$ is the hardware-native ceiling below $400\,\text{Hz}$.**
* **$\text{I}^2\text{C}$ Bus Bandwidth Budget:**
  - Fast-Mode $\text{I}^2\text{C}$ clock = $400\,\text{kHz}$ ($2.5\,\mu\text{s}$ per clock bit; 9 clock pulses per byte $\approx 22.5\,\mu\text{s}/\text{byte}$).
  - Reading 12 raw data registers ($a_x, a_y, a_z, \omega_x, \omega_y, \omega_z$ as int16) plus framing protocol overhead requires $\approx 16\text{ bytes} = 144\text{ bits} \approx 360\,\mu\text{s}$ per IMU.
  - For dual knuckle IMUs ($0\text{x}68$ and $0\text{x}69$):
    $$t_{\text{bus}} \approx 2 \times 360\,\mu\text{s} = 720\text{--}750\,\mu\text{s}$$
  - Available period at $375\,\text{Hz}$ = $2,667\,\mu\text{s}$.
  - Bus utilization ratio:
    $$\eta_{\text{bus}} = \frac{750\,\mu\text{s}}{2,667\,\mu\text{s}} \approx 28.1\%$$
  - If pushed to $562.5\,\text{Hz}$ ($1,778\,\mu\text{s}$) or $1,125\,\text{Hz}$ ($889\,\mu\text{s}$), bus utilization exceeds $85\%$, causing bus contention, packet drops, and timing violations across long shielded Cat5e cabling with PCA9615 buffers.
  - **Verdict:** $375\,\text{Hz}$ is the optimal frequency that maximizes spatial resolution while preserving $>70\%$ bus idle margin.

### 2. Vehicle Speed Envelope ($5\text{--}30\,\text{km/h}$) & $5\,\text{km/h}$ Speed Bands
* **Statutory Justification:** Maximum urban speed limit in Philippine city streets and crowded corridors is statutory $30\,\text{km/h}$ under RA 4136 and Naga City Ordinance No. 2019-099.
* **Intra-Band Kinematic Homogeneity:**
  - Dynamic unsprung wheel response is governed by tire stiffness ($k_t$) and suspension damping ($c_s$). Forward velocity scales impact peak amplitude and duration according to $T_{\text{impact}} \approx W_{\text{defect}} / v$.
  - In wide bands ($10\text{--}20\,\text{km/h}$), velocity doubles, compressing impulse duration by $50\%$ and significantly widening feature variance.
  - In narrow $5\,\text{km/h}$ bands ($\Delta v \approx 1.39\,\text{m/s}$):
    1. $5\text{--}10\,\text{km/h}$ (Crawling / Low-speed approach)
    2. $11\text{--}15\,\text{km/h}$ (Congested urban transit)
    3. $16\text{--}20\,\text{km/h}$ (Moderate urban cruising)
    4. $21\text{--}25\,\text{km/h}$ (Free-flow inner roadway)
    5. $26\text{--}30\,\text{km/h}$ (Statutory limit cruising)
  - *Empirical Proof Method:* Intra-band variance is validated by testing whether the coefficient of variation ($CV = \sigma / \mu$) of peak vertical accelerations ($|a_z|$) across identical ground-truth defects remains stable ($CV < 8\%$) within each band, confirming that signal morphology does not fragment within $5\,\text{km/h}$ intervals.

### 3. Spatial Oversampling Validation
* At $375\,\text{Hz}$ polling:
  - At $5\,\text{km/h}$ ($1.39\,\text{m/s}$): raw physical measurement spacing $\Delta d = 1.39 / 375 = 0.37\,\text{cm}$.
  - At $30\,\text{km/h}$ ($8.33\,\text{m/s}$): raw physical measurement spacing $\Delta d = 8.33 / 375 = 2.22\,\text{cm}$.
* Because $\Delta d \le 2.22\,\text{cm} < \Delta s = 5.0\,\text{cm}$ across the entire $5\text{--}30\,\text{km/h}$ range, the IMUs **strictly oversample the spatial grid**, ensuring that the 64-step spatial resampling is always an interpolation rather than an extrapolation.

---

## Proposed Changes Across Chapter 3 Files

### Section 3.1: System's Model

#### [MODIFY] [`3.1_System_Model_Overview.md`](file:///home/notsoeazy/Documents/Thesis/Manuscript_Drafts/Chapter%203/3.1_System_Model_Overview.md)
* Update phase descriptions:
  - Phase 1: $375\,\text{Hz}$ dual unsprung IMU acquisition and distance-based spatial resampling.
  - Phase 2: 4-class 1D-CNN model training with synthetic augmentation padding.
  - Phase 3: INT8 quantization on ESP32-S3 with `esp-nn` vector acceleration.
  - Phase 4: Event-driven MQTT telemetry.
  - Phase 5: Spatial deduplication (PostGIS DBSCAN) and Dual-Mode Web GIS (Hazard Map + Driver Alert Navigation).
* Remove all priority matrix mentions. Update Figure 3.1 block diagram.

#### [MODIFY] [`3.1.1_Data_Acquisition_and_Processing.md`](file:///home/notsoeazy/Documents/Thesis/Manuscript_Drafts/Chapter%203/3.1.1_Data_Acquisition_and_Processing.md)
* **A. Sensor Telemetry:** Change polling rate from $100\,\text{Hz}$ to **$375\,\text{Hz}$** ($\Delta t \approx 2.667\,\text{ms}$). Add technical explanation of native $\text{SMPLRT\_DIV} = 2$ and $\text{I}^2\text{C}$ bus timing ($750\,\mu\text{s}$ read out of $2,667\,\mu\text{s}$, $28.1\%$ load).
* **B. Operational Speed Envelope & Quotas:**
  - Update operating range to $5\text{--}30\,\text{km/h}$.
  - Replace Table 3.1 with structured quota: **100 spatial windows per class per speed band** ($4 \text{ classes} \times 5 \text{ bands} = 2,000\text{ total target windows}$).
  - Detail precedence rule for the 4 classes: $\text{Pothole} \succ \text{Speed Bump} \succ \text{Corrugation} \succ \text{Normal Road}$.
* **C. Digital Signal Conditioning:**
  - Re-compute filter coefficients for $f_s = 375\,\text{Hz}$ ($\Delta t = 0.002667\,\text{s}$), $f_{\text{low}} = 0.5\,\text{Hz}$ and $f_{\text{high}} = 15.0\,\text{Hz}$.
* **D. Distance-Based Spatial Windowing:**
  - Replace legacy temporal windowing ($0.64\,\text{s}$) with distance-based spatial windowing: span $L = 3.2\,\text{m}$, $N = 64$ spatial steps ($\Delta s = 5\,\text{cm}$), $50\%$ spatial stride $S = 1.6\,\text{m}$ (32 steps).
  - Mathematical formulation of distance integration $\Delta s_k = v_{\text{gps}}[k] \cdot \Delta t$ and linear interpolation onto the spatial grid.
  - Input tensor: $\mathbf{X} \in \mathbb{R}^{64 \times 13}$.
* **E. Dataset Balancing & Synthetic Augmentation Protocol [NEW SUBSECTION]:**
  - Detail the synthetic padding protocol when physical events in specific speed bands fall short of the 100-window target: Gaussian jittering ($\sigma = 0.05$), spatial scaling ($\alpha \in [0.9, 1.1]$), and inverse frequency loss weighting ($w_m = N_{\text{total}} / (4 \cdot N_m)$).

#### [MODIFY] [`3.1.2_Machine_Learning_Model_Training.md`](file:///home/notsoeazy/Documents/Thesis/Manuscript_Drafts/Chapter%203/3.1.2_Machine_Learning_Model_Training.md)
* **A. Classes:** Update to 4 classes (*Normal Road*, *Pothole*, *Speed Bump*, *Corrugation*).
* **B. Architecture & Layer Topology:**
  - Input: $[64 \times 13]$ spatial-kinematic tensor.
  - Kernel size: $K = 5$ ($25\,\text{cm}$ physical pavement receptive field).
  - Update dense output layer to 4 units with Softmax ($64 \times 4 + 4 = 260$ parameters). Total trainable parameters = $73,348$ ($\approx 73.3\,\text{KB}$ INT8).
  - Update Table 3.2.
* **C. Loss & Optimization:** Formulate cross-entropy across $M = 4$ classes.
* **D. Formal Ablation Study Plan [NEW SUBSECTION]:**
  - Structure ablation matrix: filter combinations (32/64 vs. 64/128), kernel widths (3 vs. 5), pooling methods (Max vs. Average vs. Global Average), and comparison against Random Forest and CNN-LSTM baselines.

#### [MODIFY] [`3.1.3_Model_Quantization_and_Deployment.md`](file:///home/notsoeazy/Documents/Thesis/Manuscript_Drafts/Chapter%203/3.1.3_Model_Quantization_and_Deployment.md)
* Detail INT8 post-training quantization executed with TFLite Micro.
* Explicitly specify ESP32-S3 and Espressif's **`esp-nn`** vector library utilization, accelerating quantized 1D convolutions using Xtensa LX7 SIMD instructions.
* Update on-device execution profile: static SRAM Tensor Arena $<45\,\text{KB}$, inference latency $\le 6\text{--}10\,\text{ms}$, well within the $192\,\text{ms}$ stride deadline at $30\,\text{km/h}$ ($>90\%$ idle margin).

#### [MODIFY] [`3.1.4_Data_Telemetry_and_Storage.md`](file:///home/notsoeazy/Documents/Thesis/Manuscript_Drafts/Chapter%203/3.1.4_Data_Telemetry_and_Storage.md)
* Harmonize trigger logic with 4 classes and spatial window representation.
* Standardize JSON payload schema with 64-sample vertical spatial waveform array ($3.2\,\text{m}$ span at $5\,\text{cm}$ intervals).

#### [MODIFY] [`3.1.5_Web_GIS_Visualization.md`](file:///home/notsoeazy/Documents/Thesis/Manuscript_Drafts/Chapter%203/3.1.5_Web_GIS_Visualization.md)
* **Remove 2D Priority Matrix:** Completely delete Table 3.3 and all associated text.
* **De-emphasize DBSCAN:** Frame it strictly as an automated backend spatial clustering and deduplication query in PostGIS (`ST_ClusterDBSCAN(eps=10m, minpoints=3)`).
* **Dual-Mode Web Application Architecture:**
  - **Mode 1: Municipal Hazard Map:** Interactive OpenStreetMap/Leaflet dashboard displaying deduplicated, color-coded markers for the 4 classes with clickable 64-sample waveform inspector popups.
  - **Mode 2: Real-Time Drive Mode (Driver Proximity Alert Navigation):**
    - Uses browser Geolocation API (`watchPosition`) and device heading (`coords.heading`) to filter out hazards on opposite carriageways.
    - Dynamic look-ahead distance: $d_{\text{alert}} = v \cdot t_{\text{reaction}} + d_{\text{buffer}}$ ($50\text{--}80\,\text{m}$).
    - Visual banner + audio alert upon crossing buffer.
    - Slope-aware warning: queries stored road grade ($G = \tan\theta \times 100\%$). If $|G| \ge 4\%$ downhill, triggers early braking alert.

---

### Section 3.2 & Section 3.3: Hardware & Setup

#### [MODIFY] [`3.2_Physical_Setup.md`](file:///home/notsoeazy/Documents/Thesis/Manuscript_Drafts/Chapter%203/3.2_Physical_Setup.md)
* Synchronize with Chapter 2 decisions:
  - Dual ICM-20649 on front steering knuckles (unsprung mass).
  - Add formal subsection on $\text{I}^2\text{C}$ bus timing and long-cable shielding via PCA9615 active differential buffers over Cat5e.
  - Complete itemized electrical power budget calculation ($12\,\text{V} \rightarrow 5\,\text{V}$ buck converter $\rightarrow$ ESP32-S3, dual IMUs, GNSS, LTE modem; total power $\approx 5.53\,\text{W}$, vehicle alternator load $<5\%$).
  - Reframe 3D enclosure purely as rigid mechanical mounting and dust deflection (**zero waterproofing claims**).

#### [MODIFY] [`3.3_Bill_of_Materials_and_Project_Cost_Breakdown.md`](file:///home/notsoeazy/Documents/Thesis/Manuscript_Drafts/Chapter%203/3.3_Bill_of_Materials_and_Project_Cost_Breakdown.md)
* Verify Table 3.4 hardware component table (ESP32-S3, ICM-20649, PCA9615, NEO-M8N, 4G modem, wiring; total $\approx \text{PHP } 11,403$).
* Verify Table 3.5 survey fuel costs ($\approx \text{PHP } 2,550$) and Table 3.6 zero-cost software cloud tier (Supabase, HiveMQ Cloud, Vercel, Leaflet.js).

---

### Section 3.5: Testing and Evaluation

#### [MODIFY] [`3.5.1_Sensor_Calibration.md`](file:///home/notsoeazy/Documents/Thesis/Manuscript_Drafts/Chapter%203/3.5.1_Sensor_Calibration.md)
* **Relocation:** Move benchtop calibration procedures (accelerometer leveling, gyro bias nulling, cold-start GNSS lock) to **Chapter 2 Section 2.2** (Component 2: System Components / Calibration).
* Transform Section 3.5.1 into **Pre-Deployment Hardware Readiness and Diagnostics Verification** (in-situ bus continuity, $375\,\text{Hz}$ sample rate verification, and standstill baseline check).

#### [MODIFY] [`3.5.2_Ground_Truth_Field_Testing_on_Pre_Mapped_Routes.md`](file:///home/notsoeazy/Documents/Thesis/Manuscript_Drafts/Chapter%203/3.5.2_Ground_Truth_Field_Testing_on_Pre_Mapped_Routes.md)
* Update speed bands to the five $5\,\text{km/h}$ discrete bands:
  - Band 1: $5\text{--}10\,\text{km/h}$
  - Band 2: $11\text{--}15\,\text{km/h}$
  - Band 3: $16\text{--}20\,\text{km/h}$
  - Band 4: $21\text{--}25\,\text{km/h}$
  - Band 5: $26\text{--}30\,\text{km/h}$
* Replace arbitrary "5 passes" with **Stratified Multi-Pass Field Protocol**: 6 repeated passes per band across a surveyed $2.5\,\text{km}$ urban test loop ($30$ total passes), evaluating classification consistency and intra-band variance.
* Pre-mapped answer-key inventory: 4 locked classes (potholes, speed bumps, corrugated washboard sections, and smooth control sections).

#### [MODIFY] [`3.5.3_Quantitative_Performance_Metrics_and_Evaluation_Criteria.md`](file:///home/notsoeazy/Documents/Thesis/Manuscript_Drafts/Chapter%203/3.5.3_Quantitative_Performance_Metrics_and_Evaluation_Criteria.md)
* **Remove:** Spatial Localization (Haversine distance) and End-to-End cloud transmission latency.
* **Update Table 3.9 Target Benchmarks:**
  1. **Multi-Class Classification Accuracy:** Macro $F_1 \ge 0.88$ across 4 classes.
  2. **Binary Anomaly Detection (Safety Net):** Macro $F_1 \ge 0.94$.
  3. **Speed-Band Invariance:** Variance of Macro $F_1 \le 3.0\%$ across the five $5\,\text{km/h}$ speed bands.
  4. **On-Device Inference Latency:** Target benchmark $\le 10.0\,\text{ms}$ on ESP32-S3 Core 1 using hardware microsecond timer (`esp_timer_get_time()`). Justified by real-time stride deadline ($t_{\text{infer}} \ll 192\,\text{ms}$ at $30\,\text{km/h}$).
  5. **Driver Proximity Alert Trigger Latency:** $< 500\,\text{ms}$ upon crossing the dynamic geofence buffer in Web App Drive Mode.

---

## Verification Plan

### Automated Consistency & Citation Checks
* Run automated script to verify:
  1. Complete absence of legacy terms ("Road Crack", "Priority Matrix", "100 Hz polling", "0.64s window", "5-40 km/h").
  2. Exact alignment of mathematical notations ($\mathbf{X} \in \mathbb{R}^{64 \times 13}$, $375\,\text{Hz}$, $L = 3.2\,\text{m}$, $\Delta s = 5\,\text{cm}$).
  3. Zero broken citation markers against `Manuscript_Drafts/Unified_References.md`.

### Manual Inspection
* Review all equations (filters, distance integration, loss, metrics) for dimensional and mathematical correctness.
* Verify that Mermaid diagrams render without syntax errors.
