# Chapter 1 Review Notes — Introduction
**Source:** `Bin/Chapter 1.pdf`
**Purpose:** Researcher review and reference notes for title defense preparation

---

## Full Title of the Study
**An Edge-Computed Road Hazard Monitoring System Using Inertial Vibration Sensing, TinyML 1D-CNN, and Web GIS Hazard Mapping**

**Authors:** John Ezekiel L. Gonzales, Matt Rayner P. Santiago, Manuel Gian A. Tipay
**Program:** BS Computer Engineering — Ateneo de Naga University, September 2026

---

## 1.1 Background of the Study

### The Core Problem
Road surface anomalies — potholes, longitudinal and transverse cracks, depressions, and uneven pavement — are persistent challenges in municipal road networks. The problem worsens in regions with heavy seasonal rainfall (like Bicol) because water infiltration accelerates asphalt degradation and sub-base deterioration.

The consequences of unaddressed road defects are two-fold:
- **Financial:** Accelerated tire and suspension wear for vehicle owners
- **Safety:** Elevated risk of traffic accidents, emergency braking, and sudden lane deviations

The WHO reports approximately **1.19 million road traffic fatalities annually**, with poorly maintained road infrastructure as a significant contributing factor — especially for vulnerable road users (motorcycle riders, cyclists, pedestrians).

### Why Current Monitoring Methods Fail
Despite the severity of the problem, LGUs and municipal engineering offices still predominantly rely on:
- **Manual road inspections and visual surveys** — slow, labor-intensive, hazardous for inspectors, and subjective
- **Reactive citizen complaints** — reported only *after* damage or an accident has occurred

This reactive cycle creates an operational bottleneck: minor cracks deteriorate into severe potholes before maintenance crews are dispatched.

### Two Existing Automated Approaches and Their Limitations

**1. Vision-Based Systems** (cameras, deep learning image classification, aerial drone surveys)
- Provide detailed visual mapping
- Drawbacks: require heavy computational hardware; perform poorly in night driving or adverse weather; raise privacy concerns from image capture in public spaces

**2. Vibration-Based Sensing** (vehicle-mounted IMU sensors — accelerometers and gyroscopes)
- Detect physical tire-road impact dynamics
- Advantages: low-cost, energy-efficient, privacy-preserving, works in any lighting condition
- Existing implementations still have a **"processing and classification gap":**
  - Most low-cost IoT devices stream raw, unfiltered data continuously to cloud backends — causing excessive bandwidth overhead and storage costs
  - Simple thresholding systems have high false-positive rates — they cannot distinguish real hazards (potholes, sharp cracks) from normal road features (speed bumps, bridge expansion joints) or driving maneuvers (body roll during sharp turns)

### The Gap This Study Addresses
> There is a lack of an integrated, low-cost edge system capable of performing **localized multi-sensor signal processing and inertial cross-validation directly on the embedded microcontroller** before transmitting anything to the cloud.

### TrackSense — What It Is
TrackSense is an IoT-based road hazard detection and mapping system that addresses the identified gap by:
- Processing accelerometer and gyroscope data **locally on an ESP32 microcontroller** (edge computing)
- Isolating true pavement hazards through on-device classification before any transmission
- Transmitting only **compact, validated hazard payloads** via Wi-Fi (not raw data streams)
- Aggregating spatial detection data onto an **interactive Web GIS dashboard**

---

## 1.2 Statement of the Problem

### Macro Problem
LGUs face a persistent challenge maintaining road safety due to reliance on manual inspections and reactive complaints. Hazard reports arrive only after damage has been caused. Surface anomalies (potholes, cracks, uneven pavement) persist unmapped for long periods, increasing risks for drivers, PUV operators, cyclists, and pedestrians.

### Limitations of Existing Automated Systems
Existing vibration-based IoT systems have two key failure modes:
1. **Streaming raw sensor data** to cloud servers — high cellular data costs and bandwidth congestion
2. **Simple thresholding** — fails to distinguish actual structural hazards from standard road features like speed bumps, expansion joints, or body roll during vehicle turns

Additionally, existing systems generally lack integrated spatial clustering and municipal-oriented visualization features.

### The Need
An edge-processed, Wi-Fi-connected road hazard detection system that can autonomously detect, classify, geo-tag, and map road defects — without relying on continuous raw data streaming or manual intervention.

