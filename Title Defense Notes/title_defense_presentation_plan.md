# Title Defense Presentation Plan: Project TrackSense (12-Slide Structure)

**Title:** An Edge-Computed Road Hazard Monitoring System Using Inertial Vibration Sensing, TinyML 1D-CNN, and Web GIS Hazard Mapping  
**Proponents:** John Ezekiel L. Gonzales, Matt Rayner P. Santiago, Manuel Gian A. Tipay  
**Course & Institution:** BS Computer Engineering — Ateneo de Naga University  

---

## Presentation Overview & Philosophy
* **Target Duration:** 12 – 15 minutes.
* **Tone:** High-level engineering narrative. Clear, conceptual, and focused on explaining *what* was designed and *how* the components interact, without burdening the slides with low-level constants or firmware parameters.
* **Total Slides:** 12 Slides.

---

## Slide-by-Slide Outline

### Slide 1: Title & Proponents
* **Content:**
  * Research Title: *An Edge-Computed Road Hazard Monitoring System Using Inertial Vibration Sensing, TinyML 1D-CNN, and Web GIS Hazard Mapping*
  * Project Working Name: **TrackSense**
  * Proponents & Degree Program: John Ezekiel L. Gonzales, Matt Rayner P. Santiago, Manuel Gian A. Tipay (BS Computer Engineering)
  * Department of Computer Engineering, Ateneo de Naga University
  * Date: September 2026
* **Key Speaking Point:** Introduce the study as an automated, low-cost road hazard detection and mapping platform for local road networks.

---

### Slide 2: Background & Problem Statement
* **Content:**
  * **The Real-World Issue:** Road surface anomalies (potholes, cracks, uneven roads) present safety and financial hazards to drivers, public utility vehicles, and pedestrians.
  * **The Municipal Bottleneck:** Local Government Units (LGUs) currently rely on visual manual road surveys or reactive citizen complaints, leading to delayed maintenance.
  * **Limitations of Existing Automated Methods:**
    * *Camera/Vision Systems:* High computational cost, privacy concerns, and impaired visibility at night or during adverse weather.
    * *Conventional IoT Vibration Systems:* Continuous transmission of raw vibration streams causes heavy bandwidth/data costs, while simple thresholding fails to distinguish potholes from speed bumps or vehicle turns.
* **Key Speaking Point:** Emphasize the need for an edge-processed system that detects and classifies road defects directly on the vehicle and visualizes them on an interactive map.

---

### Slide 3: Objectives of the Study
* **Content:**
  * **General Objective:**  
    To design, develop, and evaluate an edge-computed road hazard monitoring and mapping system (*TrackSense*) that integrates vehicle-mounted inertial sensing, embedded TinyML classification, and an interactive municipal Web GIS dashboard.
  * **Specific Objectives:**
    1. **Design and develop** a compact vehicle-mounted sensing unit to collect synchronized vibration and GPS data while the vehicle is moving.
    2. **Collect and annotate** a road vibration dataset covering five surface classes (potholes, speed bumps, road cracks, uneven pavement, and normal road) across urban driving speeds in Naga City.
    3. **Train and deploy** a TinyML deep learning classifier on the microcontroller for real-time on-device classification without streaming raw data.
    4. **Implement a telemetry pipeline** to transmit validated hazard alerts to a cloud backend and apply spatial clustering to consolidate duplicate detections.
    5. **Develop an interactive Web GIS dashboard** that visualizes clustered hazards with severity indicators and road maintenance status tracking.
* **Key Speaking Point:** Walk through the 5 specific objectives—each corresponds directly to a block in the proposed methodology.

---

