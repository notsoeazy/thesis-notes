# Chapter 3 Review Notes — Methodology
**Source:** `Bin/Chapter 3.pdf` & Updated Chapter Drafts
**Purpose:** Researcher review and reference notes for title defense preparation

---

## Chapter 3 Overview
Chapter 3 presents the engineering methodology used to achieve each of the study's five specific objectives. It is organized into five major sections:
1. **3.1 System's Model** — The 5-phase end-to-end cyber-physical architecture
2. **3.2 Physical Setup** — Unsprung mounting, axis orientation, and 3D enclosure design
3. **3.3 Bill of Materials (BOM)** — Hardware, field operational expenses, and zero-cost cloud tier breakdown
4. **3.4 Development Schedule & Gantt Chart** — 27-week work breakdown structure (Oct 2026 – Apr 2027)
5. **3.5 Testing & Evaluation** — Benchtop calibration, 20-run controlled field loop validation, and 5 quantitative benchmark targets

---

## 3.1 System's Model

The system model operates across five sequential engineering phases:
1. **Data Acquisition and Signal Conditioning** (100 Hz dual IMU polling, 0.5–15 Hz bandpass, ZOH velocity sync, and $[64 \times 13]$ tensor sliding windowing)
2. **Machine Learning Model Training** (GPU-accelerated offline 1D-CNN training, categorical cross-entropy, inverse frequency weighting)
3. **Model Quantization and Edge Deployment** (INT8 post-training quantization, TFLite Micro, static 30 KB Tensor Arena on ESP32 Core 1)
4. **Wireless Data Telemetry and Cloud Storage** (Event-driven MQTT trigger, JSON payload with 64-sample vertical waveform snapshot, Supabase PostGIS)
5. **Spatial Analytics and Web GIS Visualization** (PostGIS DBSCAN spatial deduplication, 2D Municipal Priority Matrix, React.js + Leaflet dashboard)

```
[ Dual Unsprung IMUs (0x68/0x69) + NEO-M8N GNSS ]
                       │
       (100 Hz I2C Polling & Fast UART)
                       ▼
 [ ESP32 Core 1: 0.5–15 Hz DSP Filter + Standstill Gate ]
                       │
        (ZOH Velocity Sync & Sliding Window)
                       ▼
         [ Unified [64 × 13] Tensor Matrix ]
                       │
          (TFLite Micro INT8 1D-CNN)
                       ▼
      [ Inference: Confidence >= 0.75 & Speed >= 5 km/h ]
                       │
        (Wi-Fi Uplink via MQTT QoS 1)
                       ▼
           [ Cloud MQTT Broker (HiveMQ) ]
                       │
                       ▼
     [ Cloud Spatial Database (Supabase PostGIS) ]
                       │
          (DBSCAN Deduplication: eps=10m, MinPts=3)
                       ▼
       [ 2D Priority Matrix (ASTM Severity × AASHTO Grade) ]
                       │
                       ▼
    [ Interactive Web GIS Dashboard (React + Leaflet) ]
```

---

## 3.1.1 Data Acquisition and Signal Preprocessing

### A. Dual IMU Telemetry & Unsprung Sampling
- **Hardware Interface:** Two TDK InvenSense ICM-20948 6-DOF IMUs connected via Fast-Mode $\text{I}^2\text{C}$ ($400\,\text{kHz}$) on separate bus addresses:
  - **Left Front Wheel:** Address `0x68`
  - **Right Front Wheel:** Address `0x69`
- **Sampling Frequency:** Deterministic $100\,\text{Hz}$ ($\Delta t = 10\,\text{ms}$) hardware interrupt timer.
- **Acquired Channels (12 Inertial Features):**
  - Left: $\{a_{x,L}, a_{y,L}, a_{z,L}, \omega_{x,L}, \omega_{y,L}, \omega_{z,L}\}$
  - Right: $\{a_{x,R}, a_{y,R}, a_{z,R}, \omega_{x,R}, \omega_{y,R}, \omega_{z,R}\}$
- **Physical Rationale:** Directly instrumenting the unsprung mass (knuckles/control arms) bypasses suspension dampers, capturing unattenuated wheel impacts. Comparing synchronous kinematic responses provides **bilateral differential observability** (distinguishing single-wheel potholes from axle-wide speed bumps).

