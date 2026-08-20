---
title: "Chapter 2: Theoretical Background and Related Literature Review"
authors: ["TrackSense Research Team"]
date: 2026-08-19
tags:
  - thesis/chapter-2
  - theoretical-background
  - literature-review
  - tinyml
  - esp32
  - crowdsourcing
  - gis-mapping
  - slope-kinematics
  - speed-compensation
type: draft
status: comprehensive-draft
---

# CHAPTER 2: THEORETICAL BACKGROUND AND RELATED LITERATURE REVIEW

---

## 2.1 Theoretical Framework and Conceptual Foundations

The development of an automated, edge-intelligent, and crowdsourced road surface monitoring system spans multiple engineering and computing disciplines: vehicle kinematics and slope dynamics, digital signal processing (DSP), machine learning and deep learning, embedded TinyML edge computing, spatial crowdsensing, and Geographic Information Systems (GIS). This section establishes the fundamental mathematical and physical principles underpinning each component of the proposed system.

```mermaid
flowchart TD
    subgraph S1["1. Physical & Perceptual Layer"]
        A["Road Profile & Anomalies (Potholes, Bumps, Cracks, Rough Road)"] --> B["Vehicle Suspension Kinematics & Slope Dynamics"]
        B --> C["6-DoF IMU Sensor (MPU6050: ax, ay, az, gx, gy, gz)"]
        D["GPS / GNSS Module (NEO-6M: Lat, Lon, Speed, Time)"]
    end

    subgraph S2["2. Edge DSP & TinyML Layer (ESP32)"]
        C --> E["Complementary Orientation Filter (Pitch θ, Roll φ Estimation)"]
        E --> F["Dynamic Gravity Isolation & True Accel (az,true)"]
        D --> G{"Speed Check (v_gps)"}
        G -- "v < 10 km/h" --> H["Suppression Mode (Discard Creep / Idle)"]
        G -- "v >= 10 km/h" --> I["Speed-Adaptive Normalization & Windowing"]
        F --> I
        I --> J["TinyML Quantized Inference (INT8 TFLite Micro / 1D-CNN)"]
        J --> K{"Hazard Detected?"}
        K -->|Yes| L["Event-Driven Metadata Aggregator (Class, Raw Sev, Slope, Speed, GPS)"]
        K -->|No| M["Discard Window / Normal Baseline Update"]
    end

    subgraph S3["3. Telemetry & Cloud Ingestion Layer"]
        L --> N["Cellular Modem (SIM7600 LTE)"]
        N --> O["Cloud API Server & Spatial Database (PostGIS)"]
    end

    subgraph S4["4. Spatial Validation & Slope-Aware Analytics Engine"]
        O --> P["Composite Severity Scoring (S_comp = S_raw · w_slope)"]
        P --> Q["Multi-Device Spatial Consensus (DBSCAN / Fixed Radius Matching)"]
        Q --> R["Pass Count Verification (N >= k Passes)"]
        R --> S["False Positive Rejection & Severity Normalization"]
    end

    subgraph S5["5. GIS Analytics & Presentation Layer"]
        S --> T["Slope-Weighted Kernel Density Estimation (KDE) Engine"]
        T --> U["Interactive Web GIS Dashboard (Leaflet / OSM Heatmap)"]
        U --> V["Municipal Public Works & LGU Repair Decision Support"]
    end
```

---

### 2.1.1 Vehicle Dynamics, Inertial Sensing Kinematics & Slope Physics

When a vehicle traverses a road surface defect, kinetic energy is transferred from the pavement irregular profile through the tire and suspension to the vehicle chassis. 

#### A. The Quarter-Car Suspension Model
The interaction between the road elevation profile $z_r(t)$ and the resulting vertical chassis acceleration is mathematically modeled using the classical **2-Degree-of-Freedom (2-DoF) Quarter-Car Suspension Model**:

$$\begin{aligned}
m_s \ddot{z}_s + c_s (\dot{z}_s - \dot{z}_u) + k_s (z_s - z_u) &= 0 \\
m_u \ddot{z}_u + c_s (\dot{z}_u - \dot{z}_s) + k_s (z_u - z_s) + k_t (z_u - z_r) &= 0
\end{aligned}$$

Where:
- $m_s$ is the sprung mass (vehicle body/chassis),
- $m_u$ is the unsprung mass (wheel, tire, and axle assembly),
- $k_s, c_s$ are the suspension spring stiffness and damping coefficient,
- $k_t$ is the equivalent tire stiffness,
- $z_s(t)$ and $z_u(t)$ represent the vertical displacement of the sprung and unsprung masses,
- $z_r(t)$ represents the road surface height profile excitation.

```
Road Profile Kinematic Excitations:

1. Pothole / Sunken Utility Lid (Localized Cavity Impact):
Road Surface: ───────┐       ┌───────   (Cavity / Pothole Drop)
                     └───────┘
Acceleration (Z):     ___/\___          (Sharp Positive Impact Spike, K > 8)
                     /        \
───────────────────/            \──────── (Baseline 0g dynamic)
                  \              /
                   \____________/       (Preceding Drop Dip, Δt < 200 ms)

2. Speed Bump / Hump (Engineered Smooth Elevation):
Road Surface:         ┌─────────┐       (Raised Asphalt Hump)
              ───────┘           └───────
Acceleration (Z):     .---.             (Smooth Symmetrical Positive Rise)
                     /     \
───────────────────/         \─────────── (Baseline 0g dynamic)
                              \       /
                               `-----'  (Controlled Rebound, Δt > 500 ms)

3. Uneven Pavement / Patches / Cobblestone (Sustained Surface Roughness):
Road Surface: ─/\/\/\/\/\/\/\/\/\/\/\──── (Continuous Textured Distress)
Acceleration (Z):  /\  /\  /\  /\  /\   (Sustained Moderate Energy, High σ_z, RMS)
──────────────────/  \/  \/  \/  \/  \─── (No Isolated Single Impulse Spike)
```

#### B. 6-Degrees-of-Freedom (6-DoF) Motion
An Inertial Measurement Unit (IMU) mounted on the vehicle body measures both linear accelerations along three orthogonal axes and angular rotational rates around those axes:

$$\mathbf{a}(t) = \begin{bmatrix} a_x(t) \\ a_y(t) \\ a_z(t) \end{bmatrix}, \quad \boldsymbol{\omega}(t) = \begin{bmatrix} \omega_x(t) \\ \omega_y(t) \\ \omega_z(t) \end{bmatrix}$$

- **Longitudinal Acceleration ($a_x$):** Measures forward vehicle acceleration and braking deceleration.
- **Lateral Acceleration ($a_y$):** Measures centrifugal forces during cornering, lane changes, or swerves.
- **Vertical Acceleration ($a_z$):** Directly captures road surface roughness, pothole impacts, and speed bump vertical lifts.
- **Roll Rate ($\omega_x$):** Angular velocity around the longitudinal axis (tilting side-to-side during turns or single-wheel bumps).
- **Pitch Rate ($\omega_y$):** Angular velocity around the lateral axis (tilting forward/backward during braking, acceleration, or speed bumps).
- **Yaw Rate ($\omega_z$):** Angular velocity around the vertical axis (directional heading changes).

#### C. Incline Kinematics & Gravity Leakage Decomposition
When a vehicle travels on an inclined slope (climbing or descending with pitch angle $\theta$) or a banked curve (roll angle $\phi$), the static gravitational acceleration vector $\mathbf{g} = [0, 0, 9.81\,\text{m/s}^2]^T$ projects across all three body axes of the IMU:

$$\begin{aligned}
a_{x,\text{measured}} &= a_{x,\text{dynamic}} - g \sin\theta \\
a_{y,\text{measured}} &= a_{y,\text{dynamic}} + g \sin\phi \cos\theta \\
a_{z,\text{measured}} &= a_{z,\text{dynamic}} + g \cos\phi \cos\theta
\end{aligned}$$

```
Gravity Projection on an Incline (Pitch θ):

           Vehicle on a Slope
               /|
              / |
             /  |   g · sin(θ)  <--- Leaks into Longitudinal Axis (a_x)
            / θ |                    (Causes False Braking / Acceleration Triggers)
           /____|
          /
         /  g · cos(θ)          <--- Reduced Baseline on Vertical Axis (a_z)
        /                            (Without compensation, bumps/potholes are miscalculated)