### Slide 4: Related Literature — Edge Road Monitoring & Deep Learning
* **Content:**
  * **Daud et al. (2023) — Edge Computing for Road Monitoring**
    * *Methodology:* Axle-mounted microcontroller with an IMU and GPS predicting overall road roughness using embedded machine learning.
    * *Result:* High accuracy on uniform urban highways, but dropped to 63.15% on mixed unpaved corridors.
    * *Difference to Ours:* Predicts a single aggregate roughness score; TrackSense classifies distinct hazard classes (e.g., distinguishing potholes from speed bumps).
  * **Arce-Saenz et al. (2026) — Deep Learning Road Surface Classification**
    * *Methodology:* Used vehicle suspension IMUs and a hybrid deep learning model deployed on an automotive embedded computer.
    * *Result:* Validated real-time road surface classification across multiple surface types.
    * *Difference to Ours:* Relied on an expensive industrial automotive computer; TrackSense deploys a quantized TinyML model onto an ultra-low-cost microcontroller (ESP32) suitable for public vehicle fleets.
* **Key Speaking Point:** Show that while edge computing and deep learning have been applied separately, existing systems either predict general roughness or require high-cost industrial computers.

---

### Slide 5: Related Literature — Vehicle Dynamics & Spatial Clustering
* **Content:**
  * **Carlos et al. (2018) — Vehicle Speed and Road Incline Dynamics**
    * *Methodology:* Evaluated how vehicle speed and terrain slope degrade vibration-based anomaly detection.
    * *Result:* Supervised machine learning significantly outperformed basic thresholding rules.
    * *Difference to Ours:* Carlos et al. treated speed and slope variations as unwanted noise to be filtered out; TrackSense directly incorporates normalized speed into the model and uses road slope to calculate hazard priority.
  * **Al-Sabbagh et al. (2023) — Spatial Clustering for Crowdsensed Anomalies**
    * *Methodology:* Applied spatial clustering (DBSCAN) to group crowdsourced GPS detections from multiple vehicle passes.
    * *Result:* Successfully reduced false-positive rates by confirming defects through multiple passes.
    * *Difference to Ours:* Used clustering purely for offline coordinate cleaning; TrackSense integrates spatial clustering directly into a live cloud database and connects it to a municipal Web GIS dashboard.
* **Key Speaking Point:** Highlight how TrackSense turns speed and slope into useful features and integrates spatial clustering into an active municipal workflow.

---

### Slide 6: Methodology — System Model (Architecture Overview)
* **Content:**
  * **End-to-End System Architecture Diagram:**
    * *Phase 1:* Data Acquisition & Preprocessing (Hardware sensors $\to$ Signal filtering $\to$ Windowing)
    * *Phase 2:* Machine Learning Model Training (1D-CNN offline training)
    * *Phase 3:* Model Quantization & Edge Deployment (Optimization for ESP32)
    * *Phase 4:* Wireless Telemetry & Cloud Storage (Event-driven MQTT alerts $\to$ PostGIS database)
    * *Phase 5:* Spatial Analytics & Web GIS Dashboard (DBSCAN clustering $\to$ Interactive map)
* **Key Speaking Point:** Walk the panel through the complete flow from tire impact to the municipal dashboard before diving into the specific components.

---

### Slide 7: Methodology — Physical Hardware Setup & Enclosures
* **Content:**
  * **Physical Device Architecture:**
    * *Dual Front-Wheel IMU Nodes:* Two inertial sensors mounted on the front unsprung wheel assemblies (steering knuckles / lower control arms) to capture direct road impacts before suspension dampening.
    * *In-Cabin Main Unit:* Dashboard-mounted central housing containing the ESP32 microcontroller, GPS receiver, and wireless modem stick, powered via the vehicle's 12V auxiliary port.
  * **Enclosures & Environmental Protection:** Custom 3D-printed thermoplastic housings (PETG/PLA) with internal clamping and weatherproof cable routing to protect against road spray and road debris.
  * **Pre-Deployment Calibration:** Benchtop sensor leveling on a flat reference plate and stationary zero-offset nulling to establish a clean resting baseline.
* **Key Speaking Point:** Introduce the physical device: how the sensors are mounted at the wheels, how the main unit is seated inside the car, and how it is calibrated before driving.

---

### Slide 8: Methodology — Data Ingestion & Signal Conditioning
* **Content:**
  * **Bilateral Inertial Sensing:** Synchronously polls the left and right front-wheel IMUs.
    * *Bilateral Advantage:* Comparing both wheels helps distinguish unilateral defects (potholes on one side) from full-lane features (speed bumps crossing both wheels).
  * **Vehicle Speed & Location:** GPS module continuously acquires vehicle coordinates and velocity.
  * **Digital Filtering:** Removes static gravity tilt and dampens high-frequency vehicle engine vibrations to isolate true pavement shocks.
  * **Unified Input Tensor:** Merges the left-wheel, right-wheel, and vehicle speed data into a single sliding evaluation window for the classifier.
