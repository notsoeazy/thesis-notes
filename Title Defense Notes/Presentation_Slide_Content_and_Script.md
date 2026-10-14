# Title Defense Presentation: Slide Content & Speaker Script

**Project Title:** An Edge-Computed Road Hazard Monitoring System Using Inertial Vibration Sensing, TinyML 1D-CNN, and Web GIS Hazard Mapping  
**Working Title:** Project TrackSense  
**Proponents:** John Ezekiel L. Gonzales, Matt Rayner P. Santiago, Manuel Gian A. Tipay  
**Program:** BS Computer Engineering — Ateneo de Naga University  
**Date:** September 2026  

---

## Slide 1: Title Slide

### Slide Visual Content
* **Header / Title:** An Edge-Computed Road Hazard Monitoring System Using Inertial Vibration Sensing, TinyML 1D-CNN, and Web GIS Hazard Mapping
* **Project Name:** Project TrackSense
* **Proponents:**
  * John Ezekiel L. Gonzales
  * Matt Rayner P. Santiago
  * Manuel Gian A. Tipay
* **Degree & Department:** Bachelor of Science in Computer Engineering, Department of Computer Engineering
* **Institution:** Ateneo de Naga University
* **Visual Elements:** University seal, clean modern engineering theme, abstract road / edge-computing icon.

### Speaker Script
> "Good day, members of the panel, our research adviser, and attendees. We are here today to present our thesis proposal entitled: **'An Edge-Computed Road Hazard Monitoring System Using Inertial Vibration Sensing, TinyML 1D-CNN, and Web GIS Hazard Mapping'**, under the project working name **TrackSense**. I am John Ezekiel Gonzales, and with me are my co-researchers, Matt Rayner Santiago and Manuel Gian Tipay."

---

## Slide 2: Background & Problem Statement

### Slide Visual Content
* **The Reality of Road Hazards:**
  * Potholes, cracks, and uneven roads cause severe tire/suspension damage and sudden traffic accidents.
  * Road infrastructure is a primary risk factor in over 1.19 million annual traffic fatalities globally (WHO).
* **The Current Operational Bottleneck:**
  * Local Government Units (LGUs) predominantly rely on **manual visual inspections** (slow, labor-intensive, hazardous) or **reactive citizen complaints**.
  * Hazards are reported only *after* damage or accidents occur, allowing minor cracks to expand into dangerous potholes.
* **Limitations of Existing Automated Solutions:**
  * *Vision / Camera Systems:* Computationally expensive, raise public privacy concerns, and fail under night driving or rain.
  * *Conventional IoT Vibration Systems:* Continuously stream raw data to the cloud (high cellular data bills and bandwidth congestion), or use simple thresholding that misclassifies speed bumps and sharp turns as potholes.
* **The Opportunity:** A low-cost, vehicle-mounted edge device running on-device AI to detect true hazards and map them automatically for local authorities.

### Speaker Script
> "To establish the context of our study: road surface anomalies like potholes and severe cracks remain a pervasive issue across municipal road networks. They impose significant financial costs on motorists through vehicle damage and create critical safety risks that cause vehicular accidents.
>
> In many Philippine municipalities, including Naga City, road monitoring remains predominantly manual. Local government units rely on visual physical inspections or reactive citizen reports. This means a hazard is typically addressed only after a vehicle has broken down or an accident has already happened.
>
> While automated solutions have been explored, existing methods face key trade-offs. Camera-based systems require heavy compute, suffer at night, and raise public privacy issues. Meanwhile, existing vibration-based IoT devices often stream continuous raw data over cellular networks, generating high bandwidth costs, or use basic thresholding that frequently misinterprets normal speed bumps and vehicle turns as road defects.
>
> This brings us to the core problem: there is a lack of an integrated, low-cost road monitoring system capable of performing localized signal processing and classification directly on the vehicle before transmitting data to a municipal map."

---

## Slide 3: Objectives of the Study

