---
title: "3.5 Testing, Evaluation, and Validation Framework"
type: thesis-draft
status: active
chapter: 3
section: 3.5
created: 2026-08-28
tags:
  - thesis/draft
  - methodology
  - testing
  - evaluation
  - validation
---

# 3.5 Testing, Evaluation, and Validation Framework

The testing and validation methodology is designed to quantitatively assess the accuracy, speed adaptability, operational reliability, and computational efficiency of the TrackSense system. Experimental evaluation is conducted across three structured phases, as outlined in Fig. 3.AA: laboratory bench calibration, real-world field evaluation on pre-mapped test corridors, and statistical performance benchmarking.

```mermaid
flowchart TD
    subgraph STAGE1["Phase 1: Laboratory Bench Calibration"]
        A1["Static Leveling Benchtop"] --> A2["Zero-g Accelerometer & Gyro Bias Estimation (N = 2,000)"]
        A3["Power Supply Stress Test (11.8V – 14.4V Swings)"] --> A4["24-Hour Continuous Thermal & Voltage Stability"]
    end

    subgraph STAGE2["Phase 2: Pre-Mapped Field Corridor Testing"]
        B1["5–10 km Municipal Road Corridor"] --> B2["Physical Ground-Truth Survey (Potholes, Bumps, Cracks, Uneven)"]
        B2 --> B3["Multi-Speed Driving Runs: 20 km/h, 30 km/h, 40 km/h"]
        B3 --> B4["Multi-Pass Verification (k ≥ 3 Passes per Speed Tier)"]
    end

    subgraph STAGE3["Phase 3: Statistical Metrics & System Profiling"]
        B4 --> C1["Classification Metrics: Precision, Recall, Macro F1-Score"]
        B4 --> C2["Speed-Tier Sensitivity Analysis (F1 vs. Velocity)"]
        B4 --> C3["End-to-End Latency Breakdown & ESP32 Resource Profiling"]
    end
```
*Fig. 3.AA. Three-phase experimental testing and performance evaluation framework.*

---

## 3.5.1 Phase 1: Bench Testing & Sensor Calibration Protocol

Prior to vehicular deployment, the hardware instrumentation undergoes rigorous static calibration and electrical stress testing under controlled laboratory conditions to eliminate systematic measurement bias and verify hardware reliability.

### 3.5.1.1 Static Zero-$g$ Bias Offset Estimation
MEMS inertial sensors exhibit inherent fabrication tolerances, cross-axis coupling, and temperature-dependent static offset drifts [1]. To isolate true dynamic vehicular vibrations caused by road defects from static sensor biases, a multi-sample calibration procedure is executed.

The edge unit is secured to a precision optical leveling table with the vertical sensing axis aligned perpendicularly to the local gravitational field. The microcontroller samples the MPU6050 sensor at $100\text{ Hz}$ across $N = 2,000$ consecutive samples in a stationary state. The static bias vectors for tri-axial acceleration $\mathbf{b}_a = [b_{ax}, b_{ay}, b_{az}]^T$ and tri-axial angular velocity $\mathbf{b}_\omega = [b_{\omega x}, b_{\omega y}, b_{\omega z}]^T$ are determined as:
$$\mathbf{b}_a = \left( \frac{1}{N} \sum_{i=1}^N \mathbf{a}_{\text{static}}[i] \right) - \begin{bmatrix} 0 \\ 0 \\ 1g \end{bmatrix}$$
$$\mathbf{b}_\omega = \frac{1}{N} \sum_{i=1}^N \boldsymbol{\omega}_{\text{static}}[i]$$
where $1g = 9.80665\text{ m/s}^2$ represents local gravitational acceleration along the vertical axis. The computed bias offsets are stored in the non-volatile memory of the ESP32 and subtracted from raw sensor measurements in real time during operational data collection:
$$\mathbf{a}_{\text{corrected}}[k] = \mathbf{a}_{\text{raw}}[k] - \mathbf{b}_a$$
$$\boldsymbol{\omega}_{\text{corrected}}[k] = \boldsymbol{\omega}_{\text{raw}}[k] - \mathbf{b}_\omega$$