### B. GNSS Doppler Velocity & Standstill Gate
- **Module:** u-blox NEO-M8N GNSS (72-channel, concurrent GPS/GLONASS tracking at 5–10 Hz via UART at 38,400 bps).
- **Speed Extraction:** Reads ground speed directly from satellite carrier frequency Doppler shifts in the NMEA `$GPRMC` sentence ($0.05\,\text{m/s}$ accuracy), avoiding coordinate differencing jitter.
- **Standstill Gate ($<3\,\text{km/h}$):** When the vehicle slows below $3\,\text{km/h}$ or stops, data ingestion temporarily pauses. This suppresses engine idling, door closures, passenger movement, and traffic stops from contaminating training data.
- **Operational Speed Range:** $5\text{ to }40\,\text{km/h}$ urban driving envelope.

### C. In-Vehicle Ground-Truth Data Collection Protocol
- **Survey Setup:** Two-person protocol. A designated driver maneuvers the vehicle naturally in traffic; a passenger uses in-cabin logging software to manually tag detected anomalies (`Pothole`, `Speed Bump`, `Road Crack`, `Uneven Pavement`).
- **Precedence Rule for Overlapping Defects:**
  $$\text{Pothole} \succ \text{Speed Bump} \succ \text{Road Crack} \succ \text{Uneven Road} \succ \text{Normal Road}$$
  *(Ensures the most critical structural hazard takes precedence if multiple defects coincide).*
- **Target Dataset Quota (30–50 km Survey):**
  - Potholes: 400–500 events ($1{,}200\text{--}1{,}500$ windows)
  - Speed Bumps: 300–400 events ($900\text{--}1{,}200$ windows)
  - Road Cracks/Joints: 300–400 events ($800\text{--}1{,}000$ windows)
  - Uneven Pavement: 300 segments ($900\text{--}1{,}200$ windows)
  - Normal Road: $>1{,}500$ segments ($2{,}000\text{--}2{,}500$ windows)
  - **Total Dataset:** $>2{,}800$ physical events yielding **$5{,}800\text{ to }7{,}400$ sliding windows**.

### D. Digital Signal Conditioning
Raw signals pass through a discrete recursive two-stage digital bandpass filter running every $10\,\text{ms}$ on both IMUs:
1. **High-Pass Filter ($f_c = 0.5\,\text{Hz}$):** Decouples static $1g$ gravitational bias and gradual road grade drift, centering the resting baseline at $0.0g$:
   $$y_{\text{HPF}}[k] = \alpha \cdot \left(y_{\text{HPF}}[k-1] + x_{\text{raw}}[k] - x_{\text{raw}}[k-1]\right), \quad \alpha = \frac{1}{1 + 2\pi f_c \Delta t}$$
2. **Low-Pass Filter ($f_c = 15.0\,\text{Hz}$):** Attenuates mechanical engine chatter ($20\text{--}50\,\text{Hz}$) and acoustic vibrations beyond the suspension resonance regime:
   $$y_{\text{LPF}}[k] = \beta \cdot y_{\text{HPF}}[k] + (1 - \beta) \cdot y_{\text{LPF}}[k-1], \quad \beta = \frac{2\pi f_c \Delta t}{1 + 2\pi f_c \Delta t}$$
*Result: Isolates the $0.5\text{ to }15.0\,\text{Hz}$ vehicle suspension and road impact band.*

### E. Multi-Rate Synchronization & Unified Tensor Formulation
- **Zero-Order Hold (ZOH) Latch:** Synchronizes the slower GNSS Doppler speed ($5\text{--}10\,\text{Hz}$) to the $100\,\text{Hz}$ IMU polling by latching the latest velocity until a new satellite sentence arrives.
- **Velocity Normalization:**
  $$\hat{v}[k] = \frac{v_{\text{gps}}[k]}{v_{\max}} \quad (\text{with } v_{\max} = 40\,\text{km/h}, \quad \hat{v} \in [0, 1])$$
