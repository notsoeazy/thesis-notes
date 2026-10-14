# In-Text Citation Renumbering Cheat Sheet

> **TrackSense Thesis Project: Chapters 1, 2, and 3**  
> *Quick reference mapping for transitioning per-chapter in-text citations to the unified global IEEE numbering scheme.*

## Renumbering Overview & Rules of Thumb
1. **Chapter 1:** Reordered to match strictly chronologic first in-text appearance: **DPWH ROCOND manual** is cited first in paragraph 1 and is designated **`[1]`**; **WHO Global Status Report** is cited in paragraph 1 for road fatalities and is designated **`[2]`**. Subsequent sources (`[3]` Arya et al., `[4]` Loprencipe & Zoccali, `[5]` UN SDG 9, `[6]` UN SDG 11) follow in exact sequential order.

2. **Chapter 2:** Uniform **`+6` offset** across all 30 references (`[old] -> [old + 6]`). For example, `[1]` becomes `[7]`, `[10]` becomes `[16]`, and `[30]` becomes `[36]`.
3. **Chapter 3:** 18 citations map into Chapter 2's global range (`[7]`–`[36]`), while the 9 new methodology-specific citations map cleanly to `[37]` through `[45]`.

---

## Chapter 1: In-Text Citation Renumbering Cheat Sheet

| Old Citation (in Ch 1 Sources) | New Unified Citation | Source Author / Standard | Key Topic / Publication Title | In-Text Context & Editorial Notes |
|:---:|:---:|:---|:---|:---|
| `[2]` | **`[1]`** | Department of Public Works and Highways (DPWH) | *Road Condition and Inventory Survey Manual (ROCOND)* | **First cited in Section 1.1** for municipal pavement distresses, sub-base water damage, and LGU inspection procedures. |
| `[1]` | **`[2]`** | World Health Organization (WHO) | *Global Status Report on Road Safety 2023* | **Cited in Section 1.1** for global traffic fatalities (1.19M annually) and crash risk factors. |
| `[3]` | **`[3]`** | D. Arya et al. (2021) | *Deep learning-based road damage detection and classification...* | Cited in Section 1.1 for computer vision road damage detection. |
| `[4]` | **`[4]`** | G. Loprencipe & P. Zoccali (2017) | *Use of accelerometers in mobile devices to evaluate...* | Cited in Section 1.1 for mobile vibration sensing on pavements. |
| `[5]` | **`[5]`** | United Nations (2015) | *Goal 9: Build resilient infrastructure...* | Cited in Section 1.3 for resilient municipal infrastructure alignment. |
| `[6]` | **`[6]`** | United Nations (2015) | *Goal 11: Make cities and human settlements inclusive...* | Cited in Section 1.3 for safe, sustainable urban mobility alignment. |

> **Important Chapter 1 Editorial Note:** In `Bin/Chapter 1.pdf`, the Sources section listed WHO as `[1]` and DPWH as `[2]`, but the text cited DPWH in the very first sentence. Under IEEE standards, the source cited first must be numbered `[1]`. Reordering DPWH to `[1]` and WHO to `[2]` perfectly aligns the text with standard IEEE chronological appearance order.

