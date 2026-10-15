# Chapter 3 Revision Plan — Part 1: Section 3.1 (System's Model)

This plan details the revisions to be executed across Section 3.1 of Chapter 3, incorporating all user feedback, vehicle dynamics principles, and literature-backed design decisions.

---

## 1. Scope & Core Objectives for Section 3.1

* **Focus Areas:** Subsections `3.1` (Overview), `3.1.1` (Data Acquisition & Preprocessing), `3.1.2` (ML Model Training), `3.1.3` (Quantization & Deployment), `3.1.4` (Telemetry & Storage), and `3.1.5` (Web GIS Visualization).
* **Excluded Areas:** Sections `3.2`, `3.3`, and `3.4` will **not** be modified (handled by other team members).

---

## 2. Key Engineering Clarifications & Answers to User Queries

### A. 1D-CNN Architecture Selection & Literature Grounding
* **What architecture should we use?**
  * We will use the **2-Block 1D-CNN** topology already specified in Table 3.2:
    - **Input:** $[64 \times 13]$ spatial-kinematic tensor ($L = 3.2\,\text{m}$ span, 64 points at $\Delta s = 5\,\text{cm}$).
    - **Block 1:** Conv1D (32 filters, kernel size $k_w = 3$ or $5$, stride 1, 'same' padding, ReLU) $\rightarrow$ MaxPooling1D (pool size = 2). Output: `(None, 32, 32)`.
    - **Block 2:** Conv1D (64 filters, kernel size $k_w = 3$ or $5$, stride 1, 'same' padding, ReLU) $\rightarrow$ MaxPooling1D (pool size = 2) $\rightarrow$ Dropout ($p = 0.25$). Output: `(None, 16, 64)`.
    - **Classification Head:** Flatten (`1024` vector) $\rightarrow$ Dense (64 units, ReLU) $\rightarrow$ Dropout ($p = 0.25$) $\rightarrow$ Dense (**4 units**, Softmax).
* **Why is this 2-block design optimal for the ESP32-S3?**
  1. **Parameter & Flash Footprint:** With 4 classes, the output Dense layer has $64 \times 4 + 4 = 260$ parameters. The total model parameter count is exactly **73,348 parameters**. In INT8 quantized format, this requires only **$\approx 73.3\,\text{KB}$** of non-volatile NOR Flash.
  2. **Internal SRAM Budget:** The ESP32-S3 features $512\,\text{KB}$ of internal SRAM. The static Tensor Arena required for this 2-block model is **$< 45\,\text{KB}$**, leaving over $400\,\text{KB}$ of SRAM completely free for circular sensor buffers, FreeRTOS queues, and Wi-Fi stack operations.
  3. **Backed by Literature:**
     - **Raslan et al. (2024) [46] (*Nature Sci Rep*):** Demonstrated that a 1D-CNN with $\approx 35\text{k}\text{--}42\text{k}$ parameters achieves $90.7\%\text{--}93.4\%$ accuracy with tenfold fewer FLOPs ($1.78\,\text{M}$) than 2D-CNNs ($17.88\,\text{M}$) and half the parameter count of LSTMs ($72.7\,\text{k}$).
     - **Kiranyaz et al. (2021) [17]:** Established that 2 to 3 convolutional stages are the structural "sweet spot" for 1D vibration signals, extracting localized shock transients in early layers and compound event morphology in deeper layers without overfitting.
* **Literature Baseline Comparison (No Ad-Hoc Model Training):**
  - We will compare our 1D-CNN performance directly against published literature benchmarks (Raslan et al. [46], Arce-Sáenz et al. [29], Carlos et al. [16]) rather than training separate ad-hoc models.

---

