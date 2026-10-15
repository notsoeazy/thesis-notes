# Chapter 3 Revision Plan — Part 2: Section 3.5 (Testing and Evaluation)

This plan details the revisions to be executed across Section 3.5 of Chapter 3, incorporating all user feedback, statistical rigor, and literature justifications for the testing methodology and quantitative benchmarks.

---

## 1. Scope & Core Objectives for Section 3.5

* **Focus Areas:** Subsections `3.5.1` (Calibration / Hardware Verification), `3.5.2` (Field Testing Protocol on Pre-Mapped Routes), and `3.5.3` (Quantitative Performance Metrics & Evaluation Criteria).
* **Excluded Areas:** Sections `3.2`, `3.3`, and `3.4` will **not** be modified.

---

## 2. Key Engineering Clarifications & Answers to User Queries

### A. Number of Field Passes (Why 5 Passes per Speed Band?)
* **Origin & Consistency with PDF:** In the current PDF baseline (Table 3.8), testing is structured around **5 repeated passes per speed band**.
* **Methodological Justification:**
  - In repeated-measures experimental design, a minimum of 5 independent trials over the same physical pavement section is required to calculate sample means ($\mu$) and standard deviations ($\sigma$) with statistical confidence.
  - With five $5\,\text{km/h}$ speed bands ($5\text{--}10$, $11\text{--}15$, $16\text{--}20$, $21\text{--}25$, $26\text{--}30\,\text{km/h}$), 5 passes per band yields a total of **25 evaluation runs** across the $2.5\,\text{km}$ pre-mapped survey route.
  - This provides sufficient repeated exposures across each cataloged defect (e.g., 5 passes $\times$ 5 potholes = 25 defect encounters per speed band; 125 total encounters across the 5 bands) to reliably evaluate per-class Precision, Recall, and False Alarm rates.

---

### B. Literature Justification for Target Benchmarks (Table 3.9)

#### 1. Classification Accuracy: Macro $F_1 \ge 0.88$
* **Why 0.88?**
  - **Carlos et al. (2018) [16] (*IEEE T-ITS*):** Evaluated supervised machine learning models on the public Pothole Lab dataset across fluctuating vehicle speeds ($20\text{--}60\,\text{km/h}$), establishing that well-regularized classifiers achieve macro $F_1$-scores between **$0.85\text{ and }0.92$**.
  - **Arce-Sáenz et al. (2025/2026) [29], [36] (*Sensors* & *Sci Rep*):** Deployed a multi-IMU 1D-CNN/LSTM road surface condition classifier on an instrumented vehicle running across 5 surface classes and achieved a weighted $F_1$-score of **$0.8751$** ($\approx 87.5\%$).
  - **Daud et al. (2023) [28]:** Demonstrated that embedded vehicular sensing on an ESP32 achieves classification and regression accuracies exceeding **$0.88$** on standardized highway corridors.
  - *Conclusion:* A target benchmark of **Macro $F_1 \ge 0.88$** across the 4 classes (*Normal Road*, *Pothole*, *Speed Bump*, *Corrugation*) aligns with peer-reviewed vehicular perception studies.

#### 2. Speed-Band Invariance: Variance $\le 3.0\%$
* **Why 3.0% Variance?**
  - **Carlos et al. (2018) [16]:** Proved that when classifiers do not incorporate velocity awareness, detection accuracy collapses by over $25\text{--}40\%$ when vehicle speed changes. In contrast, models that integrate speed normalization maintain performance within a tight variance band of **$2.5\%\text{--}4.0\%$** across speeds.
  - A maximum variance of **$\le 3.0\%$** across the five $5\,\text{km/h}$ speed bands proves that our distance-based spatial windowing and speed normalization successfully achieve velocity invariance.