### Specific Research Questions
1. How can a vehicle-mounted embedded system integrating a microcontroller, IMU sensors, a GPS module, and wireless communication be developed to collect synchronized inertial and GPS data during vehicle operation?
2. How accurately can the proposed edge signal processing and TinyML classification approach distinguish the five defined road surface classes using multi-axis IMU data and vehicle speed?
3. How can a Wi-Fi telemetry pipeline transmit selected hazard information (GPS coordinates, vehicle speed, hazard type, severity indicators) from the embedded device to the cloud backend while minimizing transmitted data volume?
4. How can spatial clustering be implemented in the cloud backend to consolidate repeated hazard detections from multiple vehicle passes into distinct road hazard markers?
5. How can a Web GIS dashboard be developed to visualize detected and spatially clustered road hazards and support the defined hazard status management functions?

---

## 1.3 Significance of the Study

### Who Benefits and How

**Vehicle Owners**
The system detects surface anomalies (potholes, cracks, uneven pavement) and records their location via GPS. The mapped hazard data can help owners identify road sections requiring caution, reducing the risk of vehicle damage and improving personal safety.

**Public Utility Vehicle (PUV) Drivers** (jeepney, tricycle, and other public transport)
PUV drivers regularly travel the same routes. Hazard maps from this system can help them identify problematic sections that affect passenger safety and travel efficiency.

**Local Authorities / LGUs**
Provides an automated method of identifying and mapping road hazards. The system collects the locations and characteristics of detected anomalies, which may assist LGUs in monitoring road conditions and prioritizing road maintenance activities.

**Future Researchers**
Provides a foundation for those interested in road condition monitoring, embedded systems, IoT, IMU sensing, and digital signal processing. The system and findings serve as a reference for improving IMU-based detection methods, advanced signal processing, and machine learning applications in road monitoring.

---

## 1.4 Objectives of the Study

### General Objective
To develop an IoT-based road hazard detection and mapping system that utilizes vehicle-mounted IMU sensors, GPS, signal processing, and Tiny Machine Learning (TinyML).

### Specific Objectives
**A.** Develop a vehicle-mounted embedded system using a microcontroller, IMU sensors, GPS, and wireless communication to collect synchronized road-condition data and transmit selected hazard information.

**B.** Collect and label synchronized IMU and GPS data for five defined road surface classes — potholes, speed bumps, road cracks or joints, uneven pavement, and normal road surfaces — across the specified vehicle speed range, to establish a dataset for model development and evaluation.

**C.** Train, evaluate, and deploy a TinyML-based road surface classifier on the ESP32 microcontroller for on-device classification of the defined road surface classes.

**D.** Implement a Wi-Fi telemetry pipeline that transmits hazard detections to a cloud backend and applies spatial clustering to consolidate repeated detections.

**E.** Develop a web-based dashboard that visualizes clustered road hazards on an interactive map.

---

## 1.5 Scope and Delimitation

### Overview
The system processes sensor data on an ESP32 and transmits detected hazards to a cloud backend for visualization through a web-based dashboard. Classification is performed on-device; no raw data is streamed to the cloud.

### Scope (What IS included)

| Item | Detail |
| :--- | :--- |
| Target road conditions | Potholes, speed bumps, road cracks/joints, uneven pavement, normal road surfaces |
| Geographic area | Primarily Naga City, Camarines Sur; additional testing may extend to selected roads within the province subject to route accessibility and resources |
| Test vehicle | Standard passenger sedan only |
| Operating speed range | 5 km/h to 40 km/h — classification performance evaluated only within this range |
| IMU configuration | Two IMU sensors, one near each front wheel assembly (left and right); no alternative configurations evaluated |
| GPS use | Provides geographic coordinates and vehicle speed; localization accuracy depends on GPS signal availability |
| On-device classification | TinyML model deployed on ESP32; raw sensor data will NOT be transmitted to cloud |
| Weather conditions | Dry road and normal weather conditions only |
| Connectivity | Wi-Fi only for hazard data transmission to cloud backend |

### Delimitations (What is NOT included)

| Limitation | Reason / Boundary |
| :--- | :--- |
| Rainy, wet, or flooded road conditions | Excluded from data collection and evaluation |
| Alternative vehicle types or suspension configurations | Study limited to sedan only |
| Alternative sensor quantities or mounting positions | Study limited to two IMUs on front wheel assemblies |
| Comprehensive structural/subsurface pavement assessment | System only identifies surface-level anomalies through vehicle motion response; no physical measurement of crack dimensions or depth |
| LGU-integrated reporting system | Dashboard is a research prototype for visualization only; not an officially integrated road maintenance system for LGU operations |
| Road conditions outside the 5 defined classes | Model performance limited to the five classes in the training dataset |

---

## Key Terms to Know for Defense