### B. Operating Speed Envelope ($5\text{--}30\,\text{km/h}$) & $5\,\text{km/h}$ Speed Bands
* **Statutory Limit:** Standardized strictly on $5\text{ to }30\,\text{km/h}$ to reflect local urban statutory limits (RA 4136 and Naga City Ordinance No. 2019-099).
* **Five $5\,\text{km/h}$ Speed Bands:**
  1. Band 1: $5\text{--}10\,\text{km/h}$
  2. Band 2: $11\text{--}15\,\text{km/h}$
  3. Band 3: $16\text{--}20\,\text{km/h}$
  4. Band 4: $21\text{--}25\,\text{km/h}$
  5. Band 5: $26\text{--}30\,\text{km/h}$
* **How We Prove/Justify These Bands:**
  - *Kinematic Homogeneity:* In vehicle suspension dynamics (quarter-car model, Section 2.1.2), impulse duration scales as $T_{\text{impact}} \approx W_{\text{defect}} / v$. Within a narrow $\Delta v = 5\,\text{km/h}$ interval ($\approx 1.39\,\text{m/s}$), the wheel-hop impulse variance across identical surface geometry remains bounded, preventing intra-band spectral smearing.
  - *Statistical Verification:* Intra-band consistency is verified by testing whether the coefficient of variation ($CV = \sigma / \mu$) of peak vertical accelerations ($|a_z|$) across identical ground-truth defects remains stable ($CV < 8\%$) within each band, confirming that signal responses to road conditions do not drift drastically within any single band.

---

### C. Polling Rate ($375\,\text{Hz}$): Simple Declaration
* In Section 3.1.1, we will simply state the sampling rate as **$375\,\text{Hz}$** ($\Delta t \approx 2.667\,\text{ms}$) as the native configuration of the ICM-20649.
* The detailed register mathematics ($\text{SMPLRT\_DIV} = 2$) and $\text{I}^2\text{C}$ bus timing derivation will be kept in **Chapter 2 (Section 2.2 Components)**, keeping Section 3.1 strictly focused on data acquisition methodology.

---

### D. Target Dataset Quotas & Synthetic Data Padding
* **Structured Target Quota (Table 3.1):**
  - **Quota:** 100 spatial window samples per class per speed band.
  - **Matrix:** 4 classes $\times$ 5 speed bands $\times$ 100 samples = **$2,000$ core evaluation windows** (500 windows per class).
* **Synthetic Data Padding Protocol (New Dedicated Subsection in 3.1.1):**
  - Following the time-series augmentation principles of Raslan et al. [46] and Arce-Sáenz et al. [29]:
  - If field survey conditions in higher speed bands (e.g., hitting potholes at $26\text{--}30\,\text{km/h}$) do not yield the full 100-sample quota, the deficit is padded using:
    1. **Gaussian Jittering ($\sigma = 0.05$):** Simulates sensor thermal noise and passenger load variations.
    2. **Spatial Scaling / Time-Warping ($\alpha \in [0.9, 1.1]$):** Simulates minor road surface geometric variations.
    3. **Inverse Frequency Loss Weighting:** $w_m = N_{\text{total}} / (4 \cdot N_m)$ to penalize minority misclassifications during training.

---

### E. Distance-Based Spatial Windowing
* Replace the legacy $0.64\,\text{s}$ fixed temporal window with the **Distance-Based Spatial Windowing and Road Resampling Scheme** established in Section 2.1.8:
  - **Physical Window Span:** $L = 3.2\,\text{m}$.
  - **Spatial Resolution:** $N = 64$ equidistant spatial steps ($\Delta s = 0.05\,\text{m} = 5\,\text{cm}$).
  - **Spatial Stride:** $S = 32\text{ steps} = 1.6\,\text{m}$ ($50\%$ spatial overlap).
  - **Velocity Integration:** Forward travel evaluated via GNSS Doppler velocity: $\Delta s_k = v_{\text{gps}}[k] \cdot \Delta t$.
  - **Input Tensor:** $\mathbf{X} \in \mathbb{R}^{64 \times 13}$ (12 knuckle IMU axes + 1 normalized speed feature $\hat{v}$).

---

