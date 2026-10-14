# Chapter 2 Review Notes — Review of Related Literature
**Source:** `Bin/Chapter 2.pdf`
**Purpose:** Researcher review and reference notes for title defense preparation

---

## Chapter Structure Overview
- **2.1 Theoretical Background** — 10 sub-topics covering all key concepts behind the system
- **2.2 Components Used** — Hardware summary table and individual component descriptions
- **2.3 Related Studies** — Four cited papers with comparisons to TrackSense

---

## 2.1 Theoretical Background

### 2.1.1 Road Surface Anomalies
Classification is governed by ASTM D6433 (Standard Practice for Roads and Parking Lots Pavement Condition Index Surveys), which defines road defects by their physical morphology, dimensional severity, and structural deterioration mechanisms. The system targets five operational classes:

| Class | Physical Description | Kinematic Signature |
| :--- | :--- | :--- |
| **Pothole** | Localized bowl-shaped cavity, 2–8 cm depth, formed by moisture infiltration and aggregate loss | Initial downward drop (negative az spike) → intense positive rebound shock at trailing lip |
| **Speed Bump** | Engineered convex asphalt elevation, 5–12 cm height, traffic calming | Gradual, smooth, symmetrical positive vertical displacement + pronounced forward chassis pitch tilt |
| **Road Crack / Joint** | Longitudinal or transverse fractures >1 cm aperture | Low-amplitude, high-frequency vertical acceleration burst of brief duration; negligible chassis pitch |
| **Uneven Pavement** | Continuous rutting, corrugations, settlement depressions, cobblestone | Sustained elevated vertical acceleration variance and RMS vibration energy across multiple windows |
| **Normal Road** | Undamaged, planar asphalt or concrete | Minimal dynamic excitation around the static 1g gravitational reference |

Key insight: Evaluating multi-axis acceleration AND angular pitch velocity simultaneously allows classification to distinguish benign road infrastructure from structural hazards.

---

### 2.1.2 Vehicle Suspension Dynamics (Why Unsprung Mass?)
The Two-Degree-of-Freedom (2-DOF) Quarter-Car Model divides the vehicle into:
- **Sprung mass** — chassis, body, passenger compartment
- **Unsprung mass** — wheels, tires, axles, brake assemblies

The suspension acts as a **mechanical low-pass filter**: sharp high-frequency road impacts are damped, phase-shifted, and attenuated before reaching the vehicle cabin.

**Why sensors are mounted on the unsprung mass (front wheel assemblies):**
- Captures unattenuated impact transients at the point of tire-road contact
- Bypasses the suspension's damping before energy dissipates into the chassis

**Why TWO sensors (left and right front wheels):**
- Enables **bilateral differential observability**
- Left-right comparison distinguishes:
  - **Unilateral impacts** (one wheel only) → localized pothole or edge crack
  - **Bilateral, synchronized excitations** (both wheels simultaneously) → full-width speed bumps, depressions, or transverse road joints

---

### 2.1.3 Six Degrees of Freedom (6-DOF)
IMU measures two vectors simultaneously:
- **Linear acceleration:** a(t) = [ax, ay, az]
- **Angular velocity:** w(t) = [wx, wy, wz]

| Axis | Measurement | What it captures |
| :--- | :--- | :--- |
| ax (longitudinal) | Linear acceleration X | Vehicle acceleration and braking |
| ay (lateral) | Linear acceleration Y | Vehicle turning and lateral maneuvers |
| az (vertical) | Linear acceleration Z | Road surface response — primary hazard signal |
| wx (roll rate) | Angular velocity X | Rotation on longitudinal axis |
| wy (pitch rate) | Angular velocity Y | Rotation on lateral axis |
| wz (yaw rate) | Angular velocity Z | Changes in vehicle directional heading |

Using only acceleration creates kinematic ambiguity — aggressive turns and hard braking can mimic road anomalies. All 6 DOF simultaneously provides complete rigid-body state observability.

---

