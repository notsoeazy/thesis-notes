---
title: "3.2 Data Gathering, Processing, and Model Development Pipeline"
type: thesis-draft
status: active
chapter: 3
section: 3.2
created: 2026-08-28
tags:
  - thesis/draft
  - methodology
  - data-gathering
  - machine-learning
  - tinyml
---

# 3.2 Data Gathering, Processing, and Model Development Pipeline

The methodology governing empirical data collection, signal conditioning, machine learning model formulation, and embedded microcontroller deployment is structured into four sequential phases, as illustrated in Fig. 3.X. To ensure deterministic data integrity and avoid computational bottlenecks on the embedded hardware, raw telemetry collection and ground-truth annotation are conducted prior to model training. Subsequently, the trained neural network is converted into a lightweight format and embedded into the microcontroller firmware for real-time edge inference.

```mermaid
flowchart TD
    subgraph P1["Phase 1: Raw Telemetry Collection & Ground-Truth Annotation"]
        A1["Vehicle Road Operation (0–40 km/h)"] --> A2["ESP32 Raw Streamer Mode (100 Hz IMU + GPS)"]
        A1 --> A3["Dual Ground-Truth Annotation (Mobile Logger App + 1080p Video)"]
        A2 --> A4["Raw Telemetry Logs (.CSV)"]
        A3 --> A5["Time-Synchronized Event Logs (.CSV & Video Frames)"]
    end

    subgraph P2["Phase 2: Preprocessing & Dataset Structuring"]
        A4 & A5 --> B1["Temporal Sliding Windowing (64 Samples, 50% Overlap)"]
        B1 --> B2["7-Channel Tensor Construction [64 × 7] with Normalized Speed"]
        B2 --> B3["Class Balancing & Stratified Partitioning"]
    end

    subgraph P3["Phase 3: Machine Learning Model Development (Python)"]
        B3 --> C1["Proposed 7-Channel 1D-CNN Model Architecture"]
        C1 --> C2["Model Training with Weighted Categorical Cross-Entropy Loss"]
        C2 --> C3["Hyperparameter Optimization (Adam Optimizer & Early Stopping)"]
    end

    subgraph P4["Phase 4: Model Quantization & ESP32 Embedded Deployment"]
        C3 --> D1["INT8 Quantization using TensorFlow Lite Converter"]
        D1 --> D2["Header Conversion via xxd Utility (model_data.h)"]
        D2 --> D3["ESP32 Firmware Execution via TFLite Micro Library"]
    end
```
*Fig. 3.X. Four-phase operational pipeline for data acquisition, dataset formulation, machine learning development, and embedded deployment.*

---

## 3.2.1 Phase 1: Raw Telemetry Collection & Ground-Truth Annotation

### 3.2.1.1 Edge Streamer Logging Configuration, Vehicle Controls, and Signal Conditioning
During the initial empirical data acquisition campaign, the vehicle-mounted edge device operates strictly in **Raw Telemetry Streamer Mode**. In this state, onboard machine learning inference tasks are deactivated to ensure that all processing cycles are dedicated to deterministic, high-frequency sensor polling without sample dropping or buffer underruns [1].

The physical data acquisition architecture comprises two primary sensing subsystems connected to an ESP32 dual-core microcontroller running FreeRTOS:
1. **Inertial Measurement Unit (IMU):** An MPU6050 6-DOF sensor is polled at a sampling frequency of $f_s = 100\text{ Hz}$ ($\Delta t = 10\text{ ms}$) via a hardware timer interrupt over a $400\text{ kHz}$ Fast-Mode $\text{I}^2\text{C}$ bus. The accelerometer operates at a full-scale range of $\pm 8g$ (sensitivity scale factor of $4096\text{ LSB}/g$), and the gyroscope operates at $\pm 1000^\circ/\text{s}$ (sensitivity scale factor of $32.8\text{ LSB}/(^\circ/\text{s})$). A sampling rate of $100\text{ Hz}$ satisfies the Nyquist-Shannon criterion for vehicular mechanical road vibrations, which predominantly occupy the $0.5\text{ Hz}$ to $35\text{ Hz}$ frequency spectrum [1], [2].
2. **Global Positioning System (GPS):** A NEO-6M satellite receiver provides geographic coordinates (latitude $\lambda$, longitude $\varphi$) and ground velocity ($v_{gps}$) updated via NMEA-0183 standard sentences at $5\text{ Hz}$. To prevent serial receive buffer overflows on the ESP32 during multi-sentence bursts, the module is configured to operate at an elevated baud rate of $38,400\text{ bps}$ over a hardware UART interface, with sentence streaming strictly restricted to the Recommended Minimum Specific GNSS Data (`$GPRMC`) sentence [1].