- **Sliding Window:** Window size $N = 64$ samples ($0.64\,\text{s}$ at $100\,\text{Hz}$), $50\%$ stride ($S = 32$ samples = $0.32\,\text{s}$). Overlap prevents boundary truncation of sharp impact transients.
- **Unified 2D Tensor Matrix $\mathbf{X} \in \mathbb{R}^{64 \times 13}$:**
  $$\mathbf{X} = \begin{bmatrix} 
  a_{x,L}[1] & a_{y,L}[1] & a_{z,L}[1] & \omega_{x,L}[1] & \omega_{y,L}[1] & \omega_{z,L}[1] & a_{x,R}[1] & a_{y,R}[1] & a_{z,R}[1] & \omega_{x,R}[1] & \omega_{y,R}[1] & \omega_{z,R}[1] & \hat{v}[1] \\
  \vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \vdots \\
  a_{x,L}[64] & a_{y,L}[64] & a_{z,L}[64] & \omega_{x,L}[64] & \omega_{y,L}[64] & \omega_{z,L}[64] & a_{x,R}[64] & a_{y,R}[64] & a_{z,R}[64] & \omega_{x,R}[64] & \omega_{y,R}[64] & \omega_{z,R}[64] & \hat{v}[64]
  \end{bmatrix}$$
  *Contains 12 bilateral IMU channels + 1 normalized speed channel across 64 time steps.*

---

## 3.1.2 Machine Learning Model Training

### A. 1D-CNN Topology and Layer Distribution
The network uses 1D temporal convolutions to extract local impact shockwaves across channels without manual feature extraction:

| Layer | Type | Kernel / Units | Output Shape | Activation | Parameters | Function |
|:---:|:---|:---:|:---:|:---:|:---:|:---|
| 0 | Input | — | `(None, 64, 13)` | — | 0 | Ingests unified tensor |
| 1 | Conv1D | $k_w = 3$, 32 filters | `(None, 64, 32)` | ReLU | **1,280** | Temporal feature extraction across 13 channels |
| 2 | MaxPool1D | Pool size = 2 | `(None, 32, 32)` | — | 0 | Downsamples temporal length ($64 \to 32$) |
| 3 | Conv1D | $k_w = 3$, 64 filters | `(None, 32, 64)` | ReLU | **6,208** | Higher-level spatial-temporal shock aggregation |
| 4 | MaxPool1D | Pool size = 2 | `(None, 16, 64)` | — | 0 | Downsamples temporal length ($32 \to 16$) |
| 5 | Dropout | $p = 0.25$ | `(None, 16, 64)` | — | 0 | Prevents hidden unit co-adaptation |
| 6 | Flatten | — | `(None, 1024)` | — | 0 | Unrolls $[16 \times 64]$ feature map |
| 7 | Dense | 64 units | `(None, 64)` | ReLU | **65,600** | Non-linear classification embedding |
| 8 | Dropout | $p = 0.25$ | `(None, 64)` | — | 0 | Regularization before output head |
| 9 | Dense | 5 units | `(None, 5)` | Softmax | **325** | Posterior class probability distribution |
| **Total** | — | — | — | — | **73,413** | **Unquantized: ~293.7 KB \| INT8: ~73.4 KB** |

### B. Training Setup, Loss & Optimization
- **Loss Function:** Categorical Cross-Entropy with **Inverse Class Frequency Weighting**:
  $$w_m = \frac{N_{\text{total}}}{M \cdot N_m}$$
  *(Penalizes misclassifications on minority hazard classes like Potholes and Speed Bumps higher than the dominant Normal Road class).*
- **Data Augmentation:** $\pm 5\%$ sensor jitter injection to simulate variations in suspension stiffness, passenger payload, and tire pressure.
- **Optimizer:** Adam ($\alpha = 0.001$, $\beta_1 = 0.9$, $\beta_2 = 0.999$, $\epsilon = 10^{-7}$, batch size $B = 32$, max 50 epochs).
- **Callbacks:** Early Stopping (patience = 8 epochs on validation loss) and ReduceLROnPlateau (factor = 0.5, patience = 4 epochs, min $\text{lr} = 10^{-5}$).
- **Validation Quality Gate:** 5-fold stratified cross-validation on 80% training split. The unquantized float32 model must achieve **Macro $F_1 \ge 0.90$** on the 20% holdout test partition with no single class below $0.80$ before conversion.

---

## 3.1.3 Model Quantization & Embedded Edge Deployment

### A. Post-Training Quantization (PTQ)
- Uses TensorFlow Lite Converter with a 200-window calibration dataset for uniform affine integer quantization:
  $$q = \text{round}\left(\frac{r}{S}\right) + Z \quad (q \in [-128, 127])$$
- **Footprint Reduction:** Drops memory size by $75.0\%$ from $\sim 293.7\,\text{KB}$ (float32) to **$\sim 73.4\,\text{KB}$ (INT8)**, fitting comfortably into the ESP32's internal memory without external PSRAM.