### 2.1.4 Road Incline and Pitch Angle Estimation
When a vehicle travels on an inclined road, gravity tilts and projects into the IMU axes — this can be mistaken for vehicle acceleration or braking.

The system uses a **Complementary Filter** (fuses accelerometer + gyroscope) to estimate pitch angle (θ):
- Filter constant α = 0.98 at 100 Hz sampling
- Filters out high-frequency road shocks while tracking continuous slope

Road grade is computed as: **G = tan(θ) × 100%**

Per AASHTO geometric design standards, road grade directly affects stopping sight distance. Downhill slopes reduce braking efficiency and increase stopping distance. This is used in the dashboard's 2D priority matrix to elevate the severity of defects on steep downhill grades.

---

### 2.1.5 Digital Signal Conditioning and Filtering
Raw vertical acceleration contains three frequency regimes:

| Band | Frequency Range | What it Contains |
| :--- | :--- | :--- |
| Quasi-static gravitational band | 0–0.5 Hz | Constant 1g gravity, sustained terrain gradients, chassis pitch from braking/acceleration |
| Pavement anomaly band | 0.5–15 Hz | Road hazard impacts, suspension bounce and wheel-hop resonance — the TARGET band |
| Powertrain noise band | >15 Hz | Engine cylinder firing harmonics, drivetrain gear meshing, chassis acoustic resonance |

The signal conditioning pipeline applies a cascaded bandpass filter:
- **High-pass filter** (0.5 Hz cutoff): removes gravity and terrain gradient drift
- **Low-pass filter** (15 Hz cutoff): removes engine noise

Result: only the 0.5–15 Hz road anomaly band passes through to the classifier input.

---

### 2.1.6 Speed Dynamics and Signal Normalization
Vehicle speed affects vibration profiles: higher speed → shorter, sharper, higher-amplitude impact; lower speed → longer, broader, lower-amplitude waveform.

**How speed is measured:** GPS Doppler frequency shift (not positional differencing) — accuracy of **0.05 m/s (0.18 km/h)**.

**Why speed must be normalized:**
- Unscaled speed values would numerically dominate zero-centered acceleration features
- Linear min-max scaling maps velocity to range [0, 1]

**Standstill gate:** Low-speed gating (below ~5 km/h) prevents engine idling vibrations, door slams, and passenger movement from being recorded as road events.

---

### 2.1.7 Signal Segmentation and Windowing
Continuous sensor streams cannot be fed directly into classifiers — they must be segmented.

A **sliding window** is defined by:
- **N** — window length (number of samples per evaluation buffer)
- **S** — stride (step size the window advances)

**Trade-offs of window length:**
- Too short → misses complete defect excitation signature
- Too long → dilutes localized impact peaks, aggregates multiple events, introduces latency

**Why overlapping windows (S < N) are necessary:**
- Non-overlapping windows can split a transient hazard event across two buffer boundaries, causing classification failure
- Overlapping windows guarantee any event is fully captured in at least one window

**Empirical parameters used:** N = 64 samples, 50% stride → produces a [64 × 13] multi-channel tensor (12 IMU channels from dual front-wheel unsprung sensors + 1 normalized speed channel) — detailed in Section 3.1.1.

---

### 2.1.8 One-Dimensional Convolutional Neural Network (1D-CNN)
A 1D-CNN applies convolutional filters along the **temporal dimension** of a signal (not spatially like a 2D image CNN).

- Automatically extracts local patterns: acceleration peaks, impacts, oscillations — no manual feature engineering needed
- Architecture: convolutional layers → pooling → fully connected layers → classification output
- Ideal for multi-channel IMU time-series because it learns characteristic vibration patterns of each road class

---

### 2.1.9 Embedded TinyML and Model Quantization
**TinyML** = deployment of ML models on resource-constrained microcontrollers — processing happens at the edge device, no cloud inference needed.

**Model Quantization:**
- Converts float32 model parameters to int8 (8-bit integer) representation
- Reduces model size significantly (~75% reduction: 291 KB → ~73 KB)
- Uses TensorFlow Lite for Microcontrollers (TFLite Micro)
- Trade-off: slight accuracy reduction (~1–2%), but enables deployment on ESP32 with limited SRAM

---

### 2.1.10 Spatial Data Clustering and Web GIS Visualization
**Why clustering is needed:**
- Consumer GNSS has ~2–5 m positioning drift → repeated passes register different coordinates
- Without clustering, the map would show scattered noise dots instead of a clean defect location

**DBSCAN (Density-Based Spatial Clustering of Applications with Noise):**
- Groups coordinates within a neighborhood radius (ε) that have a minimum number of nearby points (MinPts)
- Points outside clusters = noise (transient false alarms) → discarded
- Unlike k-means: no prior knowledge of cluster count needed; handles non-spherical shapes (road corridor geometry)
- Each validated cluster → a single centroid = the verified hazard location

**Composite Severity Scoring:**
- Raw vibration intensity alone doesn't capture situational risk
- Weighting severity by road incline (from 2.1.4) elevates defects on steep downhill grades
- Combined score → 2D priority matrix → color-coded pins on the Web GIS dashboard

---

## 2.2 Components Used

### Hardware Summary Table

| Component | Model | Key Specs | Purpose |
| :--- | :--- | :--- | :--- |
| Microcontroller | ESP32-WROOM-32 | Dual-core Xtensa LX6 @ 240 MHz, 520KB SRAM, Wi-Fi + Bluetooth | Central processor — runs DSP filtering, 1D-CNN TinyML inference |
| IMU | TDK InvenSense ICM-20948 | 6-DOF (3-axis accel + 3-axis gyro); ±16g, ±2000°/s; I2C @ 400kHz | Captures road surface vibration at front wheel assemblies |
| GNSS Module | u-blox NEO-M8N | 72-channel, multi-constellation (GPS+GLONASS+BeiDou+Galileo); 2.5m CEP; 0.05 m/s Doppler speed | Provides GPS coordinates and vehicle speed |
| Wireless Modem | 4G LTE USB Wi-Fi Modem | Active SIM card; 4G LTE connectivity | ESP32 connects to this hotspot; modem handles cellular uplink to cloud |
| Power Supply | Car charger (12V → 5V DC-DC buck converter) | Two 5V USB outputs | Powers ESP32 and modem from vehicle 12V aux socket |
| Enclosure | Custom 3D-printed (PETG or PLA) | Integrated mounting standoffs; access ports for USB and antenna | Protects electronics from moisture, debris, and physical impact |

### ICM-20948 Key Configuration Details
- Configured as **6-DOF only** — magnetometer powered down (avoids automotive chassis magnetic interference)
- Accelerometer range: **±16g** (captures high-amplitude pothole and expansion joint shocks without saturation)
- Gyroscope range: **±2000°/s** (accommodates abrupt chassis pitch and roll during severe bump traversal)
- I2C Fast-Mode at **400 kHz**

### NEO-M8N Key Details
- Concurrent multi-constellation tracking → better signal in urban environments (buildings, trees)
- Horizontal accuracy: **2.5 m CEP**
- Speed accuracy: **0.05 m/s** (Doppler-derived, not positional differencing)
- NMEA-0183 protocol sentences parsed:
  - `$GPRMC` — UTC timestamp, latitude, longitude, ground speed
  - `$GPGGA` — signal quality, satellite count, HDOP (Horizontal Dilution of Precision)

---

## 2.3 Related Studies

### 2.3.1 — Daud et al. (2023): Edge Computing-Enabled Road Condition Monitoring

**Problem they were solving:**
High financial costs of specialized inspection vehicles and excessive cellular bandwidth from streaming raw kinematic data to cloud servers.

**Methodology:**
- Hardware: ESP32 (LilyGO T-SIM7000G board) + MEMS IMU + GPS receiver
- Sensor mounted on **unsprung mass of the rear axle** (bypasses suspension filtering)
- Sampling rate: **365 Hz** vertical acceleration (az)
- Trained and compared three ML models embedded in C++ firmware on the ESP32: **Random Forest, LightGBM, and XGBoost**
- All three models compute **International Roughness Index (IRI)** per 0.1-mile road segment in real time
- No raw data streaming — only computed IRI values transmitted
- Validated on two real corridors: **I-70EB** (urban asphalt) and **South Providence** (mixed pavement)