### F. Web GIS & Priority Matrix Removal
* **Keep Figure 3.1 Block Diagram as is.**
* **Remove Priority Matrix:** Completely delete Table 3.3 (2D Municipal Priority Matrix) and all priority matrix references from Section 3.1.5.
* **De-emphasize DBSCAN:** Frame it purely as an automated backend spatial clustering and deduplication query in PostGIS (`ST_ClusterDBSCAN(eps=10m, minpoints=3)`).
* **Dual-Mode Web Application Structure:**
  - **Mode 1 (Municipal Hazard Map):** Interactive Leaflet.js map displaying deduplicated markers color-coded by the 4 classes with 64-sample vertical shockwave popups.
  - **Mode 2 (Drive Mode / Proximity Alert Navigation):** Browser Geolocation `watchPosition`, heading tracking (`coords.heading`), dynamic look-ahead warning distance ($d_{\text{alert}} = v \cdot t_{\text{reaction}} + d_{\text{buffer}}$), and downhill slope-aware hazard warnings ($|G| \ge 4\%$).

---

## 3. Detailed File Modification Tasks for Section 3.1

| File | Target Section | Key Modifications to Apply |
| :--- | :--- | :--- |
| [`3.1_System_Model_Overview.md`](file:///home/notsoeazy/Documents/Thesis/Manuscript_Drafts/Chapter%203/3.1_System_Model_Overview.md) | 3.1 Overview | Keep Figure 3.1 block diagram as is. Remove Priority Matrix text from prose. Update phase summaries to reflect 4 classes and dual-mode Web App. |
| [`3.1.1_Data_Acquisition_and_Processing.md`](file:///home/notsoeazy/Documents/Thesis/Manuscript_Drafts/Chapter%203/3.1.1_Data_Acquisition_and_Processing.md) | 3.1.1 Data Acquisition | Set polling rate to $375\,\text{Hz}$ (simple statement). Update speed range to $5\text{--}30\,\text{km/h}$ with 5 speed bands. Update Table 3.1 to 100 samples/band/class ($2,000$ total). Update filter coefficients for $375\,\text{Hz}$. Replace temporal windowing with Distance-Based Spatial Windowing ($L = 3.2\,\text{m}$, $N = 64$). Add subsection on synthetic data padding protocol. |
| [`3.1.2_Machine_Learning_Model_Training.md`](file:///home/notsoeazy/Documents/Thesis/Manuscript_Drafts/Chapter%203/3.1.2_Machine_Learning_Model_Training.md) | 3.1.2 ML Model Training | Update target classes to 4 (*Normal Road*, *Pothole*, *Speed Bump*, *Corrugation*). Update Table 3.2 dense output layer to 4 units ($73,348$ total parameters, $\approx 73.3\,\text{KB}$ INT8). Ground architecture in Raslan et al. [46] and Kiranyaz et al. [17]. Add literature comparative benchmark framing. |
| [`3.1.3_Model_Quantization_and_Deployment.md`](file:///home/notsoeazy/Documents/Thesis/Manuscript_Drafts/Chapter%203/3.1.3_Model_Quantization_and_Deployment.md) | 3.1.3 Quantization & Deployment | Specify ESP32-S3 and `esp-nn` vector acceleration library. Update static Tensor Arena budget ($<45\,\text{KB}$). Align execution latency with real-time stride deadline. |
| [`3.1.4_Data_Telemetry_and_Storage.md`](file:///home/notsoeazy/Documents/Thesis/Manuscript_Drafts/Chapter%203/3.1.4_Data_Telemetry_and_Storage.md) | 3.1.4 Telemetry & Storage | Align trigger logic with 4 classes. Standardize JSON payload with 64-sample spatial vertical waveform snapshot ($3.2\,\text{m}$ span). |
| [`3.1.5_Web_GIS_Visualization.md`](file:///home/notsoeazy/Documents/Thesis/Manuscript_Drafts/Chapter%203/3.1.5_Web_GIS_Visualization.md) | 3.1.5 Web GIS Visualization | Completely remove Table 3.3 (Priority Matrix) and related text. De-emphasize DBSCAN as automated PostGIS query. Document Dual-Mode Web App (Hazard Map + Drive Mode navigation). |