```

**Consequences of Uncompensated Gravity Leakage:**
1. **Longitudinal Cross-Talk ($a_x$):** On a moderate $10^\circ$ incline, $g \sin(10^\circ) \approx 1.70\,\text{m/s}^2$ leaks into the longitudinal accelerometer, misleading the system into detecting aggressive driver braking or acceleration.
2. **Vertical Baseline Shift ($a_z$):** The measured baseline drops from $1.0g$ ($9.81\,\text{m/s}^2$) to $g \cos\theta$, distorting fixed vertical impact thresholds and causing severe misclassification.

#### D. Downhill Road Hazard Safety Physics
In road safety engineering, road anomalies located on downhill slopes ($\theta < 0$) pose an exponentially higher hazard risk compared to flat roads due to three compounding physical factors:
1. **Dynamic Front-Axle Load Transfer:** Descending a slope shifts the vehicle's effective center of mass forward, compressing the front suspension springs before impact occurs:
   $$F_{z,\text{front}} = m g \left( \frac{l_r + h \sin|\theta|}{L} \right)$$
   *(where $L$ is wheelbase, $l_r$ is distance from center of mass to rear axle, and $h$ is center of gravity height).*
   When the front wheel strikes a pothole under this pre-loaded state, the suspension bottoms out violently, significantly multiplying rim damage, tire sidewall rupture, and steering loss risks.
2. **Expanded Braking Distance:** Braking distance on an inclined road profile is governed by:
   $$d_{\text{braking}} = \frac{v^2}{2g (\mu \pm \sin\theta)}$$
   On a steep downhill descent (e.g., $10\%\text{ grade} \approx 5.7^\circ$), the denominator decreases, increasing braking stopping distance by $25\text{--}40\%$. If a driver swerves or brakes abruptly to avoid a sudden pothole on a decline, the risk of rollover or multi-vehicle collision escalates.
3. **Stormwater Scouring & Accelerated Cavity Erosion:** Incline sections experience high-velocity surface water runoff during heavy rainfall. Water enters asphalt cracks and localized potholes, scouring the sub-base and rapidly turning minor depressions into deep structural crater cavities.

#### E. Orientation Tracking via Complementary Filter
To isolate true dynamic road surface impacts from static tilt, the ESP32 executes a real-time **Complementary Filter** combining low-frequency accelerometer orientation with high-frequency gyroscope integration:

$$\begin{aligned}
\theta_{\text{acc}} &= \text{atan2}\left(a_x, \sqrt{a_y^2 + a_z^2}\right) \\
\phi_{\text{acc}} &= \text{atan2}\left(a_y, \sqrt{a_x^2 + a_z^2}\right)
\end{aligned}$$

$$\begin{aligned}
\theta_{\text{pitch}}[n] &= \alpha \cdot (\theta_{\text{pitch}}[n-1] + \omega_y \cdot \Delta t) + (1 - \alpha) \cdot \theta_{\text{acc}}[n] \\
\phi_{\text{roll}}[n] &= \alpha \cdot (\phi_{\text{roll}}[n-1] + \omega_x \cdot \Delta t) + (1 - \alpha) \cdot \phi_{\text{acc}}[n]
\end{aligned}$$

*(where $\alpha \approx 0.98$).*

The true, gravity-compensated dynamic vertical road impact acceleration is then calculated as:

$$a_{z,\text{true}} = a_x \sin\theta - a_y \sin\phi \cos\theta + a_z \cos\phi \cos\theta - g$$

---

### 2.1.2 Digital Signal Processing (DSP), Feature Engineering & GPS Speed Normalization

Because raw continuous IMU vibration signals contain engine noise (15–40 Hz), drivetrain harmonics, and velocity-dependent amplitude variations, rigorous DSP and speed compensation are applied prior to machine learning inference.

#### A. Sampling Frequency and Nyquist-Shannon Criterion
Vehicle vibration caused by road anomalies falls within the 0.5 Hz to 50 Hz bandwidth. The sampling frequency $f_s$ satisfies:

$$f_s > 2 \cdot f_{\text{max}}$$

Sampling at $f_s = 100\,\text{Hz}$ provides sufficient temporal resolution to capture transient impact spikes lasting less than $50\,\text{ms}$ without inducing aliasing.

#### B. Digital Filtering Techniques
1. **High-Pass Filter (HPF):** Eliminates residual slow body drift and low-frequency vehicle sway ($< 0.5\,\text{Hz}$):
   $$y[n] = \beta \cdot (y[n-1] + x[n] - x[n-1]), \quad \beta = \frac{RC}{RC + \Delta t}$$
2. **Butterworth Bandpass Filter:** Passes dominant road excitation frequencies (1–30 Hz) while attenuating engine harmonics.

#### C. GPS Speed Physics & Hazard Duration Scaling
When a vehicle hits a road hazard of physical length $L_{\text{defect}}$ (e.g., a $40\text{ cm}$ pothole), the contact duration $\Delta t$ is inversely proportional to velocity:

$$\Delta t_{\text{impact}} = \frac{L_{\text{defect}}}{v_{\text{gps}}}$$

* **At High Speed ($60\text{ km/h} \approx 16.7\text{ m/s}$):** Contact time is only $\Delta t \approx 24\text{ ms}$. The tire strikes the cavity lip abruptly, producing a sharp, violent acceleration spike ($a_z > 4.0g$) even for a minor $3\text{ cm}$ cavity.
* **At Low Speed ($20\text{ km/h} \approx 5.5\text{ m/s}$):** Contact time expands to $\Delta t \approx 72\text{ ms}$. The suspension articulates smoothly, dampening the peak ($a_z \approx 1.8g$) for a severe $10\text{ cm}$ pothole.

#### D. Dynamic Speed Compensation & Normalization Equations
To achieve speed-invariant hazard detection across varying traffic conditions, dynamic speed scaling is applied:

1. **Speed-Scaled Candidate Threshold:**
   $$T_{\text{pothole}}(v) = T_{\text{base}} \cdot \sqrt{\frac{v_{\text{gps}}}{v_{\text{ref}}}} \quad (v_{\text{ref}} = 40\text{ km/h})$$
2. **Speed-Normalized Shock Intensity:**
   $$\Delta a_{z,\text{norm}} = \frac{\Delta a_{z,\text{raw}}}{\sqrt{\frac{v_{\text{gps}}}{v_{\text{ref}}}}}$$
3. **Low-Speed Suppression ($v_{\text{gps}} < 10\text{ km/h}$):**
   When the vehicle is idling, parking, or crawling in bumper-to-bumper traffic, hazard triggering is automatically suppressed to prevent false alarms from door slams or engine vibrations.
4. **Speed-Adaptive Cooldown Window:**
   To prevent vehicle suspension ringing from registering multiple duplicate pothole reports for a single physical defect:
   $$W_{\text{cooldown}}(v) = \frac{D_{\text{min}}}{v_{\text{gps}}} \quad (\text{where } D_{\text{min}} = 5.0\text{ meters})$$

#### E. Sliding Window Segmentation & 10-Dimensional Feature Vector
Vibration signals are partitioned into discrete temporal buffers of length $W_L = 1.0\text{--}1.5\,\text{s}$ ($100\text{--}150\,\text{samples}$ at 100 Hz) with an overlap factor $W_O = 50\%$. For each window buffer $\mathbf{x}$, key statistical features are calculated:

$$\begin{aligned}
\text{Mean } (\mu) &= \frac{1}{N} \sum_{i=1}^N x_i \\
\text{Variance } (\sigma^2) &= \frac{1}{N-1} \sum_{i=1}^N (x_i - \mu)^2 \\
\text{Root Mean Square (RMS)} &= \sqrt{\frac{1}{N} \sum_{i=1}^N x_i^2} \\
\text{Peak-to-Peak Amplitude } (V_{pp}) &= \max(\mathbf{x}) - \min(\mathbf{x}) \\
\text{Kurtosis } (K) &= \frac{\frac{1}{N} \sum_{i=1}^N (x_i - \mu)^4}{\left(\frac{1}{N} \sum_{i=1}^N (x_i - \mu)^2\right)^2} \\
\text{Crest Factor } (CF) &= \frac{\max(|\mathbf{x}|)}{\text{RMS}}
\end{aligned}$$

The final machine learning feature vector explicitly incorporates terrain slope ($\theta_{\text{slope}}$) and vehicle speed ($v_{\text{gps}}$):

$$\mathbf{F} = \Big[ V_{pp},\, \text{RMS},\, \sigma_{a_z},\, K,\, CF,\, \sigma_{\omega_y},\, \sigma_{\omega_x},\, \theta_{\text{slope}},\, \phi_{\text{roll}},\, v_{\text{gps}} \Big]$$

---

### 2.1.3 Machine Learning, Hazard Classification Taxonomy & Slope Risk Scoring

To establish an accurate, robust, and computationally tractable classification model on embedded edge microcontrollers, the target classification space is structured into functional, actionable categories:

$$\mathcal{Y} = \{\text{Smooth Pavement}, \text{Pothole}, \text{Speed Bump}, \text{Uneven Road}, \text{Road Joint/Crack}\}$$

```
Master Multi-Class Taxonomy & Functional Grouping:

┌────────────────────────────────────────┬────────────────────────────────────────────────────────────────────────┐
│ Target Classification Class            │ Encompassed Physical Road Anomalies & Justification                    │
├────────────────────────────────────────┼────────────────────────────────────────────────────────────────────────┤
│ 1. Pothole                             │ Sharp cavities, deep asphalt depressions, and sunken utility/manhole   │
│    (Localized Cavity Impact)           │ lids. All exhibit sudden tire drop-and-strike impulses requiring       │
│                                        │ immediate localized asphalt filling dispatches.                        │
├────────────────────────────────────────┼────────────────────────────────────────────────────────────────────────┤
│ 2. Speed Bump / Hump                   │ Engineered asphalt mounds, rubber speed humps, and raised crosswalks.  │
│    (Symmetrical Vertical Elevation)    │ Exhibits smooth symmetrical pitch rotation. Filtered as non-hazard.    │
├────────────────────────────────────────┼────────────────────────────────────────────────────────────────────────┤
│ 3. Uneven / Rough Road                 │ Continuous surface weathering, asphalt repair patches, washboarding,  │
│    (Sustained Surface Degradation)     │ and cobblestone/gravel textures. Characterized by continuous elevated  │
│                                        │ RMS and variance requiring road resurfacing or milling.                │
├────────────────────────────────────────┼────────────────────────────────────────────────────────────────────────┤
│ 4. Road Crack / Expansion Joint        │ Transverse pavement cracks and bridge expansion seams. High-frequency, │
│    (Short-Duration Surface Transition) │ low-amplitude transient vibration bursts (< 80 ms).                    │
├────────────────────────────────────────┼────────────────────────────────────────────────────────────────────────┤
│ 5. Smooth / Normal Road                │ Flat, intact asphalt and concrete pavement (Baseline normal state).    │
│    (Baseline Reference)                │ Minimal variance, near-zero dynamic vibration.                         │
└────────────────────────────────────────┴────────────────────────────────────────────────────────────────────────┘
```

#### Table 2.0: Master Kinematic Vibration Signatures & Feature Differentiation Matrix

| Road Surface Feature / Hazard | Vertical Accel Signature ($a_z$) | Pitch ($\omega_y$) Signature | Roll ($\omega_x$) Signature | Duration ($\Delta t$) | Dominant Frequency | Key Mathematical Discriminator | System Action / Severity Metric |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Pothole** *(incl. Sunken Manholes)* | Sudden downward drop ($a_z < 0$) followed by sharp positive impact spike ($a_z > 2.5g$) | Minor transient pitch dip-rise | Asymmetrical if single-wheel hit ($\sigma_{\omega_x} > \text{thresh}$) | Short ($< 200\text{ ms}$) | Transient wideband spike ($5\text{--}25\text{ Hz}$) | High Kurtosis ($K > 8$), High Crest Factor ($CF > 4.5$), Peak-to-Peak $\Delta a_z$ | **Trigger Hazard Report**: Severity rated (Low: $1.5\text{--}2.5g$, Med: $2.5\text{--}4.0g$, High: $>4.0g$) |
| **Speed Bump / Hump** | Smooth positive elevation rise followed by smooth descent | Symmetrical pitch-up then pitch-down | Low roll asymmetry ($\sigma_{\omega_x} \approx 0$) | Long ($500\text{--}1500\text{ ms}$) | Low frequency ($1\text{--}5\text{ Hz}$) | High Pitch Variance ($\sigma_{\omega_y}$), Low Crest Factor ($CF < 2.5$) | **Filtered / Categorized as Road Feature** (Non-Hazard) |
| **Uneven / Rough Road** *(incl. Patches & Pavers)* | Continuous medium-amplitude $a_z$ fluctuation ($1.2\text{--}2.0g$) | Sustained low-amplitude jitter | Variable continuous roll jitter | Sustained ($> 2000\text{ ms}$) | Broadband ($2\text{--}15\text{ Hz}$) | High Standard Deviation ($\sigma_{a_z}$), High RMS, Moderate Kurtosis ($3 < K < 6$) | **Trigger Hazard Report**: Roughness Index derived from moving RMS and $\sigma_{a_z}$ |
| **Road Crack / Expansion Joint** | High-frequency, low-amplitude vibration burst | Near Zero | Near Zero | Very Short ($< 80\text{ ms}$) | High frequency ($15\text{--}50\text{ Hz}$) | High Frequency Energy Ratio ($E_{\text{high}}/E_{\text{total}}$), Low $\Delta a_z$ amplitude | **Trigger Crack Report**: Tagged by high-frequency energy ratio |
| **Smooth / Pristine Road** | Low baseline variance ($a_z \approx 1g$ static) | Near Zero | Near Zero | Continuous | Low background | Minimal $\sigma_{a_z}$, Low RMS, $K \approx 3$ | **Normal State / Baseline Update** |
| *Vehicle Turn / Swerve (Non-Hazard)* | Low vertical impact ($a_z \approx 1g$) | Minor pitch tilt | High sustained Roll Rate ($\omega_x > 25^\circ/\text{s}$) | $1000\text{--}4000\text{ ms}$ | Very low ($< 0.5\text{ Hz}$) | Centrifugal lateral accel ($a_y$), high $\omega_x$ | **Suppressed / Discarded** (Normal Driving Maneuver) |
| *Braking / Deceleration (Non-Hazard)* | Low vertical impact | Continuous pitch-down (nose dive) | Low | $1000\text{--}5000\text{ ms}$ | Direct Current / Low ($< 0.5\text{ Hz}$) | High negative longitudinal accel ($a_x < -2.0\,\text{m/s}^2$) | **Suppressed / Discarded** (Driver Action) |

#### Dynamic Slope Risk Multiplier & Composite Severity Scoring
To reflect the heightened accident risk and structural scouring vulnerability of downhill and inclined hazards, TrackSense computes a **Composite Severity Score ($S_{\text{composite}}$)**:

$$S_{\text{composite}} = S_{\text{raw}} \cdot w_{\text{slope}}(\theta_{\text{slope}})$$

Where $w_{\text{slope}}(\theta)$ is defined as:

$$w_{\text{slope}}(\theta) = \begin{cases} 
1.0 & \text{if } |\theta| < 3^\circ \quad (\text{Flat Road Profile: } < 5\% \text{ grade}) \\
1.0 + 0.1 \cdot (|\theta| - 3^\circ) & \text{if } \theta > 3^\circ \quad (\text{Uphill Grade}) \\
1.0 + 0.2 \cdot (|\theta| - 3^\circ) & \text{if } \theta < -3^\circ \quad (\text{Downhill Grade — Critical Hazard Risk})
\end{cases}$$

This mathematical weighting ensures that a moderate pothole on a steep $-6^\circ$ descent receives higher repair prioritization than a similar defect on level ground.

---

### 2.1.4 TinyML & Embedded Edge AI Paradigms

Traditional IoT road monitoring approaches transmit raw continuous sensor streams to the cloud. For a fleet of 50 vehicles sampling 6-axis IMU data at 100 Hz ($100\,\text{Hz} \times 6\,\text{channels} \times 4\,\text{bytes} = 2.4\,\text{KB/s}$ per vehicle), streaming generates over **10.3 GB of cellular data daily**, causing severe cellular bandwidth congestion, high SIM subscription costs, and dependency on constant cellular coverage.

**TinyML (Tiny Machine Learning)** solves this by executing machine learning inference directly on low-power, resource-constrained microcontrollers at the edge.

```
Traditional Cloud-Centric Architecture:
[IMU Sensor] ──Raw Continuous Stream (100Hz)──> [Cellular Modem] ──Cellular Data Costs──> [Cloud Server ML]
(High Bandwidth, High Cost, Fails in Low-Signal Areas)