**Technology used:**
- ESP32 microcontroller (LilyGO T-SIM7000G)
- MEMS IMU (single sensor, rear axle)
- GPS (for spatial coordinates and Doppler speed)
- Embedded ML regression — Random Forest, LightGBM, XGBoost (best: XGBoost)

**Results:**
- XGBoost IRI regression: **RMSE = 16.89 in/mi**, **MAPE = 20.3%**
- Ride-quality classification accuracy: **96.76%** on I-70EB (standard urban asphalt)
- Ride-quality classification accuracy: **63.15%** on South Providence (heterogeneous mixed roads)
- Validated against ground-truth from a certified commercial road inspection vehicle
- Note: The large gap between the two corridors indicates performance is sensitive to road surface type

**Limitations they acknowledged:**
- IRI is a scalar aggregate metric — cannot identify, localize, or differentiate discrete defects (potholes, cracks, speed bumps) individually
- Regression framework did not decouple road gradient tilt
- No speed normalization in the inference model

**Difference from TrackSense:**
| Aspect | Daud et al. | TrackSense |
| :--- | :--- | :--- |
| Output | Scalar roughness index (IRI) per segment | 5-class discrete hazard identification per event |
| Classifier type | Linear regression | 8-bit quantized 1D-CNN (TinyML) |
| Speed handling | Not integrated into model | Normalized GPS Doppler speed as model input feature |
| Slope/gradient | Not decoupled | Complementary Filter pitch estimation + used in severity scoring |
| Sensor count | 1 IMU (rear axle) | 2 IMUs (left and right front wheel assemblies) |
| Cloud output | IRI roughness map | Spatial DBSCAN clusters + Web GIS hazard dashboard |

---

### 2.3.2 — Arce-Saenz et al. (2026): Real-Time Edge Computing for Road Surface Classification Using Multi-IMU Data and Hybrid CNN-LSTM

**Problem they were solving:**
Transitioning deep learning road surface classification from offline desktop research to real-time embedded automotive execution.

**Methodology:**
- Hardware: **dSPACE MicroAutoBox III** (industrial automotive embedded PC running **ROS 2**) + multi-sensor array of tri-axial IMUs across vehicle suspension components
- Each IMU captures **18 inertial features**: 3-axis linear acceleration + 3-axis angular velocity (× multiple sensors)
- Hardware-in-the-loop (HIL) edge computing framework via automotive-grade bus architecture
- 5 road surface classes: smooth asphalt, uneven road, cobblestone, potholes, speed bumps
- Deep learning model: **Hybrid 1D-CNN + LSTM** — CNN for spatial-temporal feature extraction, LSTM for temporal sequence dependencies
- Model converted to **ONNX (Open Neural Network Exchange)** runtime format for embedded deployment
- Required preprocessing: mean subtraction and variance scaling for sensor normalization

**Technology used:**
- dSPACE MicroAutoBox III (industrial automotive embedded PC — costs several thousand dollars)
- Multiple tri-axial IMUs across vehicle suspension
- Hybrid CNN-LSTM deep learning model
- **ONNX runtime** for model optimization and embedded deployment
- **ROS 2** middleware framework
- GPS for geolocated road condition map output

**Results:**
- Inference latency: **4.05 ms** on the dSPACE processor (vs. 33.8 ms on desktop Python — **88% reduction**)
- Required latency threshold for 86 Hz sensor rate: **11.6 ms** — system achieved this comfortably
- Weighted-average F1-score: **0.8751** across all 5 road surface classes *(cited from the Chapter 2 PDF; specific numeric breakdown across individual classes was not publicly recoverable from the paper abstract alone)*
- Confirmed that convolutional architectures effectively isolate transient road anomaly signatures in real-time embedded execution