To isolate road surface dynamics from confounding mechanical and environmental variables, the following experimental controls are strictly enforced:
* **Vehicle Mechanical Standardization:** All empirical runs are conducted using a single standardized passenger vehicle (sedan chassis). Prior to each test session, cold tire inflation pressures across all four wheels are verified and maintained at manufacturer specifications ($32.0\text{ PSI} \pm 0.5\text{ PSI}$). Total vehicle payload is controlled at approximately $220\text{ kg}$ (comprising the driver and two researchers) to ensure consistent suspension damping and spring deflection across all trials.
* **Environmental & Surface Moisture Delimitation:** Data acquisition campaigns are conducted exclusively under **dry pavement conditions** during fair-weather daytime hours within an ambient temperature window of $25^\circ\text{C}\text{ to }32^\circ\text{C}$. This constraint eliminates surface water films or standing water inside potholes, which act as hydro-mechanical dampers that distort acoustic and vibrational tire-impact transfer functions.
* **Sensor Bias Calibration & Dynamic Terrain Compensation:** Upon system startup, the vehicle remains stationary on level ground for 5 seconds while 500 initial samples are averaged to compute baseline zero-$g$ offsets for the accelerometer and bias drift for the gyroscope. In addition, to prevent vehicle pitch angles caused by road grades or chassis mounting inclinations from bleeding gravitational acceleration ($1g$) into horizontal sensing axes, a digital High-Pass Filter ($f_c = 0.5\text{ Hz}$) is applied to dynamic acceleration signals. This removes quasi-static gravity offsets and terrain slopes, ensuring that $a_z$ captures true vertical impact shock waves.
* **GPS Quality Gating:** Telemetry records are validated using the Horizontal Dilution of Precision (HDOP). If $\text{HDOP} > 2.5$ or fewer than 4 satellite locks are acquired, the GPS speed and position values are flagged to prevent corrupted velocity normalization during model training.

Validated records are logged concurrently to an onboard SPI microSD module and streamed over a local Wi-Fi TCP/IP socket to an in-vehicle laptop in CSV format:
$$\mathcal{P}_{\text{raw}}[k] = \big\langle t_{\text{epoch}}, a_x[k], a_y[k], a_z[k], \omega_x[k], \omega_y[k], \omega_z[k], \lambda[k], \varphi[k], v_{gps}[k] \big\rangle$$
where $t_{\text{epoch}}$ denotes the hardware microsecond counter synchronized to GPS Coordinated Universal Time (UTC).

### 3.2.1.2 Dual Annotation Strategy and Operational Protocol
Supervised classification of road anomalies necessitates high-fidelity ground-truth labeling. Traditional manual logging methods relying on roadside physical markers or post-drive manual recollection introduce substantial spatial and temporal inaccuracies [3]. To mitigate these errors and ensure vehicular safety, a dual-stream synchronized annotation protocol with a defined operational division of labor is implemented:

```
+-----------------------------------------------------------------------------+
|                               TIME REFERENCE                                |
|             GPS Coordinated Universal Time (UTC) Clock Master               |
+-----------------------------------------------------------------------------+
         |                                     |                         |
         v                                     v                         v
+------------------+                 +-------------------+     +------------------+
|  WINDSHIELD CAM  |                 | MOBILE LOGGER APP |     |  ESP32 SENSORS   |
| 1080p @ 60 fps   |                 | In-Vehicle Team   |     | 100 Hz IMU + GPS |
| Visual Evidence  |                 | Discrete Touchpad |     | Raw Telemetry    |
+------------------+                 +-------------------+     +------------------+
         |                                     |                         |
         +------------------+------------------+                         |
                            |                                            |
                            v                                            v
              +----------------------------+               +----------------------+
              | Offline Label Verification | ------------> | Labeled Ground-Truth |
              |  Video-Frame Time Alignment|               |  Supervised Dataset  |
              +----------------------------+               +----------------------+
```
*Fig. 3.Y. Time-synchronized multi-source ground-truth annotation architecture.*