### B. Firmware Integration & Dual-Core Architecture
- **Weight Storage:** Serialized into a C header array (`model_data.h`) declared as `const unsigned char g_model[]`, compiled directly into **NOR Flash** (saving SRAM).
- **Tensor Arena:** Pre-allocated static **$30\text{--}48\,\text{KB}$ buffer** in internal SRAM at compile time. Eliminates dynamic `malloc`/`free` calls, avoiding runtime heap fragmentation.
- **FreeRTOS Dual-Core Distribution:**
  - **Core 0:** Background communications (Wi-Fi, MQTT client, UART GNSS NMEA sentence parsing).
  - **Core 1:** Time-critical edge computing ($100\,\text{Hz}$ Fast-Mode $\text{I}^2\text{C}$ polling, 0.5–15 Hz DSP filtering, Complementary Filter slope estimation, and TFLite Micro inference).
- **Runtime Performance:** On-device inference latency benchmarked at **$12\text{ to }15\,\text{ms}$** via `esp_timer_get_time()`. Since a new window arrives every $320\,\text{ms}$ (50% stride), inference uses $<5\%$ of the available CPU timeslice (>95% idle margin).

---

## 3.1.4 Data Telemetry & Cloud Storage

### A. Event-Driven Edge Trigger Logic
Transmission occurs only when two conditions are met:
1. **Classification Confidence:** Softmax probability score $P \ge 0.75$ for an actionable defect (`Pothole`, `Speed Bump`, `Road Crack`, `Uneven Road`). Windows classified as `Normal Road` are immediately purged locally.
2. **Speed Gate:** Instantaneous velocity $v_{\text{gps}} \ge 5\,\text{km/h}$ (suppresses door slams, idle shakes, traffic stops).

### B. Standardized Telemetry JSON Payload
Transmitted via MQTT (QoS 1) over port 8883 to the cloud broker:
```json
{
  "device_id": "EDGE-ESP32-01",
  "timestamp": "2026-09-15T08:30:15Z",
  "latitude": 13.13912,
  "longitude": 123.74381,
  "speed_kmh": 28.4,
  "hazard_class": "Pothole",
  "confidence": 0.89,
  "peak_acceleration_g": 2.45,
  "pitch_angle": -4.8,
  "waveform_z": [ -0.05, 0.02, -0.61, 2.45, 1.88, ... ]
}
```
*Key features:*
- `timestamp`: GNSS atomic clock reference (serves as anchor $T_1$ for latency evaluation).
- `peak_acceleration_g`: Maximum $|a_z|$ shock for ASTM D6433 severity indexing.
- `pitch_angle`: Vehicle body pitch ($\theta$) used to compute road grade $G = \tan(\theta) \times 100\%$.
- `waveform_z`: 64 discrete vertical acceleration samples plotted in the dashboard modal for visual engineer verification.

### C. Cloud Storage Architecture
- **Broker:** Cloud MQTT (HiveMQ Cloud Free Tier) on topic `road/anomalies`.
- **Database:** Supabase Managed PostgreSQL + **PostGIS** extension.
- **Data Types:** Spatial coordinates stored as `GEOMETRY(Point, 4326)` with a spatial index (GIST); waveform stored in a PostgreSQL `jsonb` column.

---

## 3.1.5 Web GIS Visualization & Spatial Deduplication

### A. Spatial Deduplication via PostGIS DBSCAN
- **Algorithm:** Density-Based Spatial Clustering of Applications with Noise (`ST_ClusterDBSCAN`).
- **Parameters:** Search radius $\varepsilon = 10\,\text{m}$, Core points threshold $\text{MinPts} = 3$.
- **Function:** Group dispersed coordinates from multiple vehicle passes (caused by 2–5 m GNSS drift) into a single verified defect centroid $(\bar{\lambda}, \bar{\varphi})$ via `ST_Centroid`. Filters out opportunistic single-pass false alarms.

### B. 2D Municipal Road Hazard Priority Matrix
Combines physical impact severity (ASTM D6433 / ISO 2631-1) with roadway topographical slope (AASHTO geometric standards):
- **Physical Severity:** Low ($0.5g \le |a_z| < 1.0g$), Medium ($1.0g \le |a_z| < 1.8g$), High ($|a_z| \ge 1.8g$).
- **Road Grade:** Flat ($|G| < 4\%$), Uphill ($G \ge +4\%$), Downhill ($G \le -4\%$). Downhill defects increase vehicle stopping distance and forward weight transfer, elevating maintenance urgency.