**Limitations:**
- dSPACE MicroAutoBox III costs several thousand dollars and draws significant power — not scalable for public fleet or municipal deployment
- Operated under controlled speed conditions; no explicit integration of real-time vehicle velocity or road incline into the classification tensor
- Robust preprocessing (mean subtraction, variance scaling) required — sensitive to vehicle configuration differences

**Difference from TrackSense:**
| Aspect | Arce-Saenz et al. | TrackSense |
| :--- | :--- | :--- |
| Hardware | Industrial dSPACE MicroAutoBox III (expensive, high-power) | ESP32 microcontroller (ultra-low-cost, low-power) |
| Model | Hybrid CNN-LSTM | 8-bit quantized 1D-CNN (TinyML) |
| Speed feature | Not integrated | Normalized GPS Doppler speed injected into input tensor |
| Slope/grade | Not integrated | Complementary Filter pitch estimation used in severity scoring |
| Cloud/GIS layer | None | Spatial DBSCAN + Web GIS dashboard |
| Scalability | Not deployable at scale (cost/power) | Designed for scalable municipal fleet deployment |

---

### 2.3.3 — Carlos et al. (2018): Evaluation of Detection Approaches for Road Anomalies Based on Accelerometer Readings (RoADS)

**Problem they were solving:**
There was **no fair, standardized benchmark** for comparing existing road anomaly detection methods. Each prior study used its own private data, making it impossible to objectively determine which approach was superior — "Addressing Who's Who."

**Methodology:**
- Built **"Pothole Lab"** — a configurable platform to generate controlled road anomaly datasets
- Assembled a dataset of **30 road segments** with documented potholes, speed bumps, and baseline pavement, captured via smartphone accelerometers
- Evaluated multiple existing threshold-based heuristic detectors from prior literature under a unified framework
- Found that **STDEV(Z)** (standard deviation of Z-axis vertical acceleration, from Mednis et al.) was the single best-performing individual heuristic
- Proposed two new methods:
  1. A **majority-vote ensemble** of all evaluated heuristics
  2. An **SVM classifier** using a fused feature vector derived from all heuristic outputs
- The SVM with fused features achieved the highest overall F1 scores
- Note: The majority-vote ensemble did **NOT** outperform STDEV(Z) alone — weaker heuristics degraded the ensemble

**Technology used:**
- Tri-axial accelerometer (standard smartphone sensors)
- "Pothole Lab" evaluation platform (publicly released on GitHub: SVMZ)
- Feature extraction: time-domain statistical metrics, FFT spectral descriptors, DWT multi-resolution decompositions
- Classifiers: **SVM** (fused features — best), plus Random Forest and Decision Tree comparisons
- 30-road public dataset

**Results:**
- **SVM with fused features** achieved the highest F1 scores across all experimental scenarios — outperforming all individual heuristics and the ensemble
- **STDEV(Z)** was the strongest standalone heuristic
- Majority-vote ensemble underperformed STDEV(Z) alone
- Heuristic thresholding degraded severely when vehicle speed or road grade deviated from calibration conditions
- *(Specific F1 values are in the paywalled paper and were not independently confirmed from public sources)*

**Limitations:**
- Treated speed and slope as noise artifacts to filter out, not as useful model inputs
- Accelerometer-only — no gyroscope, no GPS speed integration
- Offline classification only — no embedded deployment or real-time system
- No end-to-end pipeline with telemetry or spatial visualization

**Difference from TrackSense:**
| Aspect | Carlos et al. | TrackSense |
| :--- | :--- | :--- |
| Speed/slope handling | Treated as noise → filtered via wavelet decomposition | Treated as informative features → injected into model input tensor |
| Best classifier | SVM on hand-crafted statistical features (offline) | 1D-CNN learning features automatically (real-time on ESP32) |
| Sensor | In-cabin smartphone accelerometer (3-axis only) | Unsprung mass IMUs — 6-DOF, both front wheels |
| Deployment | Offline desktop research | Real-time embedded TinyML on ESP32 |
| Output | Classification labels only | Classified events + GPS coordinates + DBSCAN + Web GIS dashboard |

