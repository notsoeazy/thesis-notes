---
title: "Evaluation of Data Representation Techniques for Vibration Based Road Surface Condition Classification"
authors:
  - "E. Raslan"
  - "Mohammed F. Alrahmawy"
  - "Y. A. Mohammed"
  - "A. S. Tolba"
publication_year: 2024
journal_conference: "Scientific Reports (Nature Portfolio), Vol. 14, Art. 11620"
doi_url: "https://doi.org/10.1038/s41598-024-61757-1"
tags:
  - research/paper
  - literature-review
  - deep-learning
  - cnn
  - lstm
  - data-representation
  - wavelet-transform
  - data-augmentation
  - synthetic-data
  - 4-class-taxonomy
status: read
---

# Evaluation of Data Representation Techniques for Vibration Based Road Surface Condition Classification

## Paper Overview & Abstract Summary
Published in *Nature Scientific Reports* (May 2024), this study systematically investigates vibration-based road condition monitoring using vehicle-mounted sensors and compares diverse data representation techniques (time domain, frequency domain, and time–frequency domain) to classify pavement surfaces into a **four-class taxonomy: Normal road surface, Potholes, Bad road surface, and Speedbumps**. 

Addressing severe natural class imbalance (where real driving yields 86% normal roads and <1% potholes), the authors design an empirical time-series data augmentation strategy (class-tailored rolling windowing and temporal resampling) and benchmark 1D-CNN, 2D-CNN, and LSTM architectures. The study culminates in a hybrid frequency/time-frequency neural network achieving **93.4% average accuracy**, while demonstrating that 1D-CNNs provide superior computational parameter efficiency over recurrent models for edge deployment.

---

## Key Methodology & Hardware Setup
- **Processing Unit:** Raspberry Pi 4 serving as the central onboard compute node.
- **Inertial Sensors:** InvenSense MPU-9250 9-DoF IMU capturing triaxial linear acceleration ($a_x, a_y, a_z$) and triaxial angular velocity ($\omega_x, \omega_y, \omega_z$).
- **GNSS Module:** u-blox Neo-6M GPS logging location at 1 Hz.
- **Sampling Frequency:** Raw accelerometer sampled at 1 kHz; IMU telemetry collected at ~14 ms intervals (~71.4 Hz).
- **Sensor Placement:** Sprung mass (vehicle dashboard/cabin), evaluated additionally on the external Passive Vehicular Sensors (PVS) benchmark dataset.
- **Segmentation Strategy:** Location-bounded windows formed by 1-second GPS timestamps (yielding up to 74 IMU samples per window), resampled via linear interpolation to a uniform 74-timestep sequence ($74 \times 6$ feature tensor).

---

## Signal Processing & Multi-Domain Representations
The authors systematically evaluate feature representations across three signal domains:
1. **Time Domain:** Raw and resampled multivariate time series ($74 \times 6$).
2. **Frequency Domain:** Fast Fourier Transform (FFT) magnitude spectra ($38 \times 6$), capturing dominant resonance frequencies of vehicular vibration.
3. **Time–Frequency Domain:**
   - **Discrete Wavelet Transform (DWT):** Single-level DWT using Daubechies 4 (`db4`) wavelet, decomposing signals into Approximation Coefficients ($CA$, low-frequency trends, $40 \times 6$) and Detail Coefficients ($CD$, high-frequency transients, $40 \times 6$). Evaluated standalone, concatenated ($80 \times 6$), and stacked ($40 \times 12$).
   - **Continuous Wavelet Transform (CWT):** Morlet wavelet generating 2D scalogram images ($74 \times 74 \times 6$) for 2D-CNN classification.

---

## Handling Class Imbalance & Synthetic / Time-Series Augmentation
In natural driving conditions, the raw dataset exhibited extreme class skew:
- **Normal road:** 86.0% (1,048 samples)
- **Bad road surface:** 10.5% (56 samples)
- **Speed bumps:** 2.7% (69 samples)
- **Potholes:** 0.7% (2 samples)