| Physical Severity | Flat Terrain ($|G| < 4\%$) | Uphill ($G \ge +4\%$) | Downhill ($G \le -4\%$) |
|:---|:---:|:---:|:---:|
| **High** ($|a_z| \ge 1.8g$) | Priority 2 — Urgent Repair | Priority 2 — Urgent Repair | **Priority 1 — Critical Hazard** |
| **Medium** ($1.0g \le |a_z| < 1.8g$) | Priority 3 — Moderate Maintenance | Priority 3 — Moderate Maintenance | Priority 2 — Urgent Repair |
| **Low** ($0.5g \le |a_z| < 1.0g$) | Priority 4 — Routine Monitoring | Priority 4 — Routine Monitoring | Priority 3 — Moderate Maintenance |

### C. Dashboard Capabilities (React.js + Leaflet.js)
- Color-coded priority pins: Red (P1), Orange (P2), Yellow (P3), Blue (P4).
- Defect density heatmap layer to highlight critical maintenance corridors.
- Modal inspection pop-up showing the 64-sample vertical shockwave curve.

---

## 3.2 Physical Setup & Enclosures

- **Two-Part Architecture:**
  1. **Dual Wheel Sensing Nodes:** Rigidly mounted on the unsprung mass of the left and right front steering knuckles/control arms. Enclosures clamped directly against brackets to prevent internal chassis chatter. Sealed against road spray, mud, and dust.
  2. **In-Cabin Main Unit:** Houses the ESP32, NEO-M8N GNSS receiver, and power adapter on the dashboard with a clear line-of-sight to the sky.
- **Bilateral Wiring:** Signal wiring routed securely along suspension swingarms and chassis rails into the vehicle cabin.
- **Enclosures:** Custom 3D-printed thermoplastic housings (PETG/PLA) with internal standoffs, strain-relief cable ports, and antenna exposure.

---

## 3.3 Bill of Materials & Cost Breakdown

| Component / Expense Item | Qty / Scope | Unit Cost (PHP) | Total (PHP) |
|:---|:---:|:---:|:---:|
| ESP32-WROOM-32 Dev Board | 1 | ₱385 | ₱385 |
| TDK InvenSense ICM-20948 IMU | 2 | ₱600 | ₱1,200 |
| u-blox NEO-M8N GNSS Module | 1 | ₱660 | ₱660 |
| 4G LTE USB Wi-Fi Modem Stick | 1 | ₱550 | ₱550 |
| Dual USB Car Charger (12V $\to$ 5V Buck) | 1 | ₱200 | ₱200 |
| Wiring, Connectors & 3D Enclosure Filament | — | ₱200 | ₱200 |
| **Total Hardware Prototype Cost** | — | — | **₱3,195** |
| Vehicle Fuel: Data Collection (80+ km) | — | — | ~₱1,500 |
| Vehicle Fuel: Controlled Evaluation (40+ km) | — | — | ~₱750 |
| **Total Operational Survey Cost** | — | — | **~₱2,250** |
| Supabase PostgreSQL / PostGIS (Free Tier) | 500 MB DB | ₱0 | ₱0 |
| HiveMQ Cloud MQTT Broker (Free Tier) | 10 devices | ₱0 | ₱0 |
| Vercel Web Dashboard Hosting (Hobby Tier) | Free | ₱0 | ₱0 |
| **Total Software Infrastructure Cost** | — | — | **₱0** |
| **Overall Project Grand Total** | — | — | **~₱5,445** |

*Takeaway: The complete physical prototype costs under ₱3,200 ($57 USD)—a tiny fraction of commercial road profiler systems costing millions.*

---

## 3.4 Development Schedule & Project Timeline