---

### 2.3.4 — Al-Sabbagh et al. (2023): Spatial Clustering and Verification of Crowdsensed Road Anomalies

> ⚠️ **Verification Note:** Independent web searches could not conclusively confirm the specific DOI (10.1109/ACCESS.2023.3273180) from public sources. The paper's existence in IEEE Access is plausible but not definitively confirmed via automated search. The methodology, parameters, and results described below are sourced directly from the Chapter 2 PDF of this thesis — researchers should verify this citation directly on IEEE Xplore before the defense.

**Problem they were solving:**
Spatial noise, duplicate reporting, and false-alarm vulnerabilities in crowdsourced vehicular road monitoring — caused by consumer GNSS positioning drift (2–5 m CEP) and transient vehicle maneuvers triggering single-pass false positives.

**Methodology:**
- Developed a centralized spatial aggregation and verification framework
- Applied **DBSCAN** using geographic distance metrics
- Parameters: spatial neighborhood radius **ε = 10–15 m**, minimum point threshold **MinPts ≥ 3**
- Groups multi-pass GPS coordinates from different vehicle traversals into unified defect clusters
- Isolated single-pass detections = outlier noise → discarded
- Cluster centroid = verified hazard location

**Technology used:**
- Crowdsourced mobile edge detection nodes (multiple vehicles)
- DBSCAN spatial clustering algorithm
- Machine learning for anomaly verification

**Results:**
- Raw single-vehicle edge detection: **20–30% false-positive rate**
- After multi-pass DBSCAN spatial consensus: false-positive rate reduced to **<2%**
- Confirmed anomaly localization and verification accuracy **>98%**

**Limitations:**
- Treated spatial clustering strictly as offline post-processing (not integrated into a real-time operational system)
- Produced flat geographic clusters — no physical severity metrics, no road grade risk context
- No end-to-end municipal operational integration (no dashboard, no maintenance workflow)

**Difference from TrackSense:**
| Aspect | Al-Sabbagh et al. | TrackSense |
| :--- | :--- | :--- |
| Clustering use | Offline post-processing deduplication only | Real-time cloud-side PostGIS DBSCAN deduplication |
| Severity scoring | None — flat geographic clusters | 2D priority matrix: peak acceleration (ASTM D6433) × road grade (AASHTO) |
| Dashboard | None | Interactive Web GIS with color-coded priority pins and density heatmaps |
| Operational Decision Support | None | Spatial hazard prioritization and 64-sample vibration shockwave inspection |

---

## Synthesis: Research Gap Addressed by TrackSense

Based on all four related studies, the following gaps collectively justify TrackSense:

| Research Gap | Study That Reveals It |
| :--- | :--- |
| Existing edge systems estimate aggregate roughness (IRI), not discrete hazard classification | Daud et al. (2023) |
| High-performance embedded classifiers exist but use expensive, non-scalable industrial hardware | Arce-Saenz et al. (2026) |
| Speed and road grade are known confounders but are treated as noise, not as model features | Carlos et al. (2018) |
| Spatial clustering is proven effective but used only offline without severity scoring or dashboard integration | Al-Sabbagh et al. (2023) |

TrackSense's contribution: a **low-cost, scalable, end-to-end system** that classifies five discrete road hazard classes in real-time using TinyML on an ESP32, fuses speed and slope as model features, and integrates cloud-side DBSCAN deduplication with a composite severity-weighted Web GIS dashboard.

---

## Key Terms for Defense (Chapter 2 Specific)