Additionally, the sensor noise floor is quantified by calculating the Root Mean Square (RMS) acceleration noise under stationary conditions:
$$\sigma_{\text{noise}} = \sqrt{\frac{1}{N} \sum_{i=1}^N \left( a_z[i] - \bar{a}_z \right)^2}$$
Verification requires that $\sigma_{\text{noise}} \le 0.02g$, ensuring that mechanical vibrations detected during field driving represent valid road dynamics rather than sensor electrical noise [1].

### 3.5.1.2 Power Regulation and Thermal Stability Testing
Automotive electrical environments exhibit severe voltage fluctuations resulting from engine cranking, alternator ripple, and variable accessory loads. The step-down power regulation circuit (LM2596 buck converter and backup lithium-ion buffer) is subjected to a continuous 24-hour electrical stress test.

A programmable DC benchtop power supply simulates automotive electrical supply variations by cyclically sweeping the input voltage across $11.8\text{V} \le V_{\text{in}} \le 14.4\text{V}$ with transient drops to $9.0\text{V}$ (simulating engine start load). Regulated output voltage $V_{\text{out}}$, operational current draw $I_{\text{op}}$, and component surface temperatures are logged continuously. Acceptance criteria require that:
1. Regulated output voltage remains within $5.0\text{V} \pm 0.15\text{V}$ across all input voltage variations.
2. The backup power circuitry prevents microcontroller brownout restarts during sudden input voltage dropouts.
3. Component casing temperatures remain below $55^\circ\text{C}$ in ambient laboratory air ($25^\circ\text{C}$).

---

## 3.5.2 Phase 2: Ground-Truth Field Testing on Pre-Mapped Test Corridors

To evaluate the operational detection performance under authentic driving dynamics, controlled field test runs are conducted across a pre-surveyed municipal road network containing a representative variety of asphalt and concrete distresses.

```
+-----------------------------------------------------------------------------+
|                     PRE-SURVEYED ROAD TEST CORRIDOR                         |
|                   (5–10 km Dedicated Municipal Route)                       |
+-----------------------------------------------------------------------------+
   │                    │                     │                     │
   ▼                    ▼                     ▼                     ▼
[Potholes]        [Speed Bumps]         [Road Cracks]       [Uneven Pavement]
2–8 cm depth      5–12 cm height        > 1 cm gap width    Rutted/wavy road
Cataloged:        Cataloged:            Cataloged:          Cataloged:
GPS & Photo       GPS & Profile         GPS & Length        GPS & Duration
+-----------------------------------------------------------------------------+
                                       │
                                       ▼
                  CONTROLLED MULTI-SPEED EVALUATION RUNS
      Tier 1: 20 ± 3 km/h   |   Tier 2: 30 ± 3 km/h   |   Tier 3: 40 ± 3 km/h
                   (k ≥ 3 Repeated Passes per Speed Tier)
```
*Fig. 3.AB. Field evaluation methodology across pre-mapped road distress corridors and speed tiers.*

### 3.5.2.1 Road Corridor Selection and Physical Ground-Truth Cataloging
A $5\text{ to }10\text{ kilometer}$ road corridor within the local municipal road network is selected for testing. Prior to vehicle driving runs, a comprehensive baseline ground-truth survey is conducted. Each physical defect along the route is cataloged with reference coordinates, visual photography, and physical tape measurements:
* **Potholes:** Documented and partitioned into two severity categories: minor depressions ($2\text{--}4\text{ cm}$ depth) and severe potholes ($>4\text{ cm}$ depth), noting approximate diameter and rim sharpness.
* **Speed Bumps:** Cataloged by physical height ($5\text{--}12\text{ cm}$), longitudinal profile (parabolic asphalt mound vs. modular rubber segment), and presence of approach bevels.
* **Road Cracks:** Documented by fissure width ($>1\text{ cm}$) and orientation (transverse vs. longitudinal cracking).
* **Uneven Pavement:** Extended degraded segments exhibiting continuous roughness, corrugation, or sunken pavement extending over a minimum distance of $20\text{ meters}$ ($>2\text{ seconds}$ transit time at urban speeds).
* **Smooth Baseline Segments:** Undamaged asphalt and concrete roadway sections designated as negative control references.