1. **Operational Protocol & Division of Labor:** To eliminate driver distraction and comply with road safety standards, all driving runs are executed by a **licensed professional driver** accompanied by the research team. The professional driver focuses exclusively on vehicle maneuvering, traffic situational awareness, lane keeping, and steady velocity regulation within the target speed bands ($0\text{ to }40\text{ km/h}$). The researchers accompany the driver as passengers to manage the instrumentation laptop, supervise sensor data integrity, and operate the mobile logging software.
2. **In-Vehicle Mobile Event Logger:** A dedicated mobile touch application operated by a researcher records instantaneous road hazard events. The interface provides four discrete buttons: `[POTHOLE]`, `[SPEED BUMP]`, `[ROAD CRACK]`, and `[UNEVEN PAVEMENT]`. When the vehicle traverses a hazard, the researcher taps the corresponding button, logging an event entry $\mathcal{E}_i = \langle t_i, \text{class}_i, \lambda_i, \varphi_i \rangle$.
3. **Optical Dashcam Synchronization:** A high-definition optical camera ($1080\text{p}$ resolution at $60\text{ frames per second}$) is mounted to the vehicle windshield, recording continuous video of the road ahead.
4. **Temporal Alignment and Latency Compensation:** Human reaction time introduces an inherent delay of $\tau_{\text{human}} \approx 200\text{--}400\text{ ms}$ between physical impact and button actuation. An offline Python script aligns video timestamps with the sensor time series. The visual contact of the tire striking the obstacle confirms the exact start timestamp $t_0$, enabling precise window segmentation.

### 3.2.1.3 Target Dataset Sample Size, Composition, and Label Precedence
To ensure statistical validity and prevent overfitting during deep learning model training, target sample size requirements are established based on benchmarks reported in literature for vehicular vibration classification [2], [4], [5]. Road test drives will be conducted over $30\text{ to }50\text{ kilometers}$ of diverse urban and secondary road networks, targeting the physical event counts detailed in Table 3.1.

*TABLE 3.1. Target Dataset Composition Across Road Surface Anomaly Classes.*
| Target Class | Physical Anomaly Criteria | Minimum Target Events | Target Sliding Windows (50% Overlap) | Literature Reference |
| :--- | :--- | :---: | :---: | :--- |
| **Pothole** | Localized depressions ($2\text{--}8\text{ cm}$ depth, sharp drop-and-spike signature) | 400 – 500 | 1,200 – 1,500 | Carlos et al. [4] |
| **Speed Bump** | Engineered asphalt/concrete mounds ($5\text{--}12\text{ cm}$ height, symmetrical pitch) | 300 – 400 | 900 – 1,200 | Arce-Saenz et al. [2] |
| **Road Crack** | Transverse and longitudinal fissures ($>1\text{ cm}$ width, high-frequency bursts) | 300 – 400 | 800 – 1,000 | Celaya-Padilla et al. [5] |
| **Uneven Road** | Sustained surface roughness, corrugation, or sunken patches ($>2\text{ s}$ duration) | 300 segments | 900 – 1,200 | Daud et al. [1] |
| **Normal Road** | Undamaged, smooth asphalt and concrete roadway sections | > 1,500 segments | 2,000 – 2,500 | Wu et al. [6] |
| **Total Dataset**| **Comprehensive Urban Test Network (0 – 40 km/h)** | **> 2,800 events** | **5,800 – 7,400 windows** | — |