### Slide Visual Content
* **General Objective:**
  * To design, develop, and evaluate an edge-computed road hazard monitoring and mapping system (*TrackSense*) that integrates vehicle-mounted inertial sensing, embedded TinyML classification, and an interactive municipal Web GIS dashboard.
* **Specific Objectives:**
  1. **Design and develop** a compact vehicle-mounted sensing unit that collects synchronized vibration and GPS data while the vehicle is in motion.
  2. **Collect and annotate** a multi-speed road vibration dataset covering five surface classes (potholes, speed bumps, road cracks, uneven pavement, and normal road) across urban roads in Naga City.
  3. **Train and deploy** a TinyML deep learning classifier on the microcontroller for real-time on-device classification without transmitting raw sensor data.
  4. **Implement a telemetry pipeline** to transmit validated hazard alerts to a cloud backend and apply spatial clustering to consolidate duplicate detections.
  5. **Develop an interactive Web GIS dashboard** that visualizes clustered road hazards with severity indicators and maintenance status tracking.

### Speaker Script
> "To address this problem, the primary objective of our study is to design, develop, and evaluate TrackSense—an edge-computed road hazard monitoring and mapping system.
>
> Specifically, we aim to achieve five milestones:
> First, to design and build a compact, vehicle-mounted hardware unit that collects synchronized inertial vibrations and GPS speed data.
> Second, to gather and annotate a comprehensive road vibration dataset covering five surface conditions—potholes, speed bumps, cracks, uneven roads, and normal road surfaces—at varying driving speeds in Naga City.
> Third, to train and deploy a TinyML deep learning classifier directly on the microcontroller to classify road distresses in real-time, eliminating the need to stream raw data.
> Fourth, to implement an event-driven telemetry pipeline and cloud spatial clustering algorithm that merges multiple detections of the same defect into a single verified marker.
> And fifth, to build an interactive Web GIS dashboard that displays prioritized hazards and enables municipal engineers to track maintenance status from reported to repaired."

---

## Slide 4: Related Literature — Edge Road Monitoring & Deep Learning

### Slide Visual Content
*(Two-column comparative breakdown)*

* **Daud et al. (2023) — Edge Computing for Road Monitoring**
  * *Methodology:* Used an axle-mounted ESP32 microcontroller with an IMU and GPS to predict overall road roughness (International Roughness Index) using embedded machine learning.
  * *Results:* 96.76% accuracy on uniform asphalt highways, but dropped to 63.15% on heterogeneous unpaved roads.
  * *Difference to TrackSense:* Daud et al. only measured an aggregate roughness number across long segments. TrackSense identifies and isolates **discrete localized hazard classes**—such as differentiating an individual pothole from a speed bump.
* **Arce-Saenz et al. (2026) — Deep Learning Road Classification**
  * *Methodology:* Deployed a hybrid deep learning model on a vehicle suspension IMU array using an industrial automotive computer.
  * *Results:* Validated real-time classification across five road surface types with high responsiveness.
  * *Difference to TrackSense:* Required an industrial automotive computer costing thousands of dollars. TrackSense deploys an optimized TinyML model on an **ultra-low-cost ESP32 microcontroller**, making scalable fleet deployment practical.

### Speaker Script
> "Turning to the related literature, automated road monitoring has been approached through different lenses.
>
> In 2023, Daud and colleagues proved that an ESP32 microcontroller could process vehicle vibrations on-device to predict road roughness. However, their model only estimated a general aggregate roughness score over long stretches. It could not tell a city engineer whether a specific defect was a pothole, a crack, or an intentional speed bump. TrackSense advances beyond aggregate roughness by classifying distinct, localized hazard classes.
>
> In 2026, Arce-Saenz and his team demonstrated that deep learning models can accurately classify multi-class road surfaces using suspension IMU data. However, their system ran on an industrial automotive computer that costs thousands of dollars and consumes significant power. TrackSense directly bridges this cost barrier by optimizing and deploying our deep learning model onto a microcontroller that costs under ten dollars."

---

## Slide 5: Related Literature — Vehicle Dynamics & Spatial Clustering