* **Key Speaking Point:** Explain the signal pipeline: raw signals from both wheels and GPS speed are cleaned, synchronized, and packed into a unified evaluation window.

---

### Slide 9: Methodology — Edge TinyML Classifier & Model Deployment
* **Content:**
  * **1D Convolutional Neural Network (1D-CNN):**
    * Designed specifically to extract patterns across vibration time-series data without manual feature engineering.
    * Classifies inputs into 5 functional classes: *Pothole, Speed Bump, Road Crack, Uneven Pavement, Normal Road*.
  * **Model Quantization (TinyML):**
    * Compresses the trained deep learning model into a compact integer format.
    * Drastically reduces memory footprint so the neural network fits entirely within the microcontroller's internal memory.
  * **On-Device Edge Inference:** The microcontroller evaluates each window in real-time right on the vehicle—transmitting only confirmed hazard events instead of streaming raw sensor data.
* **Key Speaking Point:** Emphasize that the AI runs on the vehicle itself, eliminating the need to send heavy data over cellular networks.

---

### Slide 10: Methodology — Cloud Telemetry & Web GIS Dashboard
* **Content:**
  * **Event-Driven Telemetry:**
    * When an anomaly is detected with high confidence, the device packages a compact JSON alert (coordinates, hazard class, severity, and a vibration snapshot) and sends it over Wi-Fi via an MQTT broker to the cloud database.
    * Normal road vibrations are discarded locally without generating network traffic.
  * **Cloud Spatial Deduplication:**
    * The cloud database automatically groups multiple detections from different passes over the same defect into a single verified map marker using spatial clustering (DBSCAN).
  * **Interactive Web GIS Interface:**
    * Displays color-coded priority pins categorized by physical impact severity and road slope.
    * Includes an interactive shockwave view to inspect the defect.
* **Key Speaking Point:** Complete the operational loop: how an alert travels from the car to the cloud, gets deduplicated, and appears as an actionable pin on the municipal dashboard.

---

### Slide 11: Methodology — Testing, Evaluation & Results Analysis
* **Content:**
  * **Controlled Field Testing Route:**
    * Conducted on a 2–3 km urban loop in Naga City with a pre-mapped catalog of known road conditions (potholes, speed bumps, cracks, uneven pavement, and a smooth control segment).
    * Test vehicle traverses the loop across multiple speed ranges to test detection reliability.
  * **How We Analyze Results (What to Test For):**
    1. *Classification Accuracy:* Evaluated using confusion matrices and overall F1-score across all 5 road classes.
    2. *Speed Invariance:* Checking that detection accuracy remains consistent whether the vehicle moves slow or fast within its urban speed range.
    3. *Spatial Localization:* Measuring how closely the clustered map marker matches the true physical GPS position of the defect.
    4. *System Latency:* Benchmarking on-device computation speed and total edge-to-cloud transmission time.
* **Key Speaking Point:** Clearly explain how the research proves the system works: testing on a known road loop across different speeds to measure accuracy, positioning precision, and response speed.

---

### Slide 12: Summary & Project Viability
* **Content:**
  * **Key Strengths:**
    * *Affordable & Scalable:* Low-cost prototype hardware (under ₱3,500) designed for easy vehicle mounting.
    * *Bandwidth Efficient:* Edge AI filters raw data locally, transmitting only verified hazard alerts.
    * *Actionable for LGUs:* Spatially clustered, slope-weighted road condition data ready for maintenance prioritization.
  * **Project Timeline & Budget:** Scheduled over 27 weeks with a total project budget of ~₱5,445.
  * **Thank You & Q&A:** Open floor for the Panel of Examiners.
* **Key Speaking Point:** Conclude with the main takeaway: TrackSense provides an automated, affordable, and practical road maintenance monitoring tool for local communities.