| Term | Definition |
| :--- | :--- |
| **IMU (Inertial Measurement Unit)** | Sensor combining accelerometer and gyroscope to measure linear acceleration and rotational velocity |
| **TinyML** | Machine learning models optimized to run on low-power embedded microcontrollers |
| **1D-CNN (One-Dimensional Convolutional Neural Network)** | Deep learning architecture that processes time-series (1D) data — used here to classify road surface vibration patterns |
| **Edge Computing** | Processing data locally on the device (ESP32) instead of sending everything to a server |
| **ESP32** | The embedded microcontroller used in this study for all on-device sensor processing and classification |
| **Spatial Clustering (DBSCAN)** | Algorithm that groups nearby GPS detections from multiple vehicle passes into a single verified road hazard marker |
| **Web GIS Dashboard** | Web-based Geographic Information System interface for visualizing road hazards on an interactive map |
| **Unsprung Mass** | The part of a vehicle not supported by the suspension — includes wheels, axles, and brake components; sensors mounted here capture direct road impacts without suspension damping |

---

## Anticipated Panel Questions — Chapter 1

The following are questions the panel is likely to raise based on the content of Chapter 1, along with prepared responses. These represent gaps, assumptions, and weak points in the research that a panel would probe.

---

### On the Background and Problem Statement

**Q: Why not just use a smartphone? Smartphones already have built-in IMUs, GPS, and Wi-Fi — wouldn't that be cheaper and simpler?**
Smartphones are consumer devices not designed for fixed, vibration-coupled mounting on vehicle suspension components. Their IMUs are positioned inside the cabin, which means the suspension system absorbs and attenuates road shocks before the signal reaches the sensor — reducing impact fidelity. TrackSense places dedicated IMU sensors near the front wheel assemblies to capture direct, unattenuated road impact signatures. Additionally, smartphones introduce inconsistency because sensor placement and orientation change every time the phone is repositioned. The dedicated embedded hardware ensures a fixed, consistent sensor configuration across all data collection runs.

**Q: What is actually novel about this research? Vibration-based road monitoring with IMUs and GPS already exists in the literature.**
The novelty lies in the combination of three elements that existing studies typically address in isolation: (1) dual IMU sensors mounted on the unsprung mass of the vehicle — not inside the cabin — to capture direct wheel-level road impacts; (2) on-device TinyML classification on an ESP32 microcontroller, eliminating the need to stream raw data to the cloud; and (3) cloud-side spatial clustering (DBSCAN) that consolidates multi-pass detections into verified hazard markers on an interactive Web GIS dashboard. No single existing study in the reviewed literature integrates all three of these elements in one system.

**Q: You state that existing systems have a "processing and classification gap." Can you cite a specific example of a system that fails in the way you describe?**
This should be answered using the related literature in Chapter 2. Researchers should be ready to name at least one specific related study that either streams raw data without edge processing or uses simple thresholding without a machine learning classifier, and explain why that approach falls short compared to the proposed system.

---

### On the Road Surface Classes

**Q: Speed bumps are engineered road infrastructure, not hazards. Why are you classifying them alongside potholes and cracks?**
Speed bumps are included as a classification target because they produce distinct vibration signatures that the classifier must learn to recognize and distinguish from actual structural hazards. From a signal processing standpoint, a speed bump traversal and a pothole impact can produce similar raw acceleration peaks. Including speed bumps as a separate class ensures the model does not misclassify engineered road features as structural defects, which would generate false positives on the hazard map. They are classified as a separate category, not promoted as a public safety hazard.

**Q: Why only five road surface classes? What about manholes, speed humps, road debris, or damaged bridge joints?**
The five classes were selected based on the most common and safety-critical surface anomalies found on urban and suburban municipal roads in the Philippine context. Expanding to more classes requires proportionally larger and more complex training datasets, which is outside the scope of this study given the time and resource constraints. The study acknowledges that anomalies outside these five definitions would be categorized according to their closest kinematic profile, and recommends expanding the class set as a direction for future research.

---

### On Scope and Methodology

**Q: You are conducting this research in the Bicol region — one of the wettest regions in the Philippines. How useful is a road monitoring system that only works in dry weather?**
The dry-weather limitation is a deliberate constraint to ensure controlled, reproducible data collection conditions. Wet road surfaces alter tire-road contact dynamics and change the vibration characteristics of road events, which would require a separate training dataset and model calibration — this is outside the scope of the current study. The study acknowledges this as a delimitation and recommends wet-condition data collection as a direct extension for future work.