### Slide Visual Content
*(Two-column comparative breakdown)*

* **Carlos et al. (2018) — Speed & Terrain Incline Confounders**
  * *Methodology:* Evaluated how vehicle speed and road slope degrade accelerometer-based defect detection across 30 road segments.
  * *Results:* Heuristic thresholds failed when speed or road grade shifted; supervised machine learning proved far more resilient.
  * *Difference to TrackSense:* Carlos et al. treated speed and slope as unwanted noise to be filtered out. TrackSense treats them as **informative features**, injecting normalized vehicle speed directly into the neural network and using road slope to calculate hazard priority.
* **Al-Sabbagh et al. (2023) — Spatial Clustering for Crowdsensed Hazards**
  * *Methodology:* Applied spatial clustering (DBSCAN) to group crowdsourced GPS detections from multiple vehicle passes.
  * *Results:* Reduced raw single-vehicle false alarms from 20–30% down to under 2%.
  * *Difference to TrackSense:* Used clustering strictly as an offline post-processing tool for coordinate cleaning. TrackSense implements spatial clustering directly in an active **cloud database connected to a live Web GIS dashboard** for municipal operations.

### Speaker Script
> "Continuing with vehicle dynamics and spatial mapping:
>
> Carlos and his co-authors showed that vehicle transit speed and road slope heavily alter vibration signals—speed changes the impact shape, while road incline tilts the sensor baseline. However, previous studies attempted to filter out speed and slope as undesirable noise. In TrackSense, we introduce a paradigm shift: we treat speed and slope as informative features. Vehicle speed is fed directly into our neural network so it learns speed-conditioned patterns, and road incline is used to prioritize hazards on steep downhill grades.
>
> Finally, Al-Sabbagh and colleagues demonstrated that consumer GPS drift causes scattered coordinates when a vehicle repeatedly drives over the same defect. They showed that density-based spatial clustering, or DBSCAN, reduces false alarms to under two percent. While they treated clustering as an offline data-cleaning exercise, TrackSense embeds spatial clustering directly into our cloud backend, automatically updating an interactive municipal map."

---

## Slide 6: Methodology — System Model (Architecture Overview)

### Slide Visual Content
* **End-to-End Cyber-Physical Architecture Diagram:**
  * **Phase 1: Data Acquisition & Preprocessing** (Dual wheel IMUs + GPS $\to$ Digital filtering $\to$ Windowing)
  * **Phase 2: Machine Learning Model Training** (GPU-accelerated offline 1D-CNN training)
  * **Phase 3: Model Quantization & Edge Deployment** (TFLite Micro integer quantization on ESP32)
  * **Phase 4: Wireless Telemetry & Cloud Storage** (Event-driven MQTT alerts $\to$ Cloud database)
  * **Phase 5: Spatial Analytics & Web GIS Dashboard** (DBSCAN deduplication $\to$ Interactive map)
* **Key Takeaway:** A complete loop connecting physical wheel shocks on the road to an actionable pin on a city engineer’s screen.

### Speaker Script
> "This brings us to Chapter 3: our Methodology.
>
> Figure 3.1 illustrates our complete System Model, which is organized into five sequential phases:
> Phase 1 handles sensor ingestion from the wheels and vehicle, followed by digital filtering.
> Phase 2 covers the offline training of our deep learning model.
> Phase 3 compresses and deploys that model onto the ESP32 microcontroller using TinyML.
> Phase 4 handles wireless telemetry, transmitting only verified hazard alerts to our cloud database.
> And Phase 5 performs spatial clustering and presents prioritized hazards on our municipal Web GIS dashboard.
>
> Let us now walk through how each part of this system is physically constructed and executed."

---

## Slide 7: Methodology — Physical Hardware Setup & Enclosures

### Slide Visual Content
* **Physical System Architecture:**
  * **Dual Front-Wheel IMU Nodes:** Two inertial sensors mounted directly on the vehicle's front unsprung mass (steering knuckles / lower control arms).
    * *Why Unsprung:* Captures sharp, unattenuated wheel impacts before kinetic energy is absorbed by the vehicle's springs and shock absorbers.
  * **In-Cabin Main Unit:** Dashboard-mounted enclosure housing the ESP32 microcontroller, GPS receiver, and wireless modem, powered from the vehicle's standard 12V auxiliary port.