- **Total Duration:** 27 Weeks (October 2026 – April 2027)
- **Phase Breakdown:**
  - **Phase 1 (W1–W4, Oct):** Hardware fabrication, dual IMU circuit prototyping, 3D enclosure printing, benchtop sensor leveling and bias nulling.
  - **Phase 2 (W4–W12, Late Oct–Dec):** Field data gathering across Naga City (30–50 km), mobile passenger annotation, DSP filtering, and $[64 \times 13]$ tensor formulation.
  - **Phase 3 (W10–W16, Dec–Jan):** Offline 1D-CNN GPU training, 5-fold cross-validation, INT8 post-training quantization, TFLite Micro firmware deployment.
  - **Phase 4 (W9–W16, Dec–Jan):** Cloud MQTT setup, PostGIS DBSCAN SQL functions, 2D Priority Matrix integration, React + Leaflet Web GIS development.
  - **Phase 5 (W15–W17, Jan–Feb):** System debugging, FreeRTOS core contention tuning, Wi-Fi packet buffering stress testing.
  - **Phase 6 (W18–W22, Feb–Mar):** Controlled 20-run field validation on the 2–3 km pre-mapped ground-truth loop across 4 speed bands, municipal road survey.
  - **Phase 7 (W22–W27, Mar–Apr):** Manuscript drafting (Chapters 4 & 5), technical completion (end of March 2027), final oral defense in mid-April 2027.

---

## 3.5 Testing & Evaluation Framework

### A. Pre-Deployment Sensor Calibration
1. **Accelerometer Leveling:** Placed on a precision spirit-leveled granite plate. Dynamic baseline checked against static $1g$ vertical reference ($|a_{z,\text{static}} - 1.0g| \le 0.02g$; $|a_{x,y}| \le 0.02g$).
2. **Gyroscope Bias Nulling:** 1,000 samples gathered over 10 seconds while motionless at $100\,\text{Hz}$. Average offset vectors $(\bar{\omega}_x, \bar{\omega}_y, \bar{\omega}_z)$ computed and burned into ESP32 flash memory (`Preferences.h`) to be subtracted dynamically at runtime.
3. **GNSS Cold Start Verification:** TTFF measured under open sky ($\le 35\,\text{s}$, $N_{\text{sat}} \ge 6$, Doppler speed reading $0.00\,\text{m/s}$ while stationary).

### B. Controlled Field Validation Protocol
- **Test Route:** Fixed 2–3 km urban roadway loop in Naga City.
- **Pre-Mapped Ground-Truth Inventory (Surveyed on Foot with Handheld GNSS):**
  - 5 Potholes (depths 3–10 cm, varying diameters)
  - 3 Speed Bumps (standard asphalt mounds, 5–12 cm height)
  - 2 Transverse Road Cracks / Joint Sections (fissure width $>1\,\text{cm}$)
  - 1 Uneven Road Segment (continuous surface roughness $>50\,\text{m}$)
  - 1 Smooth Control Segment (undamaged asphalt $>200\,\text{m}$)
- **Speed-Band Evaluation Matrix:** 4 operational speed bands $\times$ 5 passes each = **20 total validation runs** conducted within a single half-day window.
  - Band 1: $5\text{--}10\,\text{km/h}$ (5 passes)
  - Band 2: $10\text{--}20\,\text{km/h}$ (5 passes)
  - Band 3: $20\text{--}30\,\text{km/h}$ (5 passes)
  - Band 4: $30\text{--}40\,\text{km/h}$ (5 passes)
- **Detection Outcomes:**
  - **True Positive (TP):** Predicted class matches ground-truth catalog, and DBSCAN cluster centroid falls within $10\,\text{m}$ geodesic radius.
  - **False Negative (FN):** Cataloged defect receives zero alerts across all 5 passes within a speed band.
  - **False Positive (FP):** Detection alert triggered along the 200-meter smooth control segment.

### C. Quantitative Benchmark Targets (Table 3.6)

| Evaluation Dimension | Performance Metric | Testing Procedure | Target Benchmark | Theoretical / Empirical Reference |
|:---|:---|:---|:---:|:---|
| **Classification Accuracy** | Macro $F_1$-Score | 20-run field dataset across 4 speed bands | **$\ge 0.88$** | Daud et al. (2023) [8] |
| **Speed-Band Invariance** | $F_1$ Variance Across Speed Bands | Variance across 5–10, 10–20, 20–30, 30–40 km/h | **$\le 3.0\%$** | Carlos et al. (2018) [6] |
| **Spatial Localization** | Mean Haversine Error ($d_{\text{error}}$) | DBSCAN centroid vs. ground-truth GNSS coordinate | **$\le 3.0\,\text{m}$** | Al-Sabbagh et al. (2023) [24] |
| **Edge Compute Latency** | On-Device Inference Time | Hardware timer on ESP32 Core 1 (`esp_timer_get_time`) | **$\le 15.0\,\text{ms}$** | Arce-Saenz et al. (2026) [7], [12] |
| **Transmission Latency** | Edge-to-Cloud Latency ($\Delta t = T_2 - T_1$) | GNSS atomic $T_1$ vs. Supabase insertion $T_2$ | **$\le 3.0\,\text{s}$** | Daud et al. (2023) [8] |

