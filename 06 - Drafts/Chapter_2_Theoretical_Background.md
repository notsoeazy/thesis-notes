---
title: "Chapter 2: Theoretical Background and Conceptual Framework"
authors: ["TrackSense Research Team"]
date: 2026-08-20
tags:
  - thesis/chapter-2
  - theoretical-background
  - conceptual-framework
  - vehicle-dynamics
  - incline-kinematics
  - dsp-filtering
  - tinyml
  - crowdsourcing
  - gis-heatmaps
type: draft
status: publication-ready
---

# CHAPTER 2: THEORETICAL BACKGROUND AND CONCEPTUAL FRAMEWORK

---

## 2.1 Theoretical Framework

The development of an automated, edge-intelligent, and crowdsourced road surface monitoring system spans multiple engineering and computing disciplines: vehicle suspension dynamics, inertial kinematics and slope physics, digital signal processing (DSP), machine learning and deep learning, embedded TinyML edge computing, spatial crowdsensing, and Geographic Information Systems (GIS). This section establishes the fundamental mathematical and physical principles underpinning each component of the proposed system.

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

When a vehicle traverses a road surface defect, kinetic energy is transferred from the pavement profile through the tire and suspension to the vehicle chassis. 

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

#### A. Microcontroller Architecture & Constraints (ESP32)
The ESP32 microcontroller features:
- **Processor:** Dual-Core 32-bit Xtensa LX6 CPU operating at up to $240\,\text{MHz}$,
- **Memory:** $520\,\text{KB}$ internal SRAM ($~320\,\text{KB}$ available for user applications) and $4\,\text{MB}$ SPI Flash,
- **Peripherals:** Hardware $I^2C$, SPI, UART, and integrated Wi-Fi/Bluetooth.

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

## 2.2 Conceptual Framework

**Proposed TrackSense End-to-End Operational Pipeline:**

1. **Sensing & Incline Orientation:** IMUs mounted on the vehicle's unsprung mass stream 6-axis motion at 100 Hz; concurrent GPS receiver polls ground speed ($v_{\text{gps}}$) and coordinates. A real-time Complementary Filter estimates vehicle pitch ($\theta_{\text{slope}}$) and roll ($\phi_{\text{roll}}$), decoupling static gravity to isolate true dynamic vertical road impact acceleration ($a_{z,\text{true}}$).
2. **Speed-Conditioned Preprocessing:** Dynamic speed thresholding scales trigger sensitivities based on $T(v) = T_{\text{base}}\sqrt{v/v_{\text{ref}}}$, while low speeds ($v < 10\,\text{km/h}$) are suppressed to prevent false triggers during traffic creep or engine idling.
3. **Sliding Window Feature Extraction:** Fixed-duration window segments extract time-domain statistics and pitch/speed parameters into a 10-dimensional input feature vector $\mathbf{F}$.
4. **On-Device TinyML Inference:** A quantized 8-bit integer ($\text{int8}$) model executes inference locally on the ESP32 microcontroller in $<15\,\text{ms}$, outputting discrete hazard classifications (Pothole, Speed Bump, Uneven Road, Crack, Smooth Road).
5. **Event-Driven Telemetry:** Confirmed hazards trigger the SIM7600 LTE cellular modem to transmit a compact JSON payload ($<100\,\text{bytes}$) containing timestamp, geolocation, speed, slope, and hazard classification.
6. **Crowdsourced Spatial Validation:** A server-side DBSCAN clustering engine aggregates incoming reports within an $\varepsilon = 12\,\text{m}$ radius, verifying clusters once $N \ge 3$ independent vehicle passes confirm the defect.
7. **Slope-Weighted GIS Heatmapping:** Validated clusters are weighted by their composite severity ($S_{\text{composite}} = S_{\text{raw}} \cdot w_{\text{slope}}$) and rendered onto an interactive Leaflet/OpenStreetMap dashboard to prioritize high-risk downhill crater repairs for municipal public works crews.