When trained on raw imbalanced data, baseline LSTM models completely collapsed, classifying 100% of anomalies as "Normal Road" (0% recall on potholes and speed bumps). To solve this without requiring hazardous stunt driving over potholes, the authors introduced an empirical data augmentation pipeline:
1. **Continuous Segment Grouping:** Contiguous anomaly runs were isolated into class-homogeneous sub-arrays.
2. **Temporal Interpolation & Oversampling:** Applied `TimeSeriesResampler` to double the size of minority groups while enforcing uniform sequence length factors.
3. **Rolling Window Augmentation with Class-Specific Overlap Strides:** Applied sliding window segmentation across minority classes using distinct fractional overlaps (dense overlap for extreme minority potholes, moderate overlap for speed bumps and bad roads). This synthetically scaled minority instances:
   - Potholes expanded from **2 to 149 subsequences**
   - Speed bumps expanded from **69 to 492 subsequences**
   - Bad road expanded from **56 to 633 subsequences**
   - Normal road undersampled from **1,048 to 831 subsequences**
4. **Validation:** This balanced sequence set allowed both CNN and LSTM models to achieve $>90\%$ precision and recall on minority hazard classes.

---

## Experimental Results & Model Comparison
Across 5-fold cross-validation:
- **Time Domain:** 1D-CNN achieved **85.9% accuracy** (macro F1: 86.48%), outperforming LSTM (83.43% accuracy).
- **Frequency Domain (FFT):** 1D-CNN achieved **90.7% accuracy** (macro F1: 91.09%), demonstrating that spectral peaks sharply differentiate impulsive potholes from periodic corrugations.
- **Time–Frequency Domain (DWT Stacked):** LSTM achieved **88.41% accuracy**, while 1D-CNN achieved 85.32%.
- **Proposed Dual-Branch Hybrid:** Combined FFT (1D-CNN) and DWT stacked (LSTM) to achieve **93.4% accuracy** (Normal: 95.7% F1, Pothole: 94.8% F1, Speed bump: 92.5% F1, Bad road: 90.5% F1).
- **Computational Efficiency (Table 9):**
  - **1D-CNN:** 34,756 to 42,436 parameters (~1.78M to 2.39M FLOPs).
  - **LSTM:** 69,636 to 72,708 parameters (~1,276 to 1,528 FLOPs).
  - **2D-CNN (CWT):** 64,132 parameters (17.88M FLOPs).
  - **Proposed Hybrid:** 150,020 parameters (1.87M FLOPs).
  *Key Finding:* 1D-CNN models provide substantially smaller parameter footprints than recurrent architectures, making them significantly better suited for memory-constrained edge hardware.

---

## Deep Comparison: Raslan et al. (2024) vs. Arce-Sáenz et al. (2023–2026) vs. TrackSense

| Dimension | Raslan et al. (2024) | Arce-Sáenz et al. (2023, 2025, 2026) | TrackSense (Proposed System) |
| :--- | :--- | :--- | :--- |
| **Taxonomy** | **4 Classes:** Normal, Pothole, Speed Bump, Bad Road Surface | **4–6 Classes:** Asphalt, Pothole, Speed Bump, Patches/Cobblestone | **Consolidated 4 Classes:** Normal, Pothole, Speed Bump, Bad Road Surface |
| **Data Scarcity & Augmentation** | **Empirical Signal Augmentation:** Class-tailored rolling window overlap, `TimeSeriesResampler` | **Physics Simulation:** Quarter-Car Simulation (QCS) 2nd-order ODE dynamic modeling | **Hybrid Strategy:** Cites physics QCS (Arce-Sáenz) & empirical rolling-window oversampling (Raslan) |
| **Sensor Placement** | **Sprung Mass Only** (Dashboard/Interior cabin) | **Multi-IMU:** Sprung (Chassis) + Unsprung (Wheel assembly) | **Dual Unsprung Knuckle Mounting** (Left & Right Front Steering Knuckles) |
| **Windowing Method** | **Temporal (Time-Based):** 1.0 s GPS window, resampled to 74 samples | **Temporal (Time-Based):** Fixed 1.0 s / 0.64 s sliding time windows | **Distance-Based Spatial Windowing:** Fixed $L = 3.2\text{ m}$, $\Delta s = 5\text{ cm}$, $N = 64$ points |
| **Edge Hardware Target** | Raspberry Pi 4 (Single-Board Linux Computer, Quad-core Cortex-A72) | Workstation GPU / High-end Edge Embedded Board | **ESP32-S3 Microcontroller** (Xtensa LX7 @ 240 MHz, 512 KB SRAM, Vector SIMD) |
| **Model Architecture** | Dual-Branch Hybrid (1D-CNN + LSTM, 150k params) | Hybrid CNN-LSTM / Multi-head CNN | **Single-Head 1D-CNN** with INT8 Quantization via `esp-nn` hardware acceleration |
| **Post-Processing & Telemetry** | Offline evaluation; video ground truth | Edge inference logging; offline GIS | **Edge-to-Cloud Pipeline:** MQTT $\to$ PostGIS Spatial Deduplication $\to$ PWA Proximity Alerts |