* **Custom 3D-Printed Enclosures:**
  * Wheel units: Sealed thermoplastic (PETG/PLA) enclosures rigidly clamped to brackets, protected against road spray, mud, and continuous vibration.
  * In-cabin unit: Ventilated enclosure with clear sky visibility for the GPS antenna.
* **Pre-Deployment Benchtop Calibration:**
  * Accelerometer leveling against a flat reference surface to check zero baseline.
  * Stationary gyroscope bias nulling stored in flash memory to cancel sensor drift before driving.

### Speaker Script
> "Before diving into the signal pipeline, Slide 7 presents the physical hardware setup.
>
> The hardware is divided into two parts: the wheel sensing nodes and the in-cabin main unit.
>
> Most existing research places sensors inside the car cabin or on a smartphone mount. However, vehicle suspension springs and shock absorbers act as mechanical filters, heavily muffling high-frequency road impacts. To capture true pavement shocks, we mount two IMU sensors directly onto the unsprung mass of the left and right front wheel assemblies—specifically on the steering knuckles or lower control arms.
>
> These sensors are housed in custom 3D-printed weatherproof enclosures that protect them from road spray, dust, and continuous mechanical shock.
>
> Wiring is routed along the chassis into the cabin to the central main unit, which houses the ESP32 microcontroller, the GPS module, and the wireless modem on the dashboard.
>
> Before any vehicle drive, the unit undergoes benchtop calibration: leveling checks on a flat reference plate and stationary bias nulling to ensure a clean resting baseline."

---

## Slide 8: Methodology — Data Ingestion & Signal Conditioning

### Slide Visual Content
* **Bilateral Sensor Ingestion:**
  * Synchronously polls both left and right front-wheel IMUs.
  * *Bilateral Advantage:* Enables the system to distinguish unilateral events (a pothole impacting only one wheel) from bilateral events (a speed bump or expansion joint crossing both wheels simultaneously).
* **Speed & Positioning Ingestion:**
  * GPS module reads vehicle coordinates and Doppler-derived speed, avoiding positional calculation jitter.
* **Digital Signal Conditioning:**
  * *High-Pass Filter:* Removes the constant 1g Earth gravity and gradual road slope tilt.
  * *Low-Pass Filter:* Dampens high-frequency engine chatter and chassis vibration.
  * *Standstill Gate:* Automatically suppresses data recording when vehicle speed is below 3 km/h (stops engine idle noise at traffic lights).
* **Unified Input Tensor:**
  * Merges the cleaned left-wheel signals, right-wheel signals, and normalized speed into a single sliding window buffer for classification.

### Speaker Script
> "Once the vehicle is in transit, the data ingestion pipeline begins.
>
> A key innovation of our design is bilateral sensing. By instrumenting both the left and right front wheels, the system gains differential visibility. When only the left wheel drops and spikes while the right stays level, the system observes an isolated, unilateral defect like a pothole. When both wheels experience a synchronized upward displacement accompanied by vehicle pitch, the system recognizes a full-lane feature like a speed bump.
>
> Simultaneously, the GPS acquires accurate vehicle velocity.
>
> Before feeding these signals to the model, they pass through digital filtering. A high-pass filter decouples the static pull of gravity and road slope, while a low-pass filter eliminates engine and mechanical chatter. We also apply a standstill gate: if the car is stopped at a traffic light, recording is temporarily paused so engine idling is never mistaken for road roughness.
>
> Finally, the left IMU, right IMU, and vehicle speed are synchronized into a single sliding evaluation window."

---

## Slide 9: Methodology — Edge TinyML Classifier & Model Deployment