| Term | What it Means |
| :--- | :--- |
| **Quarter-Car Model (2-DOF)** | Mechanical model of a vehicle dividing it into sprung mass (body) and unsprung mass (wheel/axle) |
| **Unsprung Mass** | Part of vehicle not supported by suspension — wheels, tires, axles, brakes; where the IMUs are mounted |
| **Bilateral Differential Observability** | Using two sensors (left and right wheel) to detect whether a road event is unilateral (pothole) or bilateral (speed bump) |
| **Complementary Filter** | Sensor fusion algorithm combining accelerometer (absolute tilt reference) with gyroscope (high-rate angular velocity) to estimate pitch angle |
| **DBSCAN** | Density-Based Spatial Clustering of Applications with Noise — groups geographically nearby GPS points into clusters without needing to know the number of clusters in advance |
| **IRI (International Roughness Index)** | Standard scalar metric for overall road roughness — does not identify individual defect types |
| **dSPACE MicroAutoBox III** | Industrial automotive embedded PC used by Arce-Saenz et al. — high performance but expensive, not scalable for public fleet use |
| **NMEA-0183** | Standard protocol for GNSS/GPS data output sentences (e.g., $GPRMC, $GPGGA) |
| **Doppler-derived speed** | GPS speed calculated from satellite carrier frequency shift — more accurate than differentiating GPS coordinates |

---

## Anticipated Panel Questions — Chapter 2

### On Theoretical Background

**Q: Why did you choose a 1D-CNN specifically? Why not a 2D-CNN, LSTM, Random Forest, or SVM?**
A 1D-CNN operates along the temporal dimension of the signal, which directly matches the nature of the IMU data — time-series acceleration and angular velocity. It automatically learns local temporal patterns (impact peaks, oscillations) without manual feature engineering, which is an advantage over SVM or Random Forest that require hand-crafted features. A 2D-CNN processes spatial 2D data (like images) and doesn't apply naturally to 1D time-series. LSTM models sequential temporal dependencies well, but require more memory and computational resources than 1D-CNNs, making them harder to deploy on an ESP32. Arce-Saenz et al.'s hybrid CNN-LSTM model validated the effectiveness of the convolutional approach but required a costly industrial processor — the 1D-CNN alone is a more efficient fit for the ESP32 TinyML constraint.

**Q: Why mount sensors on the front wheel unsprung mass? Why not the rear wheels?**
The front wheels encounter road anomalies first during forward transit. Placing sensors at the front provides earlier detection before the rear wheels reach the same defect. Additionally, the front wheel assemblies typically include steering geometry (steering knuckle, lower control arm) that offers suitable rigid mounting surfaces. The bilateral configuration on both left and right front wheels provides differential observability to distinguish localized (one-wheel) from full-width (two-wheel) road events.

**Q: The DBSCAN parameters you use (ε = 10 m, MinPts = 3) — how did you determine these values? Are they arbitrary?**
These parameters are derived from and validated by Al-Sabbagh et al. (2023), who empirically tested ε values of 10–15 m on real municipal road testbeds. The 10 m radius accommodates a standard lane width (~3.5 m) plus typical GNSS CEP drift (2–5 m) across multiple passes. MinPts = 3 ensures that at least three independent detection events confirm a hazard, filtering out transient single-pass false alarms. The chapter explicitly cites Al-Sabbagh et al. as the justification for these parameters.

**Q: You say the complementary filter uses α = 0.98. How was this value chosen?**
The α value of 0.98 is a standard value in complementary filter implementations for vehicle dynamics applications. It establishes a time constant that is long enough to track slow-changing terrain slope (governed by the accelerometer component) while filtering out rapid, transient road shock events (governed by the gyroscope component). The derivation and selection of α follows established complementary filter theory (cited from Mahony et al., 2008) in the references.

**Q: Your signal filtering bandpass is 0.5–15 Hz. What if a real pothole impact has frequency content above 15 Hz?**
The bandpass range of 0.5–15 Hz is based on established vehicle suspension dynamics theory and the known resonance modes of the quarter-car model. The suspension chassis bounce mode occurs between 1–3 Hz, and the wheel-hop mode between 10–15 Hz — these are the modes excited by road surface distresses. Energy above 15 Hz is primarily powertrain noise (engine firing harmonics, drivetrain gear meshing) that is not informative for hazard classification. This frequency boundary is supported by Harikrishnan and Gopi (2017) and Celaya-Padilla et al. (2023), cited as references [7] and [8] in the chapter.

---

### On the Components