### Chapter 1 In-Text Citation Pattern Replacements
In `Chapter 1.pdf`, multi-citations are written inside single brackets (e.g., `[X, Y]`):
- `...municipal transportation networks [1]` $
ightarrow$ **`[1]`** (DPWH ROCOND `[1]`)
- `...sub-base deterioration [1]` $
ightarrow$ **`[1]`** (DPWH ROCOND `[1]`)
- `...sudden lane deviations [2, 3]` $
ightarrow$ **`[1], [2]`** (DPWH `[1]` + WHO road fatalities `[2]`)
- `...fatalities reported annually [2]` $
ightarrow$ **`[2]`** (WHO report `[2]`)
- `...pedestrians [2]` $
ightarrow$ **`[2]`** (WHO report `[2]`)
- `...monitor road conditions [1, 4]` $
ightarrow$ **`[1], [4]`** (DPWH manual `[1]` + Loprencipe vibration `[4]`)
- `...inherently subjective [4]` $
ightarrow$ **`[4]`** (Loprencipe & Zoccali `[4]`)
- `...accident has occurred [1]` $
ightarrow$ **`[1]`** (DPWH maintenance framework `[1]`)
- `...crews are dispatched [1, 4]` $
ightarrow$ **`[1], [4]`** (DPWH manual `[1]` + Loprencipe `[4]`)
- `...vision-based systems and vibration-based sensor networks [3, 5]` $
ightarrow$ **`[3], [4]`** (Arya vision `[3]` + Loprencipe vibration `[4]`)
- `...privacy concerns regarding image capture [3, 5]` $
ightarrow$ **`[3], [4]`** (Arya vision `[3]` + Loprencipe vibration `[4]`)
- `...detect physical tire-impact dynamics [5]` $
ightarrow$ **`[4]`** (Loprencipe & Zoccali `[4]`)
- `...ambient lighting conditions [5]` $
ightarrow$ **`[4]`** (Loprencipe & Zoccali `[4]`)
- `...remote cloud backends over cellular networks [5]` $
ightarrow$ **`[4]`** (Loprencipe & Zoccali `[4]`)
- `...increases cloud storage costs[5]` $
ightarrow$ **`costs [4]`** (Loprencipe & Zoccali `[4]`)
- `...vehicle body roll during sharp turns [1, 5]` $
ightarrow$ **`[1], [4]`** (DPWH anomalies `[1]` + Loprencipe vibration `[4]`)
- `...directly on an embedded microcontroller prior to cloud transmission [1]` $
ightarrow$ **Remove `[1]`** (Research gap statement)
- `...Wi-Fi telemetry [1]` and `...dashboard [1]` $
ightarrow$ **Remove `[1]`** (Authors' own TrackSense system)
---

## Chapter 2: In-Text Citation Renumbering Cheat Sheet

> **Quick Rule:** Chapter 2 uses a strict offset of **`+6`** (`new = old + 6`).

| Old Citation | New Unified Citation | Author / Organization | Standard / Paper Title | Section Introduced |
|:---:|:---:|:---|:---|:---|
| `[1]` | **`[7]`** | ASTM International | *Standard Practice for Roads and Parking Lots Pavement Condition Index Surveys* | 2.1.1 |
| `[2]` | **`[8]`** | T. D. Gillespie | *Fundamentals of Vehicle Dynamics* | 2.1.2 |
| `[3]` | **`[9]`** | Z. Li, W. Yu, and X. Cui | *Online classification of road roughness conditions with vehicle unsprung mass acceleration by sliding time window* | 2.1.2 |
| `[4]` | **`[10]`** | SAE International | *Vehicle Dynamics Terminology* | 2.1.2 |
| `[5]` | **`[11]`** | R. Mahony, T. Hamel, and J.-M. Pflimlin | *Nonlinear complementary filters on the special orthogonal group* | 2.1.4 |
| `[6]` | **`[12]`** | AASHTO | *A Policy on Geometric Design of Highways and Streets* | 2.1.4 |
| `[7]` | **`[13]`** | P. M. Harikrishnan and V. P. Gopi | *Vehicle vibration signal processing for road surface monitoring* | 2.1.5 |
| `[8]` | **`[14]`** | J. M. Celaya-Padilla et al. | *Deep learning on inertial sequences for automated pavement distress classification* | 2.1.5 |
| `[9]` | **`[15]`** | B. Hofmann-Wellenhof, H. Lichtenegger, and J. Collins | *Global Positioning System: Theory and Practice* | 2.1.5 |
| `[10]` | **`[16]`** | M. R. Carlos et al. | *Evaluation of detection approaches for road anomalies based on accelerometer readings—Addressing who's who* | 2.1.5 |
| `[11]` | **`[17]`** | S. Kiranyaz et al. | *1D convolutional neural networks and applications: A survey* | 2.1.8 |
| `[12]` | **`[18]`** | B. Jacob et al. | *Quantization and training of neural networks for efficient integer-arithmetic-only inference* | 2.1.9 |
| `[13]` | **`[19]`** | S. A. R. Zaidi et al. | *Unlocking edge intelligence through tiny Machine Learning (TinyML)* | 2.1.9 |
| `[14]` | **`[20]`** | P. Warden and D. Situnayake | *TinyML: Machine Learning with TensorFlow Lite on Arduino and Ultra-Low-Power Microcontrollers* | 2.1.9 |
| `[15]` | **`[21]`** | M. Ester, H.-P. Kriegel, J. Sander, and X. Xu | *A density-based algorithm for discovering clusters in large spatial databases with noise* | 2.1.10 |
| `[16]` | **`[22]`** | M. Al-Sabbagh et al. | *Spatial clustering and verification of crowdsensed road anomalies using machine learning* | 2.1.10 |
| `[17]` | **`[23]`** | S. Sattar et al. | *Integration of vehicular vibration sensors with municipal GIS platforms for automated road roughness heatmapping* | 2.1.10 |
| `[18]` | **`[24]`** | TDK InvenSense | *ICM-20948 Automotive/Industrial 9-Axis MotionTracking Device Product Specification* | 2.2 |
| `[19]` | **`[25]`** | u-blox AG | *NEO-M8: u-blox M8 Concurrent GNSS Modules Data Sheet* | 2.2 |
| `[20]` | **`[26]`** | Espressif Systems | *ESP32-WROOM-32 Datasheet* | 2.2 |
| `[21]` | **`[27]`** | National Marine Electronics Association (NMEA) | *Standard for Interfacing Marine Electronic Devices* | 2.2 |
| `[22]` | **`[28]`** | A. Daud et al. | *Edge computing-enabled road condition monitoring: System development and evaluation* | 2.3 |
| `[23]` | **`[29]`** | L. A. Arce-Saenz et al. (2026) | *Real-time edge computing for road surface classification using multi-IMU data and a hybrid CNN-LSTM classification model* | 2.3 |
| `[24]` | **`[30]`** | J. Eriksson et al. (Pothole Patrol) | *The Pothole Patrol: Using a mobile sensor network for road anomaly detection* | 2.3 |
| `[25]` | **`[31]`** | P. Mohan, V. N. Padmanabhan, and R. Ramjee | *Nericell: Rich monitoring of road and traffic conditions using mobile smartphones* | 2.3 |
| `[26]` | **`[32]`** | R. Bhoraskar et al. | *Wolverine: Traffic and road condition estimation using smartphone sensors* | 2.3 |
| `[27]` | **`[33]`** | G. Baldini, R. Giuliani, and F. Geib | *On the application of time frequency convolutional neural networks to road anomalies' identification with accelerometers and gyroscopes* | 2.3 |
| `[28]` | **`[34]`** | C. Wu et al. | *An automated machine-learning approach for road pothole detection using smartphone sensor data* | 2.3 |
| `[29]` | **`[35]`** | V. Surblys et al. | *Accelerometer-based pavement classification for vehicle dynamics analysis using neural networks* | 2.3 |
| `[30]` | **`[36]`** | L. A. Arce-Saenz et al. (2025) | *Exploring single-head and multi-head CNN and LSTM-based models for road surface classification using on-board vehicle multi-IMU data* | 2.3 |

### Chapter 2 Multi-Citation Replacement Cheatsheet
Both comma-separated (`[X], [Y]`) and space-separated (`[X] [Y]`) formats appear in Chapter 2:
- `[2], [4]` $
ightarrow$ **`[8], [10]`** (Quarter-car mass & SAE coordinate frame)
- `[2], [3]` $
ightarrow$ **`[8], [9]`** (Unsprung mass inertia & tire stiffness dynamics)
- `[2], [3], [4]` $
ightarrow$ **`[8]–[10]`** (Suspension kinematics & degrees of freedom)
- `[4], [10]` $
ightarrow$ **`[10], [16]`** (Kinematic maneuvers vs true surface distresses)
- `[7], [8]` or `[7] [8]` $
ightarrow$ **`[13], [14]`** (Signal filtering & dynamic feature extraction)
- `[8], [10]` $
ightarrow$ **`[14], [16]`** (Speed normalization & vehicle velocity effects)
- `[10], [11]` $
ightarrow$ **`[16], [17]`** (Carlos velocity effects & Kiranyaz 1D-CNN survey)
- `[12] [13]` or `[12], [13]` $
ightarrow$ **`[18], [19]`** (Jacob PTQ quantization & Zaidi TinyML)
- `[12], [13], [14]` $
ightarrow$ **`[18]–[20]`** (INT8 quantization, Zaidi TinyML, & Warden TFLM)
- `[15], [16]` $
ightarrow$ **`[21], [22]`** (Ester DBSCAN & Al-Sabbagh deduplication)
- `[16], [17]` $
ightarrow$ **`[22], [23]`** (Al-Sabbagh deduplication & Sattar GIS)
- `[15], [16], [17]` $
ightarrow$ **`[21]–[23]`** (DBSCAN spatial clustering & municipal GIS verification)
- `[18], [19]` $
ightarrow$ **`[24], [25]`** (ICM-20948 IMU & NEO-M8 GNSS sensor hardware)
- `(Daud et al., 2023)` in Section 2.3 $
ightarrow$ **`Daud et al. [28]`**
- `(Arce-Saenz et al., 2026)` in Section 2.3 $
ightarrow$ **`Arce-Saenz et al. [29]`**
- `(Carlos et al., 2018)` in Section 2.3 $
ightarrow$ **`Carlos et al. [16]`**
- `(Al-Sabbagh et al., 2023)` in Section 2.3 $
ightarrow$ **`Al-Sabbagh et al. [22]`**
---

## Chapter 3: In-Text Citation Renumbering Cheat Sheet

| Old Citation | New Unified Citation | Author / Standard | Source Title / Topic | Section Introduced |
|:---:|:---:|:---|:---|:---|
| `[1]` | **`[24]`** | TDK InvenSense | *ICM-20948 Automotive/Industrial 9-Axis MotionTracking Device Product Specification* | 3.1.1 |
| `[2]` | **`[25]`** | u-blox AG | *NEO-M8: u-blox M8 Concurrent GNSS Modules Data Sheet* | 3.1.1 |
| `[3]` | **`[30]`** | J. Eriksson et al. (Pothole Patrol) | *The Pothole Patrol: Using a mobile sensor network for road anomaly detection* | 3.1.1 |
| `[4]` | **`[37]`** | A. Mednis et al. | *Real time pothole detection using Android smartphones with accelerometers* | 3.1.1 |
| `[5]` | **`[13]`** | P. M. Harikrishnan and V. P. Gopi | *Vehicle vibration signal processing for road surface monitoring* | 3.1.1 |
| `[6]` | **`[16]`** | M. R. Carlos et al. | *Evaluation of detection approaches for road anomalies based on accelerometer readings—Addressing who's who* | 3.1.1 |
| `[7]` | **`[36]`** | L. A. Arce-Saenz et al. (2025) | *Exploring single-head and multi-head CNN and LSTM-based models for road surface classification using on-board vehicle multi-IMU data* | 3.1.1 |
| `[8]` | **`[28]`** | A. Daud et al. | *Edge computing-enabled road condition monitoring: System development and evaluation* | 3.1.1 |
| `[9]` | **`[34]`** | C. Wu et al. | *An automated machine-learning approach for road pothole detection using smartphone sensor data* | 3.1.1 |
| `[10]` | **`[14]`** | J. M. Celaya-Padilla et al. | *Deep learning on inertial sequences for automated pavement distress classification* | 3.1.1 |
| `[11]` | **`[38]`** | A. Aguilar-González and A. Medina Santiago | *CNN-based road event detection using multiaxial vibration and acceleration signals* | 3.1.2 |
| `[12]` | **`[29]`** | L. A. Arce-Saenz et al. (2026) | *Real-time edge computing for road surface classification using multi-IMU data and a hybrid CNN-LSTM classification model* | 3.1.2 |
| `[13]` | **`[39]`** | D. P. Kingma and J. Ba | *Adam: A method for stochastic optimization* | 3.1.2 |
| `[14]` | **`[40]`** | G. King and L. Zeng | *Logistic regression in rare events data* | 3.1.2 |
| `[15]` | **`[41]`** | R. Kohavi | *A study of cross-validation and bootstrap for accuracy estimation and model selection* | 3.1.2 |
| `[16]` | **`[42]`** | M. Sokolova and G. Lapalme | *A systematic analysis of performance measures for classification tasks* | 3.1.2 |
| `[17]` | **`[18]`** | B. Jacob et al. | *Quantization and training of neural networks for efficient integer-arithmetic-only inference* | 3.1.3 |
| `[18]` | **`[20]`** | P. Warden and D. Situnayake | *TinyML: Machine Learning with TensorFlow Lite on Arduino and Ultra-Low-Power Microcontrollers* | 3.1.3 |
| `[19]` | **`[19]`** | S. A. R. Zaidi et al. | *Unlocking edge intelligence through tiny Machine Learning (TinyML)* | 3.1.3 |
| `[20]` | **`[7]`** | ASTM International | *Standard Practice for Roads and Parking Lots Pavement Condition Index Surveys* | 3.1.4 |
| `[21]` | **`[12]`** | AASHTO | *A Policy on Geometric Design of Highways and Streets* | 3.1.4 |
| `[22]` | **`[43]`** | ISO/IEC Standard 20922 | *Information Technology — Message Queuing Telemetry Transport (MQTT) v3.1.1* | 3.1.4 |
| `[23]` | **`[21]`** | M. Ester, H.-P. Kriegel, J. Sander, and X. Xu | *A density-based algorithm for discovering clusters in large spatial databases with noise* | 3.1.5 |
| `[24]` | **`[22]`** | M. Al-Sabbagh et al. | *Spatial clustering and verification of crowdsensed road anomalies using machine learning* | 3.1.5 |
| `[25]` | **`[44]`** | ISO Standard 2631-1 | *Mechanical Vibration and Shock — Evaluation of Human Exposure to Whole-Body Vibration* | 3.1.5 |
| `[26]` | **`[23]`** | S. Sattar et al. | *Integration of vehicular vibration sensors with municipal GIS platforms for automated road roughness heatmapping* | 3.1.5 |
| `[27]` | **`[45]`** | R. W. Sinnott | *Virtues of the Haversine* | 3.1.5 |

### Chapter 3 Multi-Citation Replacement Cheatsheet
In `Chapter 3.pdf`, adjacent citations frequently appear as space-separated brackets (`[X] [Y]`). The IEEE standard comma-separated and sorted equivalents are:
- `[1], [2]` $
ightarrow$ **`[24], [25]`** (ICM-20948 IMU & NEO-M8 GNSS module)
- `[3] [5]` $
ightarrow$ **`[13], [30]`** (Harikrishnan filtering `[13]` & Eriksson Pothole Patrol `[30]`)
- `[3], [4]` $
ightarrow$ **`[30], [37]`** (Pothole Patrol `[30]` & Mednis real-time pothole `[37]`)
- `[6] [7]` $
ightarrow$ **`[16], [36]`** (Carlos speed invariance `[16]` & Arce-Saenz 2025 CNN-LSTM `[36]`)
- `[6] [8]` $
ightarrow$ **`[16], [28]`** (Carlos speed invariance `[16]` & Daud edge computing `[28]`)
- `[7] [12]` $
ightarrow$ **`[29], [36]`** (Arce-Saenz 2026 `[29]` & Arce-Saenz 2025 `[36]`)
- `[8] [12]` $
ightarrow$ **`[28], [29]`** (Daud edge computing `[28]` & Arce-Saenz 2026 `[29]`)
- `[17] [18]` $
ightarrow$ **`[18], [20]`** (Jacob PTQ quantization `[18]` & Warden TinyML `[20]`)
- `[18] [19]` $
ightarrow$ **`[19], [20]`** (Zaidi TinyML `[19]` & Warden TinyML `[20]`)
- `[20], [21]` $
ightarrow$ **`[7], [12]`** (ASTM D6433 `[7]` & AASHTO Geometric Design `[12]`)
- `[23] [24]` or `[23], [24]` $
ightarrow$ **`[21], [22]`** (Ester DBSCAN `[21]` & Al-Sabbagh deduplication `[22]`)
- `[25], [26], [27]` $
ightarrow$ **`[23], [44], [45]`** (Sattar GIS `[23]`, ISO 2631-1 `[44]`, Sinnott Haversine `[45]`)
- `[6] [7] [12]` $
ightarrow$ **`[16], [29], [36]`** (Carlos `[16]`, Arce-Saenz 2026 `[29]`, Arce-Saenz 2025 `[36]`)
- `[6] [10] [11]` $
ightarrow$ **`[14], [16], [38]`** (Celaya-Padilla `[14]`, Carlos `[16]`, Aguilar-González `[38]`)
- `[13]–[16]` $
ightarrow$ **`[39]–[42]`** (Adam `[39]`, King & Zeng `[40]`, Kohavi CV `[41]`, Sokolova metrics `[42]`)
- `[17], [18], [19]` $
ightarrow$ **`[18]–[20]`** (Jacob `[18]`, Zaidi `[19]`, Warden `[20]`)
- `[5], [6], [7], [8], [9], [10], [11], [12]` in Table 3.1 $
ightarrow$ **`[13], [14], [16], [28], [29], [34], [36], [38]`** (All 8 literature benchmark models)