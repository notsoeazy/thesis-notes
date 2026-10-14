---
title: "Bulut et al. (2025) - A Lightweight IMU-Only Pipeline for Road Hazard Detection"
authors:
  - Hasan Bulut
  - Huseyin Karacali
  - Cagla Karahan
publication_year: 2025
journal_conference: IEEE ISMSIT 2025
doi_url: 10.1109/ISMSIT67332.2025.11268251
tags:
  - research/paper
  - literature-review
  - imu/dsp
status: analyzed
---

# Bulut et al. (2025) - A Lightweight IMU-Only Pipeline for Road Hazard Detection

## Paper Overview & Abstract Summary
This paper proposes a modular, 4-stage IMU-only pipeline for lightweight road hazard detection and classification (bumps vs. potholes vs. normal driving). Evaluated on the Khandakar et al. (2024) vehicular accelerometer dataset, the pipeline achieves high overall hazard detection performance (**Precision: 0.91, Recall: 0.71, F1-Score: 0.80, Normal Driving Specificity: 0.91**), significantly outperforming classical baselines (Z-THRESH $k\sigma$ and rolling STDEV). 

However, the authors identify a key limitation: fine-grained classification between bumps and potholes among matched hazards achieved only **50% accuracy** due to overlapping acceleration signatures and single-channel magnitude scalarization.

---

## Key Methodology & Pipeline Architecture

```mermaid
flowchart TD
    StageA[Stage A: Candidate Detection<br/>Rolling STD 0.3s + MAD Threshold<br/>Gating: Peak >= 1.4g, Swing >= 2.6g] --> StageB[Stage B: Window Enlargement & Feature Extraction<br/>Full Window + Core Region >25% Peak<br/>Amplitude, Shape, Skewness, Energy]
    StageB --> StageC[Stage C: Rule-Based Classification<br/>Confidence-Weighted Voting<br/>Skewness, Polarity Ratio, Time Asymmetry]
    StageC --> StageD[Stage D: Evaluation<br/>IoU >= 0.10 Matching against Ground Truth]
```

### Stage Details
1. **Stage A (Anomaly Candidate Detection):**
   - Calculates 3D acceleration magnitude $a(t) = \sqrt{x^2+y^2+z^2}$ and subtracts 2-second median baseline.
   - Computes rolling standard deviation ($rstd$) over sliding window $W_m = 0.30\text{ s}$ ($\sim 30$ samples at 100 Hz).
   - Dynamic threshold: $\theta = \text{median}(rstd) + 2 \times \text{MAD}(rstd)$.
   - Merges candidate regions with gaps $\le 0.20\text{ s}$ and filters durations outside $[0.12\text{ s}, 1.20\text{ s}]$.
   - Applies peak ($\ge 1.4g$), swing ($\ge 2.6g$), and $1.0\text{ s}$ cooldown gating.

2. **Stage B (Feature Extraction):**
   - Enlarges candidate window by padding $\max(0.15\text{ s}, 0.5 \times \text{length})$.
   - Extracts features over full window and "core region" ($|a(t)| > 25\%$ of peak): Peak, Trough, Swing, Full Width Half Maximum (FWHM), Skewness, Kurtosis, Rise/Fall Times, RMS, $L_1$ Energy, Jerk RMS.

3. **Stage C (Lightweight Classification):**
   - Uses confidence-weighted voting based on **Skewness** (+0.42 median for Bumps vs. -0.37 for Potholes), **Polarity Ratio**, and **Time Asymmetry**.

4. **Stage D (IoU Evaluation):**
   - Evaluates predictions using segment-wise Intersection-over-Union ($\text{IoU} \ge 0.10$).

---

## Performance Benchmark Comparison

| Method / Model | Hazard Recall | Normal Specificity (F1) | Overall Hazard F1 | Bump vs Pothole Classification Accuracy |
| :--- | :--- | :--- | :--- | :--- |
| **Z-THRESH ($k\sigma=0.5$)** | 0.14 | Low | 0.21 | 1.0 (Only detected 14% of samples) |
| **Rolling STDEV** | 0.86 (Bumps only) | Low | 0.64 | 0.00 (Missed 100% of potholes) |
| **Bulut et al. (2025)** | **0.71** | **0.91** | **0.80** | **50%** (Bottleneck) |

---

## Critical Limitations Identified in the Paper
1. **Scalar Acceleration Magnitude ($a(t)$):** Taking the magnitude $\sqrt{x^2+y^2+z^2}$ destroys the signed vertical direction (drop vs. rise), making potholes and bumps look structurally similar in positive magnitude space.
2. **Candidate Fragmentation:** Potholes with post-impact wheel/suspension ringing produced up to 10 fragmented candidate windows per single event.
3. **50% Classification Bottleneck:** Rule-based skewness voting failed on shallow potholes or varying vehicle speeds, achieving random-chance (50%) accuracy.

---

## Actionable Strategy: How TrackSense Will Improve Upon Bulut et al. (2025)

1. **Preserve Signed 3D Vector & Gyro Orientation ($a_{z, \text{true}}$):**
   - Unlike Bulut et al. who collapse signals into unsigned magnitude $a(t)$, TrackSense uses Gyro-backed Complementary/Kalman filtering to extract true signed vertical acceleration $a_{z, \text{true}}$.
   - This retains the initial negative drop signature of potholes versus the initial positive rise signature of bumps.

2. **Speed-Compensated Cooldown & Merging ($W_{\text{cooldown}}(v)$):**
   - Utilize GPS speed $v$ to scale the cooldown window dynamically, preventing suspension ringing from fragmenting a single pothole into multiple candidates.

3. **Hybrid Edge Classifier (Stage A Rule + Stage C Edge ML):**
   - Replace simple skewness voting in Stage C with a lightweight Decision Tree / Random Forest (trained on signed Z-peak, Gyro Pitch Rate, and vehicle speed) deployable on ESP32 via TensorFlow Lite for Microcontrollers.

4. **Cloud-Side Spatial Aggregation (PostGIS DBSCAN):**
   - Multi-vehicle spatial clustering will aggregate repeated passes over the same GPS coordinates to correct edge misclassifications and push detection accuracy $>95\%$.

---

## Related Notes
- [[Research Paper Index]]
- [[Signal Processing & Filtering Methods]]
- [[Road Hazard Classification Criteria]]
- [[TrackSense System Overview]]
- [[Dashboard & Index]]