### Slide Visual Content
* **1D Convolutional Neural Network (1D-CNN):**
  * Operates across the temporal sequence of the multi-channel window to automatically extract shockwave peaks, oscillations, and cross-wheel correlations.
  * Classifies signals into 5 distinct categories:
    `Pothole` | `Speed Bump` | `Road Crack` | `Uneven Pavement` | `Normal Road`
* **Training & Optimization:**
  * Trained offline on GPU using categorical cross-entropy.
  * Uses inverse class frequency weighting so rare defects (like sharp potholes) are penalized appropriately against abundant smooth roads.
* **Model Quantization (TinyML):**
  * Post-training integer quantization compresses model weights from 32-bit floating-point down to compact 8-bit integers.
  * Reduces memory footprint by approximately 75%, allowing the complete network to fit comfortably inside the ESP32's internal SRAM.
* **On-Device Real-Time Inference:**
  * Executes locally on the ESP32 in a fraction of the available window time—allowing true real-time, continuous monitoring without streaming raw data to the internet.

### Speaker Script
> "In Phase 2 and Phase 3, we develop and deploy the classifier.
>
> We utilize a 1D Convolutional Neural Network. Unlike standard algorithms that require complex hand-engineered statistical formulas, 1D-CNNs slide convolutional filters across the time-series signal, automatically learning the distinct wave shapes of impact drops, rebound shocks, and road vibrations.
>
> The model is trained to classify five functional road conditions: Potholes, Speed Bumps, Road Cracks, Uneven Pavement, and Normal Road surfaces. During training, we apply inverse class weighting so the vast amounts of smooth asphalt do not overwhelm the minority hazard classes.
>
> To deploy this deep learning model onto a low-cost ESP32 microcontroller, we use TinyML quantization. By converting the model parameters to 8-bit integers, we reduce its memory size by seventy-five percent. This enables the model to execute entirely within the internal memory of the ESP32 in real time, consuming only a small fraction of the available processing window."

---

## Slide 10: Methodology — Cloud Telemetry & Web GIS Dashboard

### Slide Visual Content
* **Event-Driven Telemetry:**
  * The device transmits data **only** when an actionable hazard is classified with high confidence and vehicle speed is above 5 km/h.
  * Windows classified as 'Normal Road' are purged locally on the device, saving over 99% of cellular bandwidth.
  * Sends a lightweight JSON payload containing GPS coordinates, predicted hazard class, confidence score, peak impact magnitude, road slope, and a short vibration waveform snapshot.
* **Cloud Spatial Deduplication (DBSCAN):**
  * Due to consumer GPS drift, repeated vehicle passes over the same pothole register slightly different coordinates.
  * Spatial clustering automatically groups these nearby reports and calculates a single consolidated defect marker.
* **Interactive Municipal Web GIS Dashboard:**
  * Built with React.js and Leaflet over OpenStreetMap (zero licensing fees).
  * **2D Priority Matrix:** Automatically color-codes markers based on both physical impact severity and road grade (elevating hazards on steep downhill slopes due to increased braking risks).
  * Includes an interactive shockwave modal for engineers to inspect the vibration profile and verify defect severity.

### Speaker Script
> "Slide 10 details how detections travel from the car to municipal decision-makers.
>
> To preserve bandwidth, TrackSense uses event-driven telemetry. If the car is driving on a normal road, the data is immediately discarded on the device. Only when a structural hazard is classified with high confidence does the microcontroller package a compact JSON alert and transmit it over Wi-Fi to our cloud database.
>
> Once in the cloud, our backend applies spatial clustering using DBSCAN. When multiple survey drives pass over the same pothole, their scattered GPS readings are automatically merged into a single verified defect pin.
>
> This data is rendered on our interactive Web GIS dashboard. Hazards are color-coded using a 2D Priority Matrix that combines impact severity with roadway slope—highlighting defects on downhill roads where braking distances are longer. Municipal engineers can click any marker to view defect details, inspect the actual vibration shockwave curve."

---

## Slide 11: Methodology — Testing, Evaluation & Results Analysis