#### 3. Edge Compute Latency: $\le 15.0\,\text{ms}$
* **Why 15 ms (Retaining the PDF's Established Metric)?**
  - **PDF Baseline:** The PDF already establishes **$\le 15.0\,\text{ms}$** as the target on-device inference latency on ESP32 Core 1.
  - **Literature Grounding:**
    - **TinyML Benchmarks (Warden & Situnayake [20], Zaidi et al. [19]):** Quantized INT8 1D-CNN models with $\approx 70\text{k}$ parameters running on $240\,\text{MHz}$ microcontrollers typically execute within **$8\text{ to }15\,\text{ms}$**.
    - **Arce-Sáenz et al. [29], [36]:** Reported an edge inference latency of **$4.05\,\text{ms}$** on an automotive PC.
  - **Real-Time Deadline Proof:**
    - At the maximum statutory speed of $30\,\text{km/h}$ ($8.33\,\text{m/s}$), the vehicle traverses the $1.6\,\text{m}$ spatial window stride in **$192\,\text{ms}$**.
    - An on-device inference latency of $\le 15.0\,\text{ms}$ consumes **less than $7.8\%$ of the available stride window**, guaranteeing that inference completes well before the next spatial window is ready, completely avoiding pipeline blocking or sample drops.

---

### C. Removed Benchmarks (Streamlining Table 3.9)
As directed by user feedback, the following items are permanently removed from Table 3.9:
1. **Spatial Localization (Haversine Distance):** Removed because GNSS coordinate drift is governed by u-blox hardware specs ($2.5\,\text{m}$ CEP) rather than our ML algorithm.
2. **Binary Anomaly Detection (Safety Net):** Removed to keep the evaluation focused cleanly on the primary 4-class multi-class Macro $F_1$.
3. **End-to-End Transmission Latency:** Removed because cellular transmission over 4G LTE depends on commercial telecom towers and external network conditions out of our control.
4. **Driver Proximity Alert Trigger Latency:** Removed from Chapter 3 evaluation criteria.

---

## 3. Detailed File Modification Tasks for Section 3.5

| File | Target Section | Key Modifications to Apply |
| :--- | :--- | :--- |
| [`3.5.1_Sensor_Calibration.md`](file:///home/notsoeazy/Documents/Thesis/Manuscript_Drafts/Chapter%203/3.5.1_Sensor_Calibration.md) | 3.5.1 Pre-Deployment Verification | Move benchtop leveling and gyro nulling to Chapter 2 Section 2.2. Reframe 3.5.1 as **Pre-Deployment In-Situ Sensor Verification** (in-vehicle bus scanning, $375\,\text{Hz}$ rate verification, and standstill Doppler zero-velocity check). |
| [`3.5.2_Ground_Truth_Field_Testing_on_Pre_Mapped_Routes.md`](file:///home/notsoeazy/Documents/Thesis/Manuscript_Drafts/Chapter%203/3.5.2_Ground_Truth_Field_Testing_on_Pre_Mapped_Routes.md) | 3.5.2 Field Testing Protocol | Update Table 3.8 to reflect the five $5\,\text{km/h}$ speed bands ($5\text{--}10$, $11\text{--}15$, $16\text{--}20$, $21\text{--}25$, $26\text{--}30\,\text{km/h}$) with 5 passes per band (25 passes total). Align pre-mapped inventory strictly with the 4 locked classes. |
| [`3.5.3_Quantitative_Performance_Metrics_and_Evaluation_Criteria.md`](file:///home/notsoeazy/Documents/Thesis/Manuscript_Drafts/Chapter%203/3.5.3_Quantitative_Performance_Metrics_and_Evaluation_Criteria.md) | 3.5.3 Evaluation Benchmarks | Streamline Table 3.9 to the 3 core metrics: (1) Macro $F_1 \ge 0.88$, (2) Speed-Band Invariance $\le 3.0\%$, (3) Edge Compute Latency $\le 15.0\,\text{ms}$. Add literature citations for each benchmark (Carlos et al. [16], Arce-Sáenz et al. [29], Daud et al. [28], Warden [20]). Remove Haversine error and cellular latency. |
