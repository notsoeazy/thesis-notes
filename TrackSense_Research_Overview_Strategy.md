# TrackSense: Core Research Overview & Implementation Strategy

---

## **Overview of Research Pillars**

The TrackSense research project is structured into three fundamental pillars:

```mermaid
flowchart LR
    P1["Part 1: IMU Sensing & Telemetry\n(ESP32, Mounting Locations, Wireless)"] --> P2["Part 2: Signal Filtering & Classification\n(Server DSP, Hazard Signatures, Lightweight Alg.)"]
    P2 --> P3["Part 3: Spatial Mapping & GIS Dashboard\n(PostGIS DBSCAN, Heatmaps, LGU Dashboard)"]
```

1. **Part 1: IMU-Based Road Hazard Sensing & Edge Unit** *(Active)*
   * **Hardware Engine:** ESP32 Microcontroller coupled with 6-DOF IMU (Accelerometer + Gyroscope) and GPS.
   * **Wireless Telemetry:** Real-time data transmission via Wi-Fi / LTE to the central server.
   * **Mounting Location Analysis (2 Options):**
     * *Option A (Un-suspended):* Dual IMUs mounted at the lower control arms (front wheels).
     * *Option B (Suspended):* Single IMU mounted on the vehicle chassis / cabin floor.
2. **Part 2: Server-Side Signal Processing & Hazard Classification** *(Expanded)*
   * **Raw Signal Filtering:** High-Pass Filter (gravity removal), Low-Pass Filter (engine noise removal), and Complementary Filter (gyro-accel fusion).
   * **Hazard Signature Definition:** Unique time/frequency characteristics for potholes, speed bumps, cracks, uneven pavement, and turns.
   * **Speed Compensation:** Dynamic threshold scaling using GPS speed ($v_{gps}$) to normalize impact magnitude across varying driving speeds.
   * **Lightweight Classification Algorithm:** Rule-based decision state machine (avoiding heavy deep learning models) with fallback to lightweight machine learning (e.g., Decision Trees) if necessary.
3. **Part 3: Spatial Hazard Mapping & GIS Visualization** *(Placeholder - To be expanded)*
   * **Cloud Spatial Aggregation:** Merging duplicate hazard reports via spatial DBSCAN clustering.
   * **LGU Web GIS Dashboard:** Interactive map displaying hazard heatmaps, severity indicators, and road maintenance status controls.

---

## **Part 1: Sensor Edge Device & Vehicle Mounting Options**

### **1.1 Edge Unit Architecture & Wireless Telemetry**
* **Processing Hub:** ESP32 Microcontroller (handles high-speed sensor polling, edge filtering, and data buffering).
* **Inertial Sensing:** MPU6050 6-DOF IMU (3-axis Accelerometer + 3-axis Gyroscope).
* **Wireless Data Transmission:** Telemetry payload sent wirelessly via cellular / Wi-Fi to the backend server.

---

### **1.2 Mounting Location Analysis: Comparing the 2 Vehicle Locations**

A critical hardware decision is where to mount the IMU sensor(s) on the vehicle. Two primary mounting locations are under evaluation:

```
                      [ Vehicle Chassis / Frame ]  <-- Option B: Suspended (Single IMU)
                                 │
                         [ Shock Absorber ]  (Damps vibrations)
                                 │
 [ Lower Control Arm (Left) ] ───┴─── [ Lower Control Arm (Right) ]  <-- Option A: Un-suspended (Dual IMUs)
            │                                    │
       [ Left Wheel ]                      [ Right Wheel ]
```

#### **Location Option A: Un-suspended Mounting (Lower Control Arms - Dual IMU Setup)**
* **Setup:** Two separate IMU sensors mounted directly on the lower control arms near the front wheels (one for the left front wheel, one for the right front wheel), wired back to the central ESP32 processing box.
* **Mechanism:** Measures raw impact forces applied directly to the wheel assemblies **before** the suspension system damps the vibration.
* **Key Strengths:** Direct, un-damped impact detection; enables left vs. right wheel isolation.
* **Key Challenges:** Severe mechanical stress, water splash, dirt exposure, and under-car cable routing.

#### **Location Option B: Suspended Mounting (Vehicle Chassis / Body - Single IMU Setup)**
* **Setup:** A single IMU sensor integrated directly inside the main ESP32 enclosure, mounted rigidly onto the vehicle cabin floor, dashboard, or chassis frame.
* **Mechanism:** Measures vertical body acceleration and rotational vehicle motion **after** vibrations pass through the vehicle's shock absorbers and springs.
* **Key Strengths:** Fully protected inside cabin; clean plug-and-play installation.
* **Key Challenges:** Shock absorbers absorb high-frequency impact spikes, requiring digital filtering compensation to detect subtle road hazards.

---

### **1.3 Comparative Summary: Mounting Options**