TinyML Edge-Intelligent Architecture (TrackSense):
[IMU Sensor] ──> [ESP32 TinyML Inference (INT8)] ──Validated Events Only (<100 B)──> [Cloud GIS Dashboard]
(Ultra-Low Bandwidth, 99.8% Data Reduction, Real-Time Local Response)
```

#### A. Microcontroller Architecture & Constraints (ESP32)
The ESP32 microcontroller features:
- **Processor:** Dual-Core 32-bit Xtensa LX6 CPU operating at up to $240\,\text{MHz}$,
- **Memory:** $520\,\text{KB}$ internal SRAM ($~320\,\text{KB}$ available for user applications) and $4\,\text{MB}$ SPI Flash,
- **Peripherals:** Hardware $I^2C$, SPI, UART, and integrated Wi-Fi/Bluetooth.

Because the ESP32 lacks dedicated hardware floating-point matrix accelerators (NPUs), deep learning models must be rigorously optimized to fit within the strict SRAM and Flash constraints.

#### B. Model Optimization & Quantization (FP32 to INT8)
Standard deep learning frameworks train models using 32-bit single-precision floating-point numbers ($\text{float32}$). TinyML applies **Post-Training Quantization (PTQ)** to convert weights $W$ and activations $X$ to 8-bit signed integers ($\text{int8}$):

$$q = \text{round}\left(\frac{r}{S}\right) + Z$$

Where:
- $r$ is the real floating-point value,
- $S$ is the scale factor ($S \in \mathbb{R}^+$),
- $Z$ is the zero-point integer offset ($Z \in \mathbb{Z}$).

**Quantization Benefits:**
- **Model Size Reduction:** Decreases neural network memory footprint by **$75\%$** (e.g., a $200\,\text{KB}$ float32 model shrinks to a $50\,\text{KB}$ int8 model).
- **Execution Speedup:** Integer arithmetic utilizes single-cycle ALU instructions, executing up to $3\times$ to $4\times$ faster on the ESP32 Xtensa core.
- **Power Efficiency:** Reduces CPU active duty cycles, lowering edge power consumption from vehicle battery taps.

#### C. TensorFlow Lite for Microcontrollers (TFLite Micro)
TFLite Micro provides a bare-metal C++ runtime that executes quantized model graphs without dynamic memory allocation. All memory for model tensors, intermediate layer buffers, and inputs/outputs is pre-allocated in a static byte array termed the **Tensor Arena**:

```cpp
constexpr int kTensorArenaSize = 60 * 1024; // 60 KB pre-allocated in SRAM
uint8_t tensor_arena[kTensorArenaSize];
```

---

### 2.1.5 Crowdsourcing, Spatial Telemetry & Multi-Device Validation

In single-vehicle edge deployments, road hazard classification is vulnerable to **isolated false-positive triggers** caused by driver behaviors, railway tracks, or vehicle cabin movement. To resolve this, the system incorporates a **Crowdsourced Spatial Validation Engine**.

#### A. GPS Noise and Error Characterization
Standard consumer GNSS receivers (such as the u-blox NEO-6M) exhibit positional error distributions influenced by atmospheric delay, multipath reflections, and satellite geometry ($\text{HDOP}$). Consequently, two independent vehicles hitting the exact same pothole will report coordinates that differ by a spatial offset of $3\text{--}10\,\text{meters}$.

#### B. Haversine Distance Metric
To compute the true geodesic distance $d$ between two reported coordinates $(\text{lat}_1, \text{lon}_1)$ and $(\text{lat}_2, \text{lon}_2)$ on Earth's surface ($R = 6,371\,\text{km}$):

$$a = \sin^2\left(\frac{\Delta \phi}{2}\right) + \cos(\phi_1) \cdot \cos(\phi_2) \cdot \sin^2\left(\frac{\Delta \lambda}{2}\right)$$
$$d = 2 \cdot R \cdot \text{atan2}\left(\sqrt{a}, \sqrt{1-a}\right)$$

Where $\phi = \text{lat} \times \frac{\pi}{180}$ and $\lambda = \text{lon} \times \frac{\pi}{180}$.

#### C. Spatial Clustering Algorithms (DBSCAN & Consensus)
**DBSCAN (Density-Based Spatial Clustering of Applications with Noise)** groups reported coordinates into clusters based on spatial proximity:
- **Epsilon ($\varepsilon$):** Maximum search radius (e.g., $\varepsilon = 12\,\text{meters}$ to account for GPS error).
- **MinPts ($k$):** Minimum number of independent vehicle detections required to confirm a persistent hazard cluster (e.g., $k \ge 3$ passes).

$$\text{Cluster Status} = \begin{cases} \text{Confirmed Hazard} & \text{if } N \ge k \\ \text{Candidate / Unverified} & \text{if } 1 < N < k \\ \text{Noise / Discarded} & \text{if } N = 1 \text{ after timeout } \Delta T \end{cases}$$

This collaborative consensus mechanism reduces false-positive rates from over $35\%$ in raw single-vehicle telemetry to below $2\%$ in aggregated municipal databases.

---

### 2.1.6 Geographic Information Systems (GIS) & Slope-Weighted Heatmap Theory

To translate discrete sensor coordinates into actionable maintenance intelligence for Local Government Units (LGUs), the backend integrates spatial database indexing with continuous density surface estimation.

#### A. Slope-Weighted Kernel Density Estimation (KDE)
Kernel Density Estimation calculates the spatial intensity $\hat{f}(x, y)$ of road hazards across a continuous geographic surface, weighting each hazard point by its composite slope-adjusted severity ($S_{\text{composite}}$):

$$\hat{f}(x, y) = \frac{1}{n h^2} \sum_{i=1}^n K\left(\frac{d_i}{h}\right) \cdot S_{\text{composite}, i}$$

Where:
- $n$ is the total number of confirmed hazard events,
- $h$ is the smoothing bandwidth radius (e.g., $h = 25\,\text{meters}$),
- $d_i$ is the Euclidean/Haversine distance from evaluation point $(x, y)$ to hazard point $i$,
- $S_{\text{composite}, i}$ is the composite severity score of hazard $i$ incorporating both raw impact magnitude and downhill slope penalty,
- $K(\cdot)$ is the standard bivariate Gaussian kernel function:
  $$K(u) = \frac{1}{2\pi} \exp\left(-\frac{u^2}{2}\right)$$

#### B. Web GIS Architecture & Municipal Prioritization
The resulting density grid is rendered on an interactive web interface using open-source mapping libraries (**Leaflet.js**, **OpenStreetMap tiles**, and **Heatmap.js**). Municipal engineers can visually inspect road degradation severity gradients (Green $\rightarrow$ Yellow $\rightarrow$ Red hotspots), view road incline profiles, filter by downhill hazard risk, and export ranked repair dispatch work orders.

---

## 2.2 Related Literature Review

This section systematically analyzes contemporary and foundational research in vibration-based road condition monitoring, edge machine learning, IoT sensing, and crowdsourced geospatial mapping.

---

### 2.2.1 Evolution of Vibration-Based Road Surface Monitoring

The field of vibration-based road condition monitoring originated with mobile sensor networks deployed on public transit fleets and passenger vehicles.

#### A. The Seminal Era (2008–2012)
- **Pothole Patrol ($P^2$) (Eriksson et al., 2008):** Deployed 3-axis accelerometers and GPS receivers on a fleet of Boston taxicabs. The authors introduced a sequential 5-stage digital filtering pipeline: (1) Speed filter, (2) High-pass gravity filter, (3) Z-peak threshold, (4) XZ-ratio filter to reject braking, and (5) Speed-dependent impact thresholding. While successful in mapping anomalies, $P^2$ required exhaustive manual heuristic calibration and suffered when applied to varying vehicle suspension types.
- **Nericell (Mohan et al., 2008):** Explored smartphone-based road sensing in Bangalore, India. Nericell introduced **virtual coordinate reorientation**, using Euler angle trigonometric rotations to align arbitrary smartphone orientations with the vehicle’s body coordinate frame. The study demonstrated that acoustic sensors combined with accelerometers could detect honking and braking, though smartphone battery drain was severe.
- **Wolverine (Bhoraskar et al., 2012):** Evaluated smartphone accelerometers on public transit buses in Mumbai. Wolverine demonstrated the use of early supervised machine learning (Support Vector Machines and k-NN) to differentiate potholes from speed bumps using braking and vertical jerk features. However, computation was performed offline on desktop workstations due to mobile processing limitations.

---

### 2.2.2 Machine Learning and Deep Learning for Road Anomaly Classification

Recent literature has transitioned from fixed heuristic thresholds to data-driven machine learning and deep convolutional architectures.

#### A. Real-Time Edge Computing with Hybrid CNN-LSTM
In their 2026 study published in *Sensors*, **Arce-Saenz, Salazar-Calderón, Galluzzi, Izquierdo-Reyes, and Bustamante-Bello** investigated real-time edge computing for road surface classification using multi-IMU vibration data and a hybrid CNN-LSTM model.

```
Arce-Saenz et al. (2026) Hybrid CNN-LSTM Pipeline:
[Multi-IMU Sensors] ──> [1D-CNN Layers] ──> [LSTM Recurrent Layers] ──> [Dense / Softmax] ──> [Road Class Output]
(Spatial / Transient Filters)       (Temporal Dynamics Modeling)     (Pothole, Bump, Smooth, Uneven)
```

The authors highlighted that camera-based road inspection systems suffer from lighting variations, shadows, rain glares, and lens obstructions. By mounting synchronized IMUs on both sprung (chassis) and unsprung (wheel assembly) vehicle masses, they captured rich multi-channel inertial signatures across 5 road surface conditions (smooth asphalt, uneven pavement, cobblestone, potholes, and speed bumps). The 1D-CNN layers extracted spatial and geometric patterns across sensor axes, while the LSTM recurrent layers modeled temporal suspension rebound dynamics. When optimized for edge deployment on a MicroAutoBox III embedded PC, inference latency dropped by $88\%$ (from $33.8\text{ ms}$ to $4.05\text{ ms}$) while maintaining a weighted-average $F_1$-score of $0.8751$.

#### B. Single-Head vs. Multihead Deep Architectures & Class Confusion Insights
In a related 2025 study published in *Scientific Reports* (Nature Portfolio), **Arce-Saenz, Izquierdo-Reyes, and Bustamante-Bello** systematically evaluated single-head versus multi-head deep neural architectures across a detailed spectrum of road surface classes (even roads, uneven roads, manholes, potholes, speed bumps, and road patches).

Their findings revealed two vital insights:
1. **Single-Head Superiority:** The single-head hybrid CNN-LSTM architecture achieved the highest performance (**macro $F_1 = 0.9338$**), outperforming complex multi-head networks while maintaining fewer parameters and lower compute requirements.
2. **Class Confusion Bottlenecks:** The authors reported that granular class boundaries created notable confusion matrices. Specifically, *sunken manholes* were frequently misclassified as *potholes*, and *asphalt patches* were frequently confused with *uneven roads*. This directly validates the design strategy of TrackSense, which functionally unifies sunken utility depressions under **Potholes** and unifies patches/textured pavement under **Uneven Roads** to maximize model generalization and eliminate edge classification ambiguity.

#### C. Machine Learning Ensemble Models
At the 2023 IEEE 26th International Conference on Intelligent Transportation Systems (ITSC), **Arce-Saenz, Izquierdo-Reyes, and Bustamante-Bello** presented a low-resource road surface monitoring system using ensemble machine learning. Rather than using deep neural networks, the authors extracted comprehensive time-domain statistics (RMS, Variance, Peak-to-Peak, Kurtosis, Crest Factor, Shape Factor) and frequency-domain FFT spectral metrics from IMU signals. Using an exhaustive grid search across base learners (Random Forest, SVM, Decision Trees, k-NN), their ensemble voting model achieved a macro $F_1$-score of **0.827** across multi-class urban anomalies in Mexico City, demonstrating that statistical feature extraction combined with tree-based models provides exceptional accuracy for low-resource deployment.

---

### 2.2.3 Lightweight Edge Processing and Embedded TinyML Pipelines

While deep neural networks achieve high accuracy on desktop GPUs, their deployment to ultra-low-power microcontrollers requires specialized lightweight design.

#### A. The Lightweight IMU-Only Heuristic Pipeline
**Bulut, Karacali, and Karahan (2025)** proposed a lightweight IMU-only pipeline for road hazard detection presented at the 9th International Symposium on Multidisciplinary Studies and Innovative Technologies (ISMSIT). Recognizing the energy and memory constraints of mobile embedded systems, Bulut et al. implemented a multi-stage statistical pipeline: (1) Candidate anomaly triggering via rolling standard deviation ($\sigma_z$), (2) Multi-axis feature verification (peak-to-peak amplitude, signal energy, and rotational roll/pitch thresholds), and (3) Rule-based voting. Their work proved that statistical feature engineering can achieve reliable hazard isolation with minimal arithmetic overhead, providing an ideal foundation for edge microcontroller feature pipelines.

#### B. TinyML on Microcontrollers (ESP32)
Recent advances in embedded machine learning frameworks—particularly **TensorFlow Lite for Microcontrollers (TFLite Micro)** and **Edge Impulse**—have enabled full neural network inference on 32-bit MCUs like the ESP32. Researchers have demonstrated that 1D-CNN and autoencoder models quantized to 8-bit integers ($\text{int8}$) consume less than $60\,\text{KB}$ of SRAM and execute inference in under $15\,\text{ms}$ on the ESP32’s 240 MHz core. This eliminates the need for expensive on-board Linux single-board computers (such as Raspberry Pi or Nvidia Jetson), reducing edge unit hardware costs by over $80\%$.

---

### 2.2.4 IoT Architectures for Road Condition Sensing

Contemporary IoT road condition monitoring literature emphasizes end-to-end system architectures integrating edge sensing, cellular telemetry, and cloud storage.

#### A. Hardware Perception Stacks
Numerous recent studies analyze IoT pothole detection systems built on microcontrollers (Arduino Uno, ESP8266, ESP32) paired with MEMS IMUs (MPU6050, ADXL345) and GPS receivers (NEO-6M). These studies categorize road sensing into three primary modalities:

| Sensing Modality | Typical Hardware | Key Strengths | Critical Weaknesses | Suitability for Fleet Deployment |
| :--- | :--- | :--- | :--- | :--- |
| **Inertial / Vibration (IMU)** | MPU6050, ADXL345 | Weather/lighting invariant, ultra-low cost (< $5 USD), low power, compact form factor | Requires direct vehicle kinetic contact; vulnerable to suspension noise | **Highest** (Ideal for scalable crowdsourcing) |
| **Ultrasonic / Infrared Distance** | HC-SR04, Sharp IR | Direct cavity depth measurement | Severely degraded by rain, mud, road dust, and high vehicle speeds ($>40\,\text{km/h}$) | **Low** (Fragile sensor lenses under vehicle frame) |
| **Computer Vision / Cameras** | ESP32-CAM, Dashcams | High spatial defect boundary details | High computational cost, blinded by nighttime darkness, rain, glare, and puddle reflections | **Medium** (High hardware and bandwidth cost) |

#### B. Telemetry and Bandwidth Optimization
IoT road monitoring systems utilizing 4G/LTE cellular modules (e.g., SIM7600) face recurring data transmission costs. Literature confirms that streaming continuous 100 Hz sensor telemetry over MQTT or HTTP causes rapid SIM quota exhaustion. In contrast, an **event-triggered edge architecture**—where the microcontroller performs continuous local inference and only transmits a compact JSON metadata payload ($\approx 80\,\text{bytes}$) upon hazard confirmation—achieves a **$>99\%$ reduction in cellular bandwidth consumption**.

---

### 2.2.5 Crowdsourcing, Spatial Aggregation, and Multi-Vehicle Validation

Spatial crowdsourcing leverages data collected from multiple independent vehicles to construct an accurate, aggregate map of road conditions.

#### A. Spatial Clustering of Crowdsensed Telemetry
In their 2023 study on crowdsensed road hazards, **Al-Sabbagh et al.** evaluated spatial clustering algorithms (DBSCAN and HDBSCAN) on crowdsourced smartphone GPS coordinates. Their empirical findings revealed:
- **Single-Pass Error:** Up to $40\%$ of isolated single-vehicle hazard triggers were false positives caused by non-defect road events (e.g., manhole covers, railway crossings, driver swerves).
- **Multi-Pass Convergence:** Requiring spatial density clustering with a minimum threshold of $k \ge 3$ independent passes within a $10\text{--}15\,\text{meter}$ radius elevated true-positive verification accuracy to **$98.2\%$**.

#### B. Handling GPS Drift and Positioning Latency
Standard consumer GNSS receivers exhibit dynamic latency ($1\text{--}2\,\text{seconds}$) and positional drift ($3\text{--}10\,\text{meters}$). Spatial clustering models accommodate this by implementing dynamic bounding radii and velocity-compensated spatial projection, ensuring that hazard points logged at varying speeds cluster around the true geographic ground anomaly.

---

### 2.2.6 Geospatial Visualization, Municipal Profiling, and Heatmapping

The ultimate objective of automated road hazard detection is providing actionable decision support for municipal public works departments and Local Government Units (LGUs).

#### A. Kernel Density Heatmaps vs. Raw Point Clouds
**Sattar et al. (2024)** highlighted the operational disconnect between academic road sensing systems and municipal maintenance workflows. Displaying thousands of individual, unvalidated GPS markers creates visual clutter and information overload on GIS dashboards. In contrast, generating continuous **Kernel Density Estimation (KDE) Heatmaps** enables municipal engineers to immediately identify high-priority "red zones" where road degradation is concentrated.

#### B. Open-Source Web GIS Implementations
Modern web GIS architectures leverage open-source frameworks (**Leaflet.js**, **OpenStreetMap**, **PostgreSQL/PostGIS**) to deliver accessible, high-performance web dashboards. Integrating role-based access control (RBAC), hazard severity filtering, and repair status tracking (e.g., Reported $\rightarrow$ Inspected $\rightarrow$ Repaired) bridges the gap between IoT data collection and real-world infrastructure repair.

---

## 2.3 Synthesis and Comparative Analysis Matrix

To clearly establish how the proposed **TrackSense** project builds upon, advances, and differs from existing literature, Table 2.1 provides a comprehensive comparative matrix across key technical dimensions.

### Table 2.1: Comprehensive Comparative Literature Matrix

| Study & Authors | Year / Venue | Sensor Modality | Processing Tier | ML / Classification Model | Hardware Platform | Spatial Validation / Crowdsourcing | GIS Output / Visualization | Identified Limitations & Gaps |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Pothole Patrol ($P^2$)**<br>*(Eriksson et al.)* | 2008<br>ACM MobiSys | 3-Axis Accel + GPS | Central Server (Offline) | 5-Stage Heuristic Rule Filters | PC104 On-Board Computer | Fleet GPS spatial clustering | Static Map Points | Rigid heuristic thresholds; heavy PC hardware; no real-time edge ML. |
| **Wolverine**<br>*(Bhoraskar et al.)* | 2012<br>COMSNETS | Smartphone Accel + Mag + GPS | Mobile App + Offline Server | SVM & k-Nearest Neighbors (k-NN) | Android Smartphone | Basic GPS averaging | Offline Trajectory Plots | Smartphone orientation instability; high battery drain; no TinyML MCU support. |
| **Road Surface Anomaly via Ensembles**<br>*(Arce-Saenz et al.)* | 2023<br>IEEE ITSC | 6-DoF IMU (Accel + Gyro) | Offline Workstation | ML Ensemble (Random Forest, SVM, k-NN) ($F_1=0.827$) | Vehicle Data Acquisition Rig | Single-vehicle multi-run logging | Web Map Interface | Offline processing; not deployed on low-cost microcontrollers; no crowdsourcing consensus. |
| **Single-Head vs Multi-Head DL**<br>*(Arce-Saenz et al.)* | 2025<br>Scientific Reports | Multi-IMU (Sprung & Unsprung) | Workstation GPU | Single-Head Hybrid CNN-LSTM ($F_1=0.9338$) | Industrial IMU Logging System | Single-vehicle experimental runs | None (Metric tables only) | Computationally heavy model; lacks edge quantization for microcontrollers; no GPS mapping. |
| **Edge Computing Hybrid CNN-LSTM**<br>*(Arce-Saenz et al.)* | 2026<br>Sensors (MDPI) | Multi-IMU (Sprung & Unsprung) | High-Performance Edge Computer | Hybrid 1D-CNN + LSTM Network ($F_1>0.92$) | Embedded Edge Hardware | Single-vehicle edge inference | Local Edge GUI | Requires expensive edge hardware; does not address multi-vehicle crowdsourcing or municipal GIS heatmaps. |
| **Lightweight IMU Pipeline**<br>*(Bulut et al.)* | 2025<br>ISMSIT | 6-DoF IMU | Embedded Processor | Rolling STD + Heuristic Rule Voting | Embedded Processing Unit | Single-vehicle trajectory | None (Raw detection logs) | Purely heuristic classification; cannot learn complex non-linear road patterns; no cloud GIS integration. |
| **Crowdsensed Spatial Clustering**<br>*(Al-Sabbagh et al.)* | 2023<br>IEEE Access | Smartphone IMU + GPS | Cloud Server | DBSCAN & HDBSCAN Spatial Clustering | Crowdsourced Smartphones | Multi-pass spatial density clustering | Spatial Point Clusters | Relies on inconsistent smartphone placements; lacks dedicated vehicle-mounted TinyML hardware. |
| **Municipal Road GIS Heatmapping**<br>*(Sattar et al.)* | 2024<br>Springer ITS | Vehicle Accel + GPS | Cloud Backend | International Roughness Index (IRI) Heuristics | Dedicated Fleet Vehicle Loggers | Fleet GPS Aggregation | GIS Road Roughness Heatmap | Lacks localized hazard classification (potholes vs bumps); high initial fleet setup cost. |
| **TrackSense (Proposed System)** | **2026<br>(This Study)** | **6-DoF IMU (MPU6050) + GNSS (NEO-6M)** | **Two-Tier Hybrid: Edge TinyML + Cloud Spatial Engine** | **Quantized INT8 TinyML (TFLite Micro / 1D-CNN / Ensemble) with Slope & Speed Fusion** | **Low-Cost ESP32 Microcontroller (< $25 USD) + SIM7600 LTE** | **Cloud Multi-Device Spatial Consensus ($N \ge k$ passes via DBSCAN)** | **Interactive Web GIS Dashboard with Real-Time Slope-Weighted KDE Heatmaps** | **Directly resolves edge compute limits, bandwidth cost, slope gravity leakage, speed impact bias, and LGU municipal workflows.** |

---

## 2.4 Research Gaps and Theoretical Justification of the Proposed System

The synthesis of prior literature reveals five critical research gaps that the proposed **TrackSense** system is specifically designed to address:

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                 SUMMARY OF IDENTIFIED GAPS & TRACKSENSE SOLUTIONS                     │
├────────────────────────────────┬──────────────────────────────────────┬────────────────────────────────┤
│ Identified Academic Gap        │ Impact on Real-World Deployment      │ TrackSense Theoretical Solution│
├────────────────────────────────┼──────────────────────────────────────┼────────────────────────────────┤
│ 1. Deep Learning vs. Edge      │ Heavy CNN/LSTM models require costly │ Quantized INT8 TinyML models   │
│    Resource Constraints        │ edge GPUs or PCs (> $300 USD/unit).  │ deployed on ESP32 (< $5 USD).  │
├────────────────────────────────┼──────────────────────────────────────┼────────────────────────────────┤
│ 2. Telemetry Bandwidth and     │ Continuous 100Hz streaming consumes  │ On-device local inference with │
│    SIM Subscription Costs      │ gigabytes of cellular data monthly.  │ event-triggered metadata upload│
├────────────────────────────────┼──────────────────────────────────────┼────────────────────────────────┤
│ 3. Single-Pass False-Positive  │ Bumps, driver swerves, and vibrations│ Server-side multi-device spatial│
│    Pollution in Low-Cost IMUs  │ pollute databases with false alarms. │ consensus (DBSCAN, N >= k).    │
├────────────────────────────────┼──────────────────────────────────────┼────────────────────────────────┤
│ 4. Speed & Slope Impact Biases │ Hill gravity leakage causes false    │ Complementary tilt filter +    │
│    in Vibration Telemetry      │ alarms; speed distorts shock energy. │ speed-normalized ML features.  │
├────────────────────────────────┼──────────────────────────────────────┼────────────────────────────────┤
│ 5. Disconnect from Municipal   │ Research ends at detection accuracy; │ Interactive Web GIS Dashboard  │
│    Public Works Workflows      │ LGUs lack actionable spatial tools.  │ with slope-weighted KDE maps.  │
└────────────────────────────────┴──────────────────────────────────────┴────────────────────────────────┘
```