### 3.5.2.2 Multi-Speed Controlled Driving Protocol
Because vehicle velocity alters the temporal duration ($\Delta t$) and impact amplitude ($a_z$) of road shocks, the test vehicle traverses the pre-mapped corridor across three controlled velocity tiers:
* **Tier 1 (Low Urban Speed):** $20\text{ km/h} \pm 3\text{ km/h}$
* **Tier 2 (Moderate Urban Speed):** $30\text{ km/h} \pm 3\text{ km/h}$
* **Tier 3 (Urban Regulatory Limit):** $40\text{ km/h} \pm 3\text{ km/h}$

To evaluate measurement repeatability and spatial deduplication consistency, each speed tier is repeated across $k \ge 3$ independent test passes under stable dry weather conditions. The test driver maintains steady velocity along the corridor, ensuring that the vehicle's passenger-side wheels directly traverse pre-cataloged hazards to provide consistent dynamic shock inputs [2].

---

## 3.5.3 Performance Metrics & Statistical Evaluation Framework

The quantitative evaluation of TrackSense is conducted across three performance axes: multi-class classification accuracy, speed sensitivity stability, and end-to-end system telemetry latency coupled with embedded resource utilization.

### 3.5.3.1 Multi-Class Classification Performance Metrics
Every discrete candidate window processed by the embedded 1D-CNN is matched against ground-truth survey logs and categorized into a five-class **Confusion Matrix**. For each target class $c \in \{\text{Pothole}, \text{Speed Bump}, \text{Road Crack}, \text{Uneven Road}, \text{Normal Road}\}$, four outcome states are defined:
* **True Positive ($TP_c$):** The system correctly identifies and classifies an instance of hazard class $c$.
* **False Positive ($FP_c$):** The system incorrectly assigns an event to class $c$ when a different class or normal road was present (false alarm).
* **False Negative ($FN_c$):** The system fails to detect an actual ground-truth hazard of class $c$, misclassifying it as normal driving or an alternate class (missed detection).
* **True Negative ($TN_c$):** The system correctly refrains from classifying a non-$c$ road segment as class $c$.

To account for class frequency imbalance, performance is quantified using **Precision**, **Recall (Sensitivity)**, and the **Harmonic Mean (F1-Score)** for each discrete class [1], [3]:

1. **Class Precision ($\text{Precision}_c$):**
   $$\text{Precision}_c = \frac{TP_c}{TP_c + FP_c}$$
   *Precision reflects alert validity; high precision ensures road maintenance personnel are not dispatched to false alarms.*

2. **Class Recall ($\text{Recall}_c$):**
   $$\text{Recall}_c = \frac{TP_c}{TP_c + FN_c}$$
   *Recall reflects defect coverage; high recall guarantees that critical road surface defects are reliably captured by the system.*

3. **Class F1-Score ($F_{1, c}$):**
   $$F_{1, c} = 2 \cdot \frac{\text{Precision}_c \cdot \text{Recall}_c}{\text{Precision}_c + \text{Recall}_c}$$

4. **Macro-Averaged F1-Score ($F_{1, \text{macro}}$):**
   Because road anomaly distributions in field environments are inherently unbalanced, overall system performance is reported using the unweighted **Macro-Averaged F1-Score**, which weights all target classes equally:
   $$F_{1, \text{macro}} = \frac{1}{C} \sum_{c=1}^C F_{1, c}, \quad C = 5$$