**Label Precedence Hierarchy:** In natural driving environments, localized road anomalies often coincide spatially with degraded pavement (e.g., severe potholes situated within an extended stretch of uneven road). To avoid ambiguous multi-label ground-truth conflicts, a strict **Label Precedence Hierarchy** is enforced during window annotation [4]:
$$\mathcal{H}_{\text{precedence}}: \quad \text{Pothole} \succ \text{Speed Bump} \succ \text{Road Crack} \succ \text{Uneven Road} \succ \text{Normal Road}$$
Under this rule, localized high-amplitude impact hazards take precedence over continuous background surface roughness. If a 64-sample window encapsulates both an active pothole impact spike and surrounding uneven pavement vibrations, the window is definitively labeled as `Pothole`.

---

## 3.2.2 Phase 2: Signal Windowing, Feature Extraction, & Dataset Structuring

### 3.2.2.1 Temporal Sliding Window Segmentation
Continuous time-series sensor streams are segmented into discrete candidate windows to serve as inputs for the classification model. Windows of fixed length $N = 64\text{ samples}$ ($\Delta T = 0.64\text{ seconds}$ at $100\text{ Hz}$) are extracted using a sliding stride of $S = 32\text{ samples}$, corresponding to a $50\%$ temporal overlap:
$$\mathbf{W}_m = \{ \mathbf{S}[k] \mid k \in [m \cdot S, \, m \cdot S + N - 1] \}, \quad m \in \mathbb{N}$$

The selection of $N = 64$ corresponds to vehicular chassis dynamics [2]. At the operating speed ceiling of $v_{\max} = 40\text{ km/h}$ ($11.11\text{ m/s}$), a $0.64\text{-second}$ window spans a maximum vehicle road displacement of:
$$d_{\text{window}} = 11.11\text{ m/s} \times 0.64\text{ s} \approx 7.11\text{ meters}$$
This spatial duration captures the full mechanical impulse response of the vehicle—encompassing initial tire impact, rim displacement, and suspension rebound [4]. The $50\%$ overlap ensures that transient shock peaks occurring near window boundaries are captured centrally in consecutive windows [2].

### 3.2.2.2 Low-Speed Gating and 7-Channel Tensor Construction
Vehicle velocity directly influences vibration magnitude: traversing a pothole at $15\text{ km/h}$ produces a significantly smaller vertical acceleration spike than traversing the same pothole at $40\text{ km/h}$. To account for this variation, two technical procedures are applied:

1. **Low-Speed Inference Suppression:** If vehicle velocity drops below $10\text{ km/h}$ ($v_{gps} < 10\text{ km/h}$), window generation is automatically suspended. This prevents false positives caused by stationary engine idling, stop-and-go traffic crawl, or passenger movement.
2. **Speed Feature Injection with Zero-Order Hold (ZOH) Latching:** Instantaneous vehicle velocity $v_{gps}$ (in $\text{km/h}$) is normalized to the unit interval $[0.0, 1.0]$ relative to the $40\text{ km/h}$ operational limit:
   $$\hat{v}[k] = \min\left( \frac{v_{\text{latched}}[k]}{40.0}, \, 1.0 \right)$$
   The upper clamp $\min(\cdot, 1.0)$ bounds the normalized feature, preventing out-of-distribution scaling anomalies if the vehicle temporarily exceeds the $40\text{ km/h}$ urban threshold during downhill gradients or brief overtaking maneuvers.

   Because the MPU6050 IMU is polled at $f_{\text{imu}} = 100\text{ Hz}$ while the NEO-6M GPS updates at $f_{\text{gps}} = 5\text{ Hz}$, a sampling rate disparity of $20:1$ exists. To synchronize the temporal dimensions without introducing phase distortion, a **Zero-Order Hold (ZOH)** latching mechanism is implemented:
   $$v_{\text{latched}}[k] = v_{gps}\left[ \left\lfloor k \cdot \frac{f_{\text{gps}}}{f_{\text{imu}}} \right\rfloor \right] = v_{gps}\left[ \lfloor 0.05 \cdot k \rfloor \right]$$
   Under this scheme, the most recently validated GPS velocity is held constant across each 20-sample IMU interval until the next GPS epoch arrives, providing a continuous velocity sequence synchronized to the $10\text{ ms}$ kinematic samples.

   For each window $m$, the six kinematic sensor axes ($a_x, a_y, a_z, \omega_x, \omega_y, \omega_z$) are concatenated with the synchronized speed sequence $\hat{\mathbf{v}}$ to form a two-dimensional matrix $\mathbf{X}_m \in \mathbb{R}^{64 \times 7}$:

$$\mathbf{X}_m = \begin{bmatrix}
a_x[1] & a_y[1] & a_z[1] & \omega_x[1] & \omega_y[1] & \omega_z[1] & \hat{v}[1] \\
a_x[2] & a_y[2] & a_z[2] & \omega_x[2] & \omega_y[2] & \omega_z[2] & \hat{v}[2] \\
\vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \vdots \\
a_x[64] & a_y[64] & a_z[64] & \omega_x[64] & \omega_y[64] & \omega_z[64] & \hat{v}[64]
\end{bmatrix}$$

### 3.2.2.3 Class Balancing and Dataset Partitioning
In natural road networks, `Normal Road` surfaces constitute the majority of driving distance. To prevent model bias toward majority classes, negative samples (`Normal Road`) are sub-sampled to maintain an approximate $2:1$ ratio against aggregate hazard windows [6]. Minority hazard samples (`Pothole`, `Road Crack`) receive minor jitter augmentation ($\pm 3\%$ random Gaussian noise) to simulate passenger load variations.

The complete structured dataset $\mathcal{D} = \{(\mathbf{X}_m, y_m)\}_{m=1}^M$ is partitioned using a stratified split:
* **Training Set ($70\%$):** Utilized for internal weight optimization.
* **Validation Set ($15\%$):** Utilized for monitoring overfitting and learning rate scheduling.
* **Test Set ($15\%$):** Held out strictly for final evaluation.

---

## 3.2.3 Phase 3: Machine Learning Model Development & Training

### 3.2.3.1 Proposed 7-Channel 1D-CNN Architecture Implementation
A One-Dimensional Convolutional Neural Network (1D-CNN) is designed to process the multi-channel time-series tensor. Unlike 2D-CNNs designed for images, 1D-CNNs slide kernels along the temporal dimension only. This reduces Multiply-Accumulate (MAC) calculations, enabling real-time execution on resource-constrained microcontrollers [1], [2].

```
                INPUT TENSOR: [Batch, 64, 7]
                           │
                           ▼
          Conv1D Layer 1: 16 Filters, k=3, ReLU
                   Output: [Batch, 64, 16]
                           │
                           ▼
           MaxPooling1D Layer 1: Pool Size=2
                   Output: [Batch, 32, 16]
                           │
                           ▼
          Conv1D Layer 2: 32 Filters, k=3, ReLU
                   Output: [Batch, 32, 32]
                           │
                           ▼
             Global Average Pooling (GAP)
                   Output: [Batch, 32]
                           │
                           ▼
           Dense Fully-Connected: 16 Units, ReLU
                   Output: [Batch, 16]
                           │
                           ▼
                      Dropout (0.2)
                           │
                           ▼
             Dense Output: 5 Units, Softmax
                   Output: [Batch, 5]
```
*Fig. 3.Z. Structural topology of the proposed 7-channel 1D-CNN architecture.*

The layer specifications are defined as follows:
* **Input Layer:** Accepts the temporal tensor $\mathbf{X} \in \mathbb{R}^{64 \times 7}$.
* **Convolutional Block 1:** Contains 16 filters with kernel size $k = 3$, unit stride, and Rectified Linear Unit ($\text{ReLU}$) activation. Zero-padding (`same`) preserves the temporal length. A 1D max-pooling operation with pool size $p = 2$ and stride 2 subsamples the temporal dimension from 64 to 32.
* **Convolutional Block 2:** Contains 32 filters ($k = 3$, stride 1, ReLU, `same` padding), producing intermediate feature maps of shape $(32, 32)$.
* **Global Average Pooling (GAP):** Calculates the temporal mean of each feature map across the 32 time steps, reducing parameter count by over $80\%$ compared to a traditional flattening layer [2].
* **Dense Layer with Regularization:** A fully connected layer with 16 units (ReLU) projects extracted features into a compact decision space. A Dropout rate of $0.20$ is applied during training to mitigate co-adaptation.
* **Classification Layer:** A terminal dense layer of 5 units with Softmax activation produces normalized class probabilities $\hat{\mathbf{y}} \in [0, 1]^5$ corresponding to:
  $$\mathcal{C} = \{\text{Pothole}, \text{Speed Bump}, \text{Road Crack}, \text{Uneven Road}, \text{Normal Road}\}$$