| Evaluation Criteria | Location Option A: Un-suspended (Lower Control Arms) | Location Option B: Suspended (Vehicle Chassis) |
| :--- | :--- | :--- |
| **Number of IMUs Needed** | 2 Sensors (Left & Right Front Wheels) | 1 Sensor (Central Processing Enclosure) |
| **Signal Clarity / Magnitude** | Very High (Raw impact, no suspension damping) | Moderate (Damped by vehicle suspension) |
| **Wheel-Specific Detection** | Excellent (Distinguishes Left vs. Right wheel hits) | Overall vehicle body response (Combined impact) |
| **Installation Complexity** | High (Requires under-car mounting & cable routing) | Low (Plug-and-play inside cabin/chassis) |
| **Durability & Environmental Risk** | High Risk (Water, mud, rocks, high mechanical stress) | Low Risk (Enclosed and weather-protected) |
| **DSP Filtering Requirement** | Low (Raw impact peaks are clear) | Higher (Needs suspension compensation algorithms) |

---

## **Part 2: Server-Side Signal Processing & Hazard Classification**

Data received wirelessly from the vehicle edge device will be streamed to the cloud server, where digital signal processing (DSP) and classification algorithms analyze the telemetry to detect and categorize road hazards.

---

### **2.1 Raw Signal Filtering Architecture**

To ensure clean readings, raw IMU telemetry undergoes a 3-stage digital filtering pipeline on the server:

```mermaid
flowchart TD
    S1[Raw IMU Telemetry Stream] --> S2["1. High-Pass Filter (HPF)\n(Removes 1g static gravity & low-freq sway)"]
    S2 --> S3["2. Low-Pass Filter (LPF)\n(Strips high-freq engine & chassis noise)"]
    S3 --> S4["3. Complementary Filter\n(Combines 3-axis Accel + 3-axis Gyro)"]
    S4 --> S5[True Vertical Acceleration & Vehicle Orientation]
```

1. **High-Pass Filter (HPF):** Eliminates static gravity offset ($1g$) and low-frequency vehicle sway caused by gentle road elevation changes.
2. **Low-Pass Filter (LPF):** Removes high-frequency noise generated by engine vibrations and chassis acoustics.
3. **Complementary Filter (Accel + Gyro Fusion):** Fuses 3-axis accelerometer readings with 3-axis gyroscope angular rates ($\omega_x, \omega_y$) to compute real-time vehicle Pitch ($\theta$) and Roll ($\phi$). This allows the algorithm to calculate **True Vertical Acceleration ($a_{z, true}$)** regardless of vehicle tilt or slope.

---

### **2.2 Road Feature & Hazard Vibration Signatures**

By utilizing both vertical acceleration ($Z$-axis) and gyroscope rotational dynamics (Pitch & Roll), the server distinguishes between actual hazards and normal driving features:

| Road Feature / Hazard | $Z$-Axis Acceleration Signature | Gyroscope Pitch ($\theta$) & Roll ($\phi$) Signature | Event Duration ($\Delta t$) | Detection & Classification Strategy |
| :--- | :--- | :--- | :--- | :--- |
| **Pothole** | Sudden negative acceleration drop (tire freefall) followed by a sharp positive impact spike (rim striking far edge). | Minor transient pitch tilt; low roll. | Short (< 200 ms) | Signed $Z$-polarity drop-to-rise pattern + peak thresholding. |
| **Speed Bump** | Smooth positive acceleration rise followed by a smooth downward descent. | Symmetrical pitch tilt (nose tilts up, then tilts down). | Long (500 ms – 1500 ms) | Symmetrical pitch signature + long duration (classified as non-hazard feature). |
| **Road Crack / Joint** | High-frequency, low-amplitude vertical vibration burst. | Minimal pitch and roll tilt. | Very Short (< 80 ms) | Frequency-domain energy thresholding above 15 Hz. |
| **Uneven Pavement** | Continuous medium-amplitude $Z$-axis vibration fluctuations. | Sustained variable pitch and roll tilt. | Sustained (> 2000 ms) | Standard deviation ($\sigma_z$) over a sliding time window. |
| **Vehicle Turn / Lane Change** | Low vertical impact spike. | High Roll Rate ($\omega_x > 25^\circ/\text{s}$). | Sustained (1000 ms – 4000 ms) | High roll rate thresholding (discarded as normal driving maneuver). |

---

### **2.3 Server-Side Classification Algorithm Design**

To maintain computational efficiency and explainability, the server algorithm prioritizes **lightweight rule-based logic and statistical feature extraction**, avoiding computationally heavy deep learning models (such as CNNs or LSTMs) unless deterministic methods prove insufficient.

```mermaid
flowchart TD
    Stream[Filtered Telemetry Stream] --> Win[Stage 1: Sliding Window & Anomaly Candidate Detection]
    Win --> Feat[Stage 2: Feature Extraction\nZ-Peak, Polarity, Gyro Rates, Duration, Skewness]
    Feat --> Tree{Stage 3: Rule-Based Decision State Machine}
    Tree -- High Roll Rate --> Discard[Vehicle Turn - Discard]
    Tree -- Symmetrical Pitch & >500ms --> Bump[Speed Bump - Log Non-Hazard]
    Tree -- Negative Drop + Sharp Spike --> Pothole[Pothole Detected - Log Hazard]
    Tree -- Sustained Variance >2s --> Uneven[Uneven Pavement Detected]
    Tree -- High Freq Burst <80ms --> Crack[Road Crack Detected]
    Tree -- Ambiguous Boundary Case --> ML["Fallback: Lightweight Classifier\n(Decision Tree / Random Forest)"]
```