### Slide Visual Content
* **Controlled Ground-Truth Field Loop:**
  * Evaluated on a designated 2 to 3 km urban roadway loop in Naga City.
  * The route is pre-surveyed on foot with a handheld GPS to establish a ground-truth answer key:
    * 5 Potholes of varying depth and width
    * 3 Standard Speed Bumps
    * 2 Road Crack / Joint sections
    * 1 Uneven Road segment (>50 m)
    * 1 Smooth Control segment (>200 m)
  * Test vehicle performs repeated passes across 4 distinct speed bands (from 5 km/h up to 40 km/h) yielding 20 total evaluation runs conducted in a single session.
* **Key Dimensions Evaluated (What We Test For):**
  1. **Classification Accuracy:** Measured via per-class confusion matrices and Macro F1-Score across all 5 surface categories (target: $\ge 0.88$).
  2. **Speed Invariance:** Confirming that classification performance remains stable across slow and fast urban driving speeds (target variance: $\le 3.0\%$).
  3. **Spatial Localization Precision:** Measuring the distance between the clustered map pin and the physical ground-truth defect coordinate (target mean offset: $\le 3.0\,\text{m}$, within a traffic lane).
  4. **System Latency:** Benchmarking on-device inference speed (target: $\le 15\,\text{ms}$) and total edge-to-cloud transmission time (target: $\le 3.0\,\text{s}$).

### Speaker Script
> "To prove that our system performs reliably, Slide 11 outlines our testing and evaluation plan.
>
> We will conduct field testing on a selected two-to-three-kilometer urban roadway loop in Naga City. Before driving, our research team will physically survey the route on foot using a handheld GPS to create a ground-truth answer key of known defects: five potholes, three speed bumps, two crack sections, an uneven road stretch, and a smooth control section.
>
> Our test vehicle will traverse this loop across four different speed ranges—from slow urban driving at five kilometers per hour up to forty kilometers per hour—performing five passes per speed band for a total of twenty evaluation runs.
>
> From these trials, we will evaluate four key performance dimensions:
> First, overall classification accuracy using confusion matrices and Macro F1-score across all five road classes.
> Second, speed invariance, proving that our normalized speed feature keeps classification stable regardless of driving speed.
> Third, spatial localization precision, measuring how accurately the clustered map pin matches the physical defect's true coordinates.
> And fourth, system latency, benchmarking on-device inference time and total transmission speed to the cloud."

---

## Slide 12: Summary & Project Viability

### Slide Visual Content
* **Core Engineering Contributions:**
  * **Low-Cost Bilateral Hardware:** Dual unsprung wheel sensing capturing unattenuated road shocks for under ₱3,500 ($57 USD).
  * **True Edge Intelligence:** Quantized 1D-CNN running on an ESP32, reducing wireless bandwidth consumption by over 99%.
  * **Actionable Municipal Tool:** Closed-loop spatial deduplication and slope-weighted priority mapping supporting LGU maintenance triage.
* **Budget & Schedule Summary:**
  * Total project budget: **~₱5,445** (combining prototype hardware, survey fuel, and zero-cost cloud tiers).
  * Scheduled across **27 weeks** (October 2026 to April 2027), concluding with the oral thesis defense.
* **Closing / Open Floor:**
  * *"Thank you very much. We are now open for questions and feedback from the Panel of Examiners."*

### Speaker Script
> "In summary, Project TrackSense delivers an accessible, end-to-end road monitoring solution tailored for local municipalities.
>
> By placing dual low-cost sensors directly at the front wheels, we capture true, unattenuated road impact dynamics. By deploying an efficient 1D-CNN directly on the ESP32 via TinyML, we eliminate heavy cellular bandwidth costs. And by coupling cloud spatial clustering with an interactive Web GIS dashboard, we provide local engineers with a prioritized, automated tool for road maintenance triage.
>
> With a complete prototype cost under thirty-five hundred pesos and a structured twenty-seven-week roadmap, the proposed research is practical, cost-effective, and fully achievable.
>
> Thank you very much for your time and attention. We now welcome questions, comments, and recommendations from our esteemed panel."