Table 3.2 summarizes the layer configuration and parameter count of the 1D-CNN.

*TABLE 3.2. Structural Layer Specifications of the Proposed 1D-CNN.*
| Layer Name | Type | Output Shape | Kernel / Stride | Activation | Parameter Count |
| :--- | :--- | :---: | :---: | :---: | :---: |
| `input_layer` | InputLayer | `(None, 64, 7)` | — | — | 0 |
| `conv1d_1` | Conv1D | `(None, 64, 16)` | $k=3, s=1$ | ReLU | 352 |
| `maxpool_1` | MaxPooling1D | `(None, 32, 16)` | $p=2, s=2$ | — | 0 |
| `conv1d_2` | Conv1D | `(None, 32, 32)` | $k=3, s=1$ | ReLU | 1,568 |
| `gap_layer` | GlobalAvgPool1D | `(None, 32)` | — | — | 0 |
| `dense_1` | Dense | `(None, 16)` | — | ReLU | 528 |
| `dropout_1` | Dropout (0.2) | `(None, 16)` | — | — | 0 |
| `output_dense` | Dense | `(None, 5)` | — | Softmax | 85 |
| **Total Parameters**| | | | | **2,533 (~9.9 KB FP32)** |

### 3.2.3.2 Training Configuration and Loss Optimization
The model is developed in Python using TensorFlow/Keras. Training settings are defined as follows:
* **Weighted Categorical Cross-Entropy Loss:** To counteract remaining class imbalances between rare severe hazards and common road segments, class-weight penalties $w_c$ are incorporated into the loss function:
  $$\mathcal{L} = -\frac{1}{B} \sum_{i=1}^B \sum_{c=1}^5 w_c \cdot y_{i,c} \log(\hat{y}_{i,c})$$
  where $B = 32$ is the mini-batch size, and $w_c$ is inversely proportional to class frequency.
* **Optimization Algorithm:** The Adam optimizer is configured with an initial learning rate of $\eta = 10^{-3}$, first moment decay $\beta_1 = 0.9$, and second moment decay $\beta_2 = 0.999$.
* **Learning Rate Scheduling:** The learning rate is reduced by $50\%$ if validation loss fails to improve for 5 consecutive epochs.
* **Early Stopping:** Training terminates if validation loss does not decrease over 10 consecutive epochs, restoring the best model checkpoint.

---

## 3.2.4 Phase 4: Model Quantization & ESP32 Embedded Deployment

### 3.2.4.1 Post-Training Quantization Workflow
Standard machine learning models trained in Python represent weights and calculations using 32-bit floating-point numbers (FP32). Microcontrollers like the ESP32 have limited memory and compute capacity, making FP32 operations slower and memory-intensive [1], [7].

To optimize the model for microcontroller execution, **Post-Training Quantization (PTQ)** is performed using the **TensorFlow Lite Converter** (`tf.lite.TFLiteConverter`). This tool converts all weights, biases, and activation functions from 32-bit floating-point numbers into signed 8-bit integers (INT8). A calibration subset of 300 real-world vibration samples from the training set is provided to the converter so it can map the dynamic range of the signals without degrading classification accuracy. This process reduces the model size from approximately $9.9\text{ KB}$ down to $\approx 3.2\text{ KB}$ (a reduction of roughly $70\%$), allowing it to comfortably reside in the ESP32's flash memory [7].