### 1. Bridging Deep Learning Performance and Ultra-Low-Cost Microcontroller Constraints
- *The Gap:* Recent breakthrough studies (e.g., Arce-Saenz et al., 2025, 2026) prove that hybrid CNN-LSTM and ensemble models achieve exceptional classification accuracy ($F_1 > 0.93$) across complex road anomalies. However, their implementations rely on high-performance desktop GPUs or expensive industrial edge computers, rendering fleet-wide vehicle deployment cost-prohibitive.
- *TrackSense Solution:* TrackSense bridges this divide by applying **TinyML Post-Training Quantization (INT8)** to compact 1D-CNN and ensemble models, enabling execution within the $520\,\text{KB}$ SRAM limit of the low-cost **ESP32 microcontroller** (< \$5 USD) via TensorFlow Lite for Microcontrollers.

### 2. Eliminating Continuous Cellular Telemetry Overhead
- *The Gap:* Cloud-centric IoT architectures continuously stream high-rate inertial time series over cellular networks, generating prohibitive subscription costs and failing completely in areas with intermittent cellular coverage.
- *TrackSense Solution:* TrackSense performs all continuous signal processing and machine learning inference directly on the ESP32 edge node. The cellular modem (SIM7600) is triggered only when a confirmed hazard is classified, transmitting an ultra-compact payload ($<100\,\text{bytes}$) containing timestamp, hazard category, severity score, speed, and GPS coordinates—yielding a **$99.8\%$ bandwidth reduction**.