---

## Anticipated Panel Questions & Answers — Chapter 3

---

### On Sensor Hardware & Physical Mounting

**Q: Mounting sensors on the unsprung mass exposes them to extreme vibration, dirt, water, and heat. Won't the ICM-20948 break or shake loose?**
The unsprung wheel enclosures are custom-designed with thick thermoplastic walls (PETG/PLA) sealed against dust and water splash. Internally, the ICM-20948 PCB is rigidly clamped to custom metal mounting brackets attached to the steering knuckle or lower control arm using thread-locked hardware. Industrial automotive testing uses similar sensor mountings. Section 3.5.1 establishes a zero-offset nulling and leveling calibration routine before each drive to detect physical misalignment.

**Q: You use Fast-Mode $\text{I}^2\text{C}$ over long wires running from the wheel knuckle into the car cabin. Isn't $\text{I}^2\text{C}$ vulnerable to bus capacitance and electrical noise over long distances?**
Standard $\text{I}^2\text{C}$ operates up to 1–2 meters, but automotive environments introduce parasitic capacitance and alternator noise. To mitigate this:
1. Shielded twisted-pair cabling (STP) with braided grounding is used for the SDA, SCL, VCC, and GND leads.
2. Low-value hardware pull-up resistors ($2.2\,\text{k}\Omega$) are installed on the bus to ensure sharp signal transitions despite line capacitance.
3. Fast-Mode operates at $400\,\text{kHz}$, but the ESP32 hardware supports bus clock throttling down to $100\,\text{kHz}$ if transmission bit errors are detected.
4. Firmware task `T5.2` in Phase 5 allocates dedicated debugging for $\text{I}^2\text{C}$ bus timeout recovery to automatically reset the bus peripheral if a lockup occurs.

**Q: Why choose the ICM-20948 when cheaper sensors like the MPU-6050 are widely available?**
The MPU-6050 is an older sensor with higher noise density, inferior factory calibration, and higher thermal drift. The ICM-20948 offers a wider programmable full-scale range (locked at $\pm 16g$ and $\pm 2000^\circ/\text{s}$), lower noise floor, integrated hardware FIFO buffers, and better temperature stability, preventing sensor front-end saturation when hitting high-impact potholes.

---

### On Digital Signal Processing & Tensor Design

**Q: Why use a 0.5–15 Hz bandpass filter? What if a sharp pothole produces frequencies higher than 15 Hz?**
While physical impacts generate acoustic shockwaves above $15\,\text{Hz}$, those higher frequencies are heavily corrupted by engine harmonics ($20\text{--}50\,\text{Hz}$), chassis resonance, and drivetrain meshing. In automotive dynamics, the quarter-car wheel-hop resonance mode occurs around $10\text{--}15\,\text{Hz}$, and the sprung mass chassis bounce mode occurs at $1\text{--}3\,\text{Hz}$. Restricting the passband to $0.5\text{--}15\,\text{Hz}$ preserves the true kinematic displacement of the wheel while eliminating electrical and mechanical engine noise.

**Q: Why is the input tensor formulated as $[64 \times 13]$ instead of feeding the two IMUs into separate networks?**
Processing both IMUs in a single $[64 \times 13]$ matrix allows the 1D-CNN's convolutional kernels ($k_w = 3$) to compute simultaneous cross-channel dot products across both wheels in a single forward pass. This enables the network to natively learn cross-wheel symmetry: distinguishing unilateral impacts (a pothole exciting only the left wheel) from bilateral axle excitations (a speed bump or transverse joint exciting both wheels synchronously). A single unified model avoids running two separate inference passes, cutting computational load and inference time in half ($\sim 13\,\text{ms}$).

**Q: How does Zero-Order Hold (ZOH) handle the sampling rate difference between the GNSS ($5\text{--}10\,\text{Hz}$) and IMU ($100\,\text{Hz}$)? Won't the speed value lag?**
Vehicle velocity changes relatively slowly due to vehicle inertia; a car cannot undergo massive acceleration or deceleration within $100\text{--}200\,\text{ms}$. Holding the latest Doppler speed reading across 10 to 20 consecutive IMU samples introduces negligible error while ensuring that every 10 ms vibration slice is correctly scaled relative to vehicle transit speed.