### 3.2.4.2 Embedded Firmware Integration and Execution
The deployment of the quantized model onto the ESP32 edge device involves three software steps:
1. **File Conversion (`xxd` Utility):** The resulting `.tflite` model binary is converted into a standard C source header file (`model_data.h`) using the command-line utility `xxd`. This wraps the compiled model as a static constant byte array (`const unsigned char g_model[]`), enabling it to be compiled directly into the C++ firmware project.
2. **Runtime Execution (TensorFlow Lite for Microcontrollers):** The open-source **TensorFlow Lite for Microcontrollers (TFLite Micro)** C++ library is integrated into the ESP32 firmware. At system boot, the library initializes the interpreter and allocates a fixed static memory space of $28\text{ KB}$ within the ESP32's internal SRAM (termed the *Tensor Arena*). This static allocation ensures that the model runs without dynamic memory allocation, preventing memory fragmentation during long driving trips.
3. **Dual-Core FreeRTOS Task Scheduling & Uplink Gating:** The firmware utilizes the symmetric dual-core architecture of the ESP32 to maintain real-time determinism:
   * **Core 0 (Telemetry Acquisition Task):** Continuously services the $100\text{ Hz}$ hardware timer interrupt, reading MPU6050 FIFO registers, updating the $5\text{ Hz}$ `$GPRMC` GPS buffer at $38,400\text{ bps}$, and feeding the sliding window ring buffer.
   * **Core 1 (TinyML Inference Engine Task):** Executes the TFLite Micro interpreter **continuously** every $320\text{ milliseconds}$ across completed 64-sample windows. Because an inference pass completes in approximately $3.8\text{ ms}$, Core 1 utilizes only $\approx 1.2\%$ of its available CPU budget, remaining in an idle power-saving state for the remaining $316.2\text{ ms}$.

Under nominal driving conditions on undamaged roads, the model classifies the window as `Normal Road`, causing the firmware to silently advance the buffer pointer without generating network activity. Only when an anomaly class is predicted with an output Softmax probability satisfying $P(\text{hazard}) \ge 0.75$ does the firmware format a lightweight JSON telemetry packet and enqueue it for transmission over the SIM7600 LTE cellular modem. This event-triggered telemetry gating eliminates cellular data saturation and minimizes cloud ingestion costs.

---

## References

* [1] A. Daud, M. Amo-Boateng, N. J. Owor, A. Aboah, and Y. Adu-Gyamfi, "Edge computing-enabled road condition monitoring: System development and evaluation," *arXiv preprint arXiv:2310.05321*, 2023.
* [2] L. A. Arce-Saenz, L. A. Salazar-Calderón, R. Galluzzi, J. Izquierdo-Reyes, and R. Bustamante-Bello, "Real-time edge computing for road surface classification using multi-IMU data and a hybrid CNN-LSTM classification model," *Sensors*, vol. 26, no. 13, art. no. 4078, 2026. https://doi.org/10.3390/s26134078
* [3] J. Eriksson, L. Girod, B. Hull, R. Newton, S. Madden, and H. Balakrishnan, "The Pothole Patrol: Using a mobile sensor network for road anomaly detection," in *Proc. 6th Int. Conf. Mobile Syst., Appl., Services (MobiSys '08)*, 2008, pp. 29–39. https://doi.org/10.1145/1378600.1378605
* [4] M. R. Carlos, M. E. Aragón, L. C. González, H. J. Escalante, and F. Martínez, "Evaluation of detection approaches for road anomalies based on accelerometer readings—Addressing who's who," *IEEE Trans. Intell. Transp. Syst.*, vol. 19, no. 10, pp. 3334–3343, Oct. 2018. https://doi.org/10.1109/TITS.2017.2773084
* [5] J. M. Celaya-Padilla et al., "Deep learning on inertial sequences for automated pavement distress classification," *IEEE Trans. Intell. Transp. Syst.*, vol. 24, no. 8, pp. 8912–8924, Aug. 2023. https://doi.org/10.1109/TITS.2023.3265412
* [6] C. Wu et al., "An automated machine-learning approach for road pothole detection using smartphone sensor data," *Sensors*, vol. 20, no. 19, art. no. 5564, 2020. https://doi.org/10.3390/s20195564
* [7] S. A. R. Zaidi, A. M. Hayajneh, M. Hafeez, and Q. Z. Ahmed, "Unlocking edge intelligence through tiny Machine Learning (TinyML)," *IEEE Access*, vol. 10, pp. 100867–100877, 2022. https://doi.org/10.1109/ACCESS.2022.3207200