#### **Algorithm Execution Stages:**
1. **Stage 1: Candidate Windowing & Peak Detection:**
   * Computes rolling standard deviation ($\sigma_z$) and Z-score over a sliding 0.3s window to detect potential anomaly regions.
2. **Stage 2: Feature Extraction:**
   * Extracts key signal features from the candidate window: Signed Z-Peak, Z-Trough, Peak-to-Peak Amplitude, Gyro Pitch Rate ($\omega_y$), Gyro Roll Rate ($\omega_x$), Duration ($\Delta t$), and Skewness.
3. **Stage 3: Rule-Based Decision State Machine (Primary Classifier):**
   * Applies deterministic decision trees based on physical signatures (e.g., if Roll Rate is high $\rightarrow$ Turn; if Pitch is symmetrical and duration > 500ms $\rightarrow$ Speed Bump; if Z drops then spikes sharply within 200ms $\rightarrow$ Pothole).
4. **Stage 4: Lightweight ML Fallback (Optional / Conditional):**
   * If deterministic rules show ambiguous classification boundary cases during field testing, a lightweight **Decision Tree** or **Random Forest** classifier will be trained on the extracted features as a fallback—strictly avoiding heavy deep learning architectures.

---

### **2.4 Speed-Compensated Classification & GPS Speed Integration**

#### **The Speed Problem:**
Vehicle speed directly alters vibration physics. Hitting a pothole at **60 km/h** generates a significantly higher impact acceleration spike ($g$-force) than hitting the exact same pothole at **20 km/h**. Conversely, at low speeds, the wheel remains inside the pothole longer, producing a broader time duration ($\Delta t$).

#### **Is Speed Measured by the IMU or GPS?**
* **IMU Limitation:** The IMU (MPU6050) measures *acceleration* ($m/s^2$) and *angular rate* ($\text{deg}/s$), **not** linear vehicle ground speed. Integrating acceleration over time causes rapid error accumulation ("drift explosion"), making standalone IMU-derived speed unfeasible over driving trips.
* **Solution (GPS-Based Speed Tracking):** Ground speed ($v_{gps}$) is obtained directly from the **NEO-6M GPS Module**, which reports vehicle velocity in $km/h$ via standard NMEA sentences. Each IMU telemetry packet sent to the server includes the current $v_{gps}$ reading.

```mermaid
flowchart LR
    GPS[NEO-6M GPS Module] -- "Vehicle Speed v_gps (km/h)" --> Server[Server Classification Engine]
    IMU[MPU6050 IMU Sensor] -- "Filtered Accel a_z & Gyro Rates" --> Server
    Server --> Formula["Dynamic Speed-Compensated Thresholding\nT_dynamic(v) = T_base * sqrt(v / v_ref)"]
    Formula --> Final[Accurate Speed-Normalized Hazard Classification]
```

#### **How the Algorithm Accounts for Speed:**

1. **Dynamic Speed-Compensated Thresholding ($T_{\text{dynamic}}$):**
   Instead of comparing acceleration spikes against a rigid fixed $g$-force threshold, the server dynamically scales the detection threshold based on GPS speed:
   $$T_{\text{dynamic}}(v) = T_{\text{base}} \cdot \sqrt{\frac{v_{gps}}{v_{\text{ref}}}}$$
   *(Where $v_{\text{ref}}$ is the standard baseline calibration speed, e.g., 30 km/h).*
   * At higher speeds ($60\text{ km/h}$), the threshold increases to prevent normal vehicle body bounce from triggering false alerts.
   * At lower speeds ($20\text{ km/h}$), the threshold decreases so smaller impact spikes caused by slow driving over real potholes are still detected.

2. **Low-Speed Gating / Suppression (< 10 km/h):**
   * If vehicle speed $v_{gps} < 10\text{ km/h}$ (e.g., vehicle is idling, crawling in traffic, or parked), hazard classification is automatically **suppressed**.
   * This eliminates false positives caused by passengers stepping into the vehicle, door slams, or engine rumble while stationary.

3. **Dynamic Candidate Window & Cooldown Scaling:**
   * High vehicle speeds shorten the physical duration of the wheel impact ($\Delta t \propto \frac{1}{v_{gps}}$).
   * The candidate window size $W(v)$ and post-impact cooldown period are scaled inversely with vehicle speed, preventing post-impact shock absorber ringing from splitting a single pothole event into multiple duplicate reports.

---

## **Part 3: Spatial Hazard Mapping & GIS Visualization** *(Place Holder - To be expanded)*
*Section will detail cloud spatial data aggregation, PostGIS DBSCAN clustering, and LGU web dashboard map features.*