---

### On Machine Learning & TinyML Quantization

**Q: You use an 80/20 train/test split. What if all the potholes in the test set come from the same road?**
To prevent spatial overfitting, stratified sampling and 5-fold cross-validation are performed across diverse survey routes spanning 30–50 km. The test partition is evaluated against holdout road sections not encountered during specific fold training. Final real-world validation is confirmed through the 20-run field testing on the pre-mapped ground-truth loop (Section 3.5.2).

**Q: Quantizing from 32-bit float to 8-bit integer causes precision loss. How can you be sure the model won't misclassify in INT8?**
Post-training quantization uses uniform affine scaling with a representative dataset of 200 unlabeled empirical windows to calibrate the dynamic range. Section 3.1.3 enforces a strict **Numerical Parity Gate**: the INT8 quantized model must perform within $1.5\%$ Macro $F_1$ of the original workstation floating-point model ($\text{Macro } F_1 \ge 0.885$). If accuracy degrades further, quantization parameters are adjusted before compiling into firmware.

**Q: What happens if an anomaly duration exceeds the 0.64-second window ($N = 64$ samples)?**
At $40\,\text{km/h}$ ($11.1\,\text{m/s}$), a $0.64$-second window covers over $7.1\,\text{meters}$ of linear road traversal; at $20\,\text{km/h}$, it covers $3.5\,\text{meters}$. This is more than sufficient to encapsulate discrete impacts like potholes (typically 0.3–1 m wide) and speed bumps (1–2 m wide). For extended continuous degradation (`Uneven Road`), the 50% sliding window advances continuously every $0.32\,\text{s}$, producing repeated consecutive classifications that are subsequently aggregated by DBSCAN.

---

### On Telemetry, Database, and Web GIS

**Q: The system uses an in-cabin Wi-Fi hotspot. What happens if the vehicle drives through a cellular dead zone?**
Under the MQTT QoS 1 protocol, the ESP32 client buffers unacknowledged telemetry packets locally in SRAM. If the Wi-Fi connection drops, the client maintains connection retry routines and flushes the backlog once the hotspot regains cellular signal. Because the payload is compact (~350 bytes), buffered packets transmit in a brief burst upon reconnection.

**Q: Your DBSCAN uses $\varepsilon = 10\,\text{m}$ and $\text{MinPts} = 3$. If a dangerous pothole is encountered only once or twice, it will not appear on the dashboard. Isn't that dangerous?**
This is an intentional engineering tradeoff prioritizing precision over false alarms. Single-pass anomalies are vulnerable to transient driver swerves, GPS drift, or sudden braking. Setting $\text{MinPts} = 3$ ensures that only verified, persistent pavement hazards are promoted to verified hazard markers. However, all raw detections remain permanently archived in the Supabase raw telemetry table for retrospective audit and engineering inspection.

**Q: Why did you design the priority matrix around AASHTO road grade? Why not just use vibration severity?**
Civil engineering and stopping sight distance physics demonstrate that vehicle braking efficiency decreases significantly on downhill slopes ($G \le -4\%$), while forward load transfer compresses the front suspension. A moderate pothole on a steep downhill descent poses a much higher accident and vehicle damage risk than the same pothole on flat terrain. The 2D matrix bridges mechanical IoT sensing with civil infrastructure risk triage.

---

### On Field Testing & Verification

**Q: Why test only up to 40 km/h? What if cars drive 60 or 80 km/h?**
The $40\,\text{km/h}$ upper ceiling reflects the realistic operating speed on secondary municipal and urban roads in Naga City where pavement deterioration is concentrated. Testing at higher speeds on public roads with pre-existing deep potholes poses severe safety risks to the test vehicle and researchers. The $5\text{--}40\,\text{km/h}$ operating envelope is explicitly delimited in Chapter 1.

**Q: How is the ground-truth reference catalog established? Could human error bias the evaluation?**
The reference answer key is established before vehicle trials by the research team conducting a physical on-foot survey using a handheld GNSS receiver, tape measure, and camera. Each defect's exact coordinates, depth, and dimensions are recorded into a static reference table. During validation drives, detections are matched algorithmically via PostGIS spatial distance ($d_{\text{error}} \le 10\,\text{m}$), removing subjective human bias during driving trials.