---

## Key Insights & Takeaways for TrackSense Thesis Revisions

1. **Academic Peer-Reviewed Justification for 4-Class Taxonomy:**
   - Raslan et al. provides authoritative, recent (2024) precedent in *Nature Scientific Reports* proving that a consolidated 4-class taxonomy (Normal, Pothole, Speed Bump, Bad Road Surface) achieves superior classification stability ($>93\%$ accuracy) over brittle, fine-grained taxonomies.
   - This directly reinforces TrackSense's consolidation of cracks, joints, corrugations, and rutting into a unified "Bad Road Surface / Uneven Road" category.

2. **Crucial Precedent for Synthetic Data & Time-Series Augmentation Literature:**
   - Both Arce-Sáenz (QCS numerical modeling) and Raslan et al. (rolling window oversampling with class-specific fractional strides) prove that **raw road vibration data is severely imbalanced (<1% potholes)** and will cause deep neural networks to collapse to the majority class unless deliberate data generation and augmentation are performed.
   - In Chapter 2 (Sections 2.1.12 & 2.3), TrackSense can synthesize these two complementary methodologies: physics-based synthetic generation (Arce-Sáenz) and signal-space time-series augmentation/resampling (Raslan et al.).

3. **Validation of 1D-CNN Over Recurrent Architectures on Microcontrollers:**
   - Raslan et al.'s parameter breakdown shows 1D-CNNs require ~35k parameters compared to >70k for LSTMs. On resource-constrained microcontrollers like the ESP32-S3 (512 KB SRAM), 1D-CNNs with INT8 quantization execute in <15 ms using hardware SIMD (`esp-nn`), whereas recurrent LSTM cells incur excessive memory overhead and sequential execution bottlenecks.

4. **Critical Limitation of Temporal Windowing Solved by TrackSense:**
   - Raslan et al. resampled 1-second GPS windows into 74 time points. However, at $5\text{ km/h}$, 1 second covers only $1.39\text{ m}$ of pavement, while at $30\text{ km/h}$ it covers $8.33\text{ m}$. This velocity-induced spatial dilation dilutes sharp pothole impacts at higher speeds and introduces spatial variance into the learned representations.
   - TrackSense's **Distance-Based Spatial Windowing** ($L = 3.2\text{ m}$, $\Delta s = 5\text{ cm}$, $N = 64$) directly overcomes this limitation by integrating vehicle speed $s(t) = \int v dt$, ensuring an invariant spatial footprint across all vehicle velocities.

---

## Citations
- **IEEE Citation:**  
  `[46]` E. Raslan, M. F. Alrahmawy, Y. A. Mohammed, and A. S. Tolba, "Evaluation of data representation techniques for vibration based road surface condition classification," *Scientific Reports*, vol. 14, art. no. 11620, May 2024. doi: 10.1038/s41598-024-61757-1.
- **APA 7th Citation:**  
  Raslan, E., Alrahmawy, M. F., Mohammed, Y. A., & Tolba, A. S. (2024). Evaluation of data representation techniques for vibration based road surface condition classification. *Scientific Reports, 14*, Article 11620. https://doi.org/10.1038/s41598-024-61757-1