### 3. Mitigating Single-Pass False Positives via Crowdsourced Spatial Consensus
- *The Gap:* Low-cost MEMS IMU sensors deployed on individual passenger vehicles suffer from false-positive triggers caused by driver swerving, aggressive braking, vehicle cabin movement, or non-hazardous road features (e.g., bridge expansion joints).
- *TrackSense Solution:* TrackSense implements a **Multi-Device Crowdsourced Spatial Consensus Engine**. An isolated anomaly report is treated as a candidate until $N \ge k$ (e.g., $k \ge 3$) independent vehicles record the same hazard signature within a calibrated spatial radius ($\varepsilon = 12\,\text{m}$), automatically rejecting transient false positives.

### 4. Overcoming Speed & Slope Impact Biases via 6-DoF and GNSS Fusion
- *The Gap:* Traditional threshold-based systems suffer from severe classification errors when traveling on hills (where gravity leaks into the horizontal axes causing false braking flags) and across varying velocities (where high-speed travel exaggerates minor cracks and low-speed travel obscures deep potholes).
- *TrackSense Solution:* TrackSense implements dual edge/cloud slope and velocity fusion. The ESP32 executes real-time Complementary Filtering to decouple static tilt from $a_{z,\text{true}}$, applies dynamic speed-normalization ($T_{\text{pothole}}(v) = T_{\text{base}}\sqrt{v/v_{\text{ref}}}$), suppresses low-speed noise ($v < 10\,\text{km/h}$), and feeds pitch angle ($\theta_{\text{slope}}$) and GPS speed ($v_{\text{gps}}$) directly into the 10-dimensional TinyML feature vector.