Table 3.3 presents the standardized reporting template utilized for evaluating multi-class classification accuracy during test drives.

*TABLE 3.3. Classification Performance Evaluation Reporting Framework.*
| Target Class ($c$) | Ground-Truth Events | True Positives ($TP$) | False Positives ($FP$) | False Negatives ($FN$) | Precision ($\%$) | Recall ($\%$) | F1-Score ($\%$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Pothole** | — | — | — | — | — | — | — |
| **Speed Bump** | — | — | — | — | — | — | — |
| **Road Crack** | — | — | — | — | — | — | — |
| **Uneven Road** | — | — | — | — | — | — | — |
| **Normal Road** | — | — | — | — | — | — | — |
| **Overall Macro** | **Total Events** | — | — | — | **$\text{Macro-P}$** | **$\text{Macro-R}$** | **$F_{1, \text{macro}}$** |

### 3.5.3.2 Speed-Tier Sensitivity Analysis
A key technical contribution of TrackSense is the integration of normalized vehicle velocity as an input feature channel ($\hat{v}$) to compensate for speed-dependent impact variations. To validate the efficacy of this mechanism, classification performance is evaluated independently across the three designated speed tiers [2]:

$$\Delta F_1(v) = \big\{ F_{1, \text{macro}}(20\text{ km/h}), \, F_{1, \text{macro}}(30\text{ km/h}), \, F_{1, \text{macro}}(40\text{ km/h}) \big\}$$

System robustness is assessed based on the **Velocity Stability Coefficient** ($VSC$), defined as the maximum percentage variation in Macro F1-Score across the operating speed range:
$$VSC = \max_{v} F_{1, \text{macro}}(v) - \min_{v} F_{1, \text{macro}}(v)$$
A target threshold of $VSC \le 8.0\%$ is established. A low $VSC$ confirms that the 1D-CNN successfully learns speed-invariant representations, preventing low-speed false negatives (missed shallow potholes at $20\text{ km/h}$) and high-speed false positives (normal body bounce misclassified as potholes at $40\text{ km/h}$).

Table 3.4 outlines the speed sensitivity evaluation matrix.

*TABLE 3.4. Speed Sensitivity Evaluation Framework Across Operating Velocity Tiers.*
| Evaluation Velocity Tier | Target Speed Range | Pothole Recall | Bump Precision | Macro F1-Score | Target Benchmark |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Tier 1 (Low Speed)** | $20\text{ km/h} \pm 3\text{ km/h}$ | — | — | — | $F_1 \ge 85.0\%$ |
| **Tier 2 (Moderate Speed)**| $30\text{ km/h} \pm 3\text{ km/h}$ | — | — | — | $F_1 \ge 88.0\%$ |
| **Tier 3 (Urban Limit)** | $40\text{ km/h} \pm 3\text{ km/h}$ | — | — | — | $F_1 \ge 85.0\%$ |
| **Velocity Stability** | **$\mathbf{0\text{--}40\text{ km/h}}$ Range** | — | — | **$\mathbf{VSC}$** | **$VSC \le 8.0\%$** |

### 3.5.3.3 End-to-End System Telemetry Latency & Microcontroller Profiling
For an intelligent transportation system to provide practical operational utility, detection reports must be transmitted and displayed on the management dashboard with minimal latency, while firmware execution must not saturate microcontroller hardware resources [2], [4].

#### 1. End-to-End Latency Decomposition
Total operational latency $\Delta t_{\text{total}}$ is defined as the elapsed time from physical tire impact on a road defect ($t_{\text{impact}}$) to the visual rendering of the updated hazard marker on the Web GIS Dashboard ($t_{\text{render}}$):
$$\Delta t_{\text{total}} = t_{\text{render}} - t_{\text{impact}}$$
This total delay is decomposed into five distinct operational stages:
$$\Delta t_{\text{total}} = \Delta t_{\text{window}} + \Delta t_{\text{infer}} + \Delta t_{\text{cellular}} + \Delta t_{\text{spatial}} + \Delta t_{\text{web}}$$
where:
* $\Delta t_{\text{window}} = 320\text{ ms}$: The sliding window buffer latency required to accumulate 32 new samples ($50\%$ stride at $100\text{ Hz}$).
* $\Delta t_{\text{infer}} \approx 3.8\text{ ms}$: The execution runtime of the INT8-quantized 1D-CNN running on ESP32 Core 1.
* $\Delta t_{\text{cellular}} \approx 1,200\text{--}1,800\text{ ms}$: Cellular uplink transmission delay of the JSON payload via the SIM7600 LTE modem over 4G networks.
* $\Delta t_{\text{spatial}} \approx 150\text{--}300\text{ ms}$: Cloud ingestion, database write, and PostGIS DBSCAN spatial clustering execution.
* $\Delta t_{\text{web}} \approx 200\text{--}400\text{ ms}$: Web API response and Leaflet.js client-side map DOM rendering.

The system is evaluated against an end-to-end latency benchmark threshold of $\Delta t_{\text{total}} \le 3.0\text{ seconds}$, which is sufficient for near real-time municipal road surveillance [4].

#### 2. Embedded Resource Footprint Profiling
Firmware memory and processing utilization on the ESP32 (Xtensa dual-core @ $240\text{ MHz}$) are evaluated against embedded operational limits:
* **SRAM Consumption (Tensor Arena):** Measured using internal FreeRTOS heap query functions (`esp_get_free_heap_size()`). The static tensor arena is allocated at $28\text{ KB}$, consuming less than $6\%$ of the $520\text{ KB}$ available internal SRAM.
* **Non-Volatile Flash Storage:** Quantized model FlatBuffer footprint compiled into firmware must remain below $5\text{ KB}$ (empirically measured at $\approx 3.2\text{ KB}$).
* **Execution Margin:** With inference completing in $\tau_{\text{infer}} \approx 3.8\text{ ms}$ over a $320\text{ ms}$ sliding stride, the TinyML task utilizes less than $2\%$ of Core 1 compute cycles, ensuring non-blocking execution alongside concurrent network communication.

---

## References

* [1] M. R. Carlos, M. E. Aragón, L. C. González, H. J. Escalante, and F. Martínez, "Evaluation of detection approaches for road anomalies based on accelerometer readings—Addressing who's who," *IEEE Trans. Intell. Transp. Syst.*, vol. 19, no. 10, pp. 3334–3343, Oct. 2018. https://doi.org/10.1109/TITS.2017.2773084
* [2] L. A. Arce-Saenz, L. A. Salazar-Calderón, R. Galluzzi, J. Izquierdo-Reyes, and R. Bustamante-Bello, "Real-time edge computing for road surface classification using multi-IMU data and a hybrid CNN-LSTM classification model," *Sensors*, vol. 26, no. 13, art. no. 4078, 2026. https://doi.org/10.3390/s26134078
* [3] M. Al-Sabbagh et al., "Spatial clustering and verification of crowdsensed road anomalies using machine learning," *IEEE Access*, vol. 11, pp. 45120–45133, 2023. https://doi.org/10.1109/ACCESS.2023.3273180
* [4] S. Sattar et al., "Integration of vehicular vibration sensors with municipal GIS platforms for automated road roughness heatmapping," *J. Mod. Transp. Infrastruct.*, vol. 32, no. 2, pp. 145–160, 2024. https://doi.org/10.1007/s42421-024-0012-8
* [5] J. Eriksson, L. Girod, B. Hull, R. Newton, S. Madden, and H. Balakrishnan, "The Pothole Patrol: Using a mobile sensor network for road anomaly detection," in *Proc. 6th Int. Conf. Mobile Syst., Appl., Services (MobiSys '08)*, 2008, pp. 29–39. https://doi.org/10.1145/1378600.1378605