**Q: You are using only a sedan as the test vehicle. How can you claim the system is useful for jeepneys, tricycles, and trucks which have entirely different suspension systems?**
The study explicitly delimits itself to a sedan and does not claim generalizability across vehicle types. The significance and beneficiaries section notes that PUV drivers and LGUs may benefit from the data the system produces — not that they must use the same hardware on different vehicles. The system is a proof-of-concept; adaptation to other vehicle types would require retraining the model with data collected from those specific suspension configurations, and is a valid future research direction.

**Q: Why is the operating speed capped at 40 km/h? What happens on roads where normal traffic moves faster than that?**
The 40 km/h limit reflects the typical urban and suburban speed profile within Naga City's road network, particularly on secondary and tertiary roads where hazards like potholes and cracks are most concentrated. At higher speeds, detection window durations become very short and the vehicle's own suspension dynamics can begin to mask road impact profiles. The current system is designed and calibrated for this urban speed range. Detection performance at speeds beyond 40 km/h is not evaluated and should not be assumed.

**Q: The system uses Wi-Fi for data transmission. How does Wi-Fi work in a moving vehicle on the road? Wi-Fi range is very limited.**
The system uses a mobile Wi-Fi hotspot — specifically a 4G LTE USB Wi-Fi modem — mounted in the vehicle. The ESP32 connects to this hotspot as a local Wi-Fi client within the vehicle itself. Data never needs to travel far over Wi-Fi since the modem and ESP32 are both inside the car. The modem then handles cellular data transmission to the cloud backend. This is different from connecting to a fixed external Wi-Fi access point.

**Q: Your DBSCAN spatial clustering requires a minimum of 3 detections to confirm a hazard marker. What if a road defect appears suddenly and only one or two vehicles pass over it before repairs are made?**
This is a valid limitation. The MinPts = 3 threshold is a design choice that prioritizes precision over recall — it reduces false alarms caused by single-pass transient events (like a pothole swerve, GPS drift, or driver-induced jolt). A newly appeared defect with very low traffic volume may not accumulate enough passes to appear on the hazard map. This is acknowledged as a system limitation, and the threshold parameter can be adjusted in future deployments based on road traffic density.

**Q: What is your ground truth? How will you know if a detection is a true positive or a false positive?**
Before each validation run, the research team physically surveys the test route on foot and manually catalogs all existing defects using a handheld GPS device, recording their exact coordinates, type, and approximate dimensions. This pre-surveyed inventory serves as the reference answer key. A detection is counted as a True Positive if the predicted class matches the cataloged defect type and the DBSCAN cluster centroid falls within a defined geodesic radius of the reference coordinates. This is detailed in Chapter 3.

**Q: The scope says data collection "may extend to neighboring municipalities." What are the specific criteria for choosing those additional roads?**
This is intentionally flexible due to the exploratory nature of data collection — the researchers will prioritize roads that contain examples of the five target road surface classes that may be harder to find in sufficient quantity within Naga City alone. Route selection will be based on road accessibility, safety, and the research team's prior knowledge of road conditions in the area.

---

### On the Objectives and Expected Outcomes

**Q: Your objectives say "train, evaluate, and deploy" the classifier, but you don't state a specific accuracy target. How will you know if the system is good enough?**
The specific performance benchmark — a target Macro F₁-score of at least 0.88 — is defined in Chapter 3 under the testing and evaluation framework (Section 3.5.3). It was not included in the objectives statement in this chapter to keep the objectives concise, but the evaluation criteria are clearly established in the methodology. Researchers should be ready to cite this number if the panel presses for a measurable target.

**Q: The dashboard is described as a "research prototype not connected to LGU operations." So who is actually going to use this, and what is the practical value of a system that ends at a prototype?**
The dashboard is designed to demonstrate the viability and utility of automated hazard mapping for a municipal audience. The prototype serves as a proof-of-concept that can be presented to LGU stakeholders — city engineering offices, DPWH — as evidence that a low-cost, scalable alternative to manual road inspection exists. Actual institutional deployment and integration would require formal LGU engagement, data governance policy, and possibly public procurement, which is beyond the scope of an academic thesis. The research contributes the technical foundation; deployment is a subsequent step.

**Q: What happens when the ESP32 or GPS loses power or connection mid-drive? Is there data recovery?**
The current scope does not explicitly address fault tolerance or data buffering under connection loss. This is a legitimate implementation concern that would surface during Chapter 3 discussions. Researchers should be honest that this is a known constraint of the prototype — if connectivity is lost, that detection event may not be transmitted — and acknowledge it as a future reliability improvement.