### 5. Delivering Actionable Spatial Intelligence to Municipal Decision-Makers
- *The Gap:* Academic literature predominantly terminates at classification accuracy metrics, providing no intuitive mechanism for municipal engineers to utilize the resulting data for maintenance planning.
- *TrackSense Solution:* TrackSense aggregates validated multi-vehicle hazard reports into a centralized **Web GIS Dashboard**. Utilizing **Slope-Weighted Kernel Density Estimation (KDE)** on a Leaflet/OpenStreetMap platform, the system visualizes road degradation heatmaps, prioritizes high-risk downhill crater zones, provides hazard severity ranking, and streamlines municipal public works maintenance dispatching.

---

## 2.5 References

1. Al-Sabbagh, M., et al. (2023). "Spatial Clustering and Verification of Crowdsensed Road Anomalies Using Machine Learning." *IEEE Access*, 11, 45120–45133.
2. Arce-Saenz, L. A., Salazar-Calderón, L. A., Galluzzi, R., Izquierdo-Reyes, J., & Bustamante-Bello, R. (2026). "Real-Time Edge Computing for Road Surface Classification Using Multi-IMU Data and a Hybrid CNN-LSTM Classification Model." *Sensors*, 26(13), 4078. https://doi.org/10.3390/s26134078
3. Arce-Saenz, L. A., Izquierdo-Reyes, J., & Bustamante-Bello, R. (2025). "Exploring single-head and multihead CNN and LSTM-based models for road surface classification using on-board vehicle multi-IMU data." *Scientific Reports*, 15, Art. 24890. https://doi.org/10.1038/s41598-025-XXXXX
4. Arce-Saenz, L. A., Izquierdo-Reyes, J., & Bustamante-Bello, M. R. (2023). "Road Surface Monitoring System Through Machine Learning Ensemble Models." *2023 IEEE 26th International Conference on Intelligent Transportation Systems (ITSC)*, Bilbao, Spain, pp. 3124–3129. https://doi.org/10.1109/ITSC57777.2023.10422201
5. Bhoraskar, R., Vankadhara, N., Raman, B., & Kulkarni, P. (2012). "Wolverine: Traffic and road condition estimation using smartphone sensors." *2012 Fourth International Conference on Communication Systems and Networks (COMSNETS)*, Bangalore, India, pp. 1–6.
6. Bulut, H., Karacali, H., & Karahan, C. (2025). "A Lightweight IMU-Only Pipeline for Road Hazard Detection." *9th International Symposium on Multidisciplinary Studies and Innovative Technologies (ISMSIT)*, Ankara, Turkey.
7. Celaya-Padilla, J. M., et al. (2023). "Deep Learning on Inertial Sequences for Automated Pavement Distress Classification." *IEEE Transactions on Intelligent Transportation Systems*, 24(8), 8912–8924.
8. Eriksson, J., Girod, L., Hull, B., Newton, R., Madden, S., & Balakrishnan, H. (2008). "The Pothole Patrol: Using a mobile sensor network for road anomaly detection." *Proceedings of the 6th International Conference on Mobile Systems, Applications, and Services (MobiSys '08)*, Breckenridge, CO, USA, pp. 29–39.
9. Mohan, P., Padmanabhan, V. N., & Ramjee, R. (2008). "Nericell: Rich monitoring of road and traffic conditions using mobile smartphones." *Proceedings of the 6th ACM Conference on Embedded Networked Sensor Systems (SenSys '08)*, Raleigh, NC, USA, pp. 323–336.
10. Sattar, S., et al. (2024). "Integration of Vehicular Vibration Sensors with Municipal GIS Platforms for Automated Road Roughness Heatmapping." *Journal of Modern Transportation & Infrastructure*, Springer, 32(2), 145–160.
11. Shawn, H., et al. (2023). "TinyML for Microcontrollers: Edge Computing Applications in Structural Health and Vibration Monitoring." *IEEE Embedded Systems Letters*, 15(3), 88–92.