**Q: Why use two ICM-20948 sensors instead of one? Wouldn't one sensor be sufficient?**
One sensor can detect road events, but cannot distinguish whether the event is unilateral (only one wheel hits a pothole) or bilateral (both wheels hit a full-width speed bump or depression simultaneously). The bilateral configuration introduces differential observability — by comparing the left and right sensor responses, the system gains additional classification information about the spatial extent of the road anomaly. This is a design decision supported by the vehicle dynamics theory in Section 2.1.2.

**Q: The GPS has a horizontal accuracy of only 2.5 m CEP. Isn't that too imprecise for hazard mapping?**
The 2.5 m horizontal accuracy is the single-pass positioning uncertainty. The DBSCAN clustering addresses this by computing a centroid across multiple passes — averaging out the random positioning noise. Al-Sabbagh et al. (2023) validated that with ε = 10 m and MinPts = 3, the resulting cluster centroid achieves localization accuracy exceeding 98% against physical ground-truth reference coordinates, which corresponds to a mean error well within a standard traffic lane width.

**Q: Why specifically use a 4G LTE USB Wi-Fi modem rather than direct cellular (like the SIM7600 used by Daud et al.)?**
The 4G LTE USB modem creates a local Wi-Fi hotspot inside the vehicle. The ESP32 connects to this hotspot as a Wi-Fi client — which is simpler and more flexible than integrating a cellular modem directly into the firmware stack. This approach decouples the cellular connectivity hardware from the ESP32 firmware, allowing the ESP32 to use its native Wi-Fi stack (which is well-supported and stable) rather than implementing custom AT command modem interfaces.

---

### On the Related Literature Comparison

**Q: Daud et al. already validated that the ESP32 can do real-time road monitoring. What does your study add?**
Daud et al. demonstrated that the ESP32 can compute aggregate roughness metrics (IRI) — a continuous scalar. TrackSense advances this by implementing discrete multi-class hazard classification (five specific road surface classes) using a deep learning 1D-CNN rather than regression. It also adds speed normalization, pitch-angle estimation, and a full cloud-side pipeline with DBSCAN and a Web GIS dashboard — none of which were present in Daud et al.'s architecture.

**Q: Arce-Saenz et al. already achieved 0.8751 F1-score with a CNN-LSTM on embedded hardware. Why replicate similar work on the ESP32?**
Arce-Saenz et al. used a dSPACE MicroAutoBox III that costs several thousand dollars — not deployable across public municipal fleets at scale. TrackSense investigates whether comparable classification fidelity can be achieved on an ESP32, which costs under \$10. Additionally, their system had no GPS speed integration in the tensor and no cloud-side spatial aggregation or municipal dashboard. The study directly targets the cost-accessibility gap that their architecture leaves open.

**Q: Carlos et al. already showed that ML classifiers outperform thresholding for speed/slope conditions. What new methodology does your study contribute beyond theirs?**
Carlos et al. treated speed and slope as noise to be removed — their pipeline used wavelet decomposition to isolate and discard these confounders before classification. TrackSense makes a fundamental methodological shift: instead of removing speed and slope, these are treated as informative physical features. Normalized GPS Doppler speed is injected directly into the [64 × 7] input tensor, and pitch-estimated road grade is used in the composite severity scoring. The 1D-CNN learns speed-conditioned and slope-aware classification boundaries, rather than trying to operate on speed/slope-stripped signals.

**Q: Al-Sabbagh et al. already proved DBSCAN works for spatial deduplication. What does your spatial component add?**
Al-Sabbagh et al. used DBSCAN strictly for offline coordinate deduplication, producing flat geographic clusters with no severity metrics, no topological risk context, and no end-to-end operational system. TrackSense integrates the same DBSCAN logic in a live cloud backend (PostGIS) and couples the cluster output with a 2D priority matrix (combining peak vibration acceleration from ASTM D6433 and road grade from AASHTO standards) to produce operationally ranked hazard markers. These are then visualized on an interactive Web GIS dashboard with maintenance lifecycle tracking — which is absent from Al-Sabbagh et al.'s work.
