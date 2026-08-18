# TrackSense: An IoT-Based Road Hazard Detection and Mapping System
## **General Project Overview & Research Plan**

*Document prepared for Thesis Adviser Review*

---

## **1. Project Summary & Problem Context**

### **Background**
Poor road conditions such as potholes, severe cracks, depressions, and uneven pavement pose major safety hazards to motorists, cyclists, and pedestrians. In regions frequently affected by heavy rainfall and localized flooding (such as the Bicol region), road infrastructure degrades rapidly, leading to increased vehicle damage, accidents, and rising maintenance costs.

Currently, Local Government Units (LGUs) primarily rely on **manual physical inspections** or **reactive citizen complaints** to monitor road conditions. This traditional approach has key limitations:
* **Slow Response Times:** Hazards often remain unrecorded and unrepaired for extended periods.
* **Inconsistent Reporting:** Human evaluations vary in subjective severity.
* **High Operational Costs:** Physical road inspection requires dedicated personnel and manual surveying.

### **Proposed Solution**
**TrackSense** is an automated, low-cost vehicle-mounted IoT system that detects road surface anomalies in real time using edge sensors. By placing an embedded module on a vehicle, the system continuously analyzes road vibrations, filters out normal vehicle motions, tags detected hazards with precise GPS coordinates, and transmits the data via cellular connectivity to a centralized Web GIS Dashboard for LGU road maintenance planning.

---

## **2. Research Objectives & Key Questions**

### **Primary Objective**
To design, develop, and evaluate an IoT-based road hazard detection and mapping system that automatically identifies road surface anomalies, records their geographic locations, and visualizes them on an interactive map for local government decision-makers.

### **Specific Research Questions**
1. **Detection:** How can embedded accelerometer and gyroscope sensors be utilized to detect road surface anomalies such as potholes, cracks, and uneven pavement?
2. **Signal Filtering:** How can noise-reduction techniques isolate actual road impact telemetry from normal driving motion and vehicle vibrations?
3. **Data Communication:** How can GPS technology and cellular IoT communication reliably transmit validated hazard reports to a cloud database?
4. **GIS Visualization:** How can an interactive web dashboard display reported hazards to assist LGUs in prioritizing road repairs?
5. **System Performance:** What level of detection accuracy and reliability can the developed system achieve under actual local driving conditions?

---

## **3. Scope of the Work**

### **In-Scope Features**
* **Hazard Types:** Identification of common surface anomalies including **potholes**, **cracks**, **depressions**, and **uneven pavement**.
* **Vehicle Deployment:** The edge device will be mounted rigidly on a passenger vehicle (car) to continuously log data while driving under normal conditions.
* **Real-Time GPS Tagging:** Capturing exact latitude, longitude, vehicle speed, and timestamp whenever a hazard is identified.
* **Cellular Telemetry:** Transmitting validated hazard reports to a centralized database using a cellular modem (SIM7600).
* **Interactive LGU Dashboard:** Web-based mapping platform displaying hazard heatmaps, severity indicators, and maintenance status controls.

### **Out-of-Scope (Delimitations)**
* Automated road repair cost estimation or repair machinery integration.
* Autonomous driving, vehicle steering, or automatic braking control.
* Detection of non-surface road hazards (e.g., overhead obstacles, traffic congestion).

---

## **4. Proposed Hardware Architecture**

The edge hardware unit is designed to be low-cost, compact, and energy-efficient. It will be mounted on the chassis/frame of the test vehicle.

| Component | Selected Hardware | Function & Purpose |
| :--- | :--- | :--- |
| **Microcontroller Unit (MCU)** | **ESP32** | Main system processor handling sensor polling, edge filtering, and data routing. |
| **Inertial Measurement Unit (IMU)** | **MPU6050** | 3-axis accelerometer and gyroscope sensing vehicle vibrations and orientation. |
| **Localization Module** | **NEO-6M GPS** | Provides real-time geographic coordinates (Latitude, Longitude) and vehicle speed. |
| **Cellular Telemetry Modem** | **SIM7600 LTE** | Transmits hazard reports wirelessly to the cloud server over cellular networks. |
| **Power Supply System** | **12V-to-5V Buck Converter + Battery Backup** | Converts vehicle accessory power while providing backup battery power during vehicle restart. |

```mermaid
flowchart LR
    A[Vehicle Motion & Road Surface] --> B[MPU6050 IMU Sensor]
    B --> C[ESP32 Microcontroller]
    C --> D[GPS Location Module]
    C --> E[SIM7600 Cellular Modem]
    E --> F[Cloud Server & Database]
    F --> G[LGU Web GIS Dashboard]
```

---

## **5. Hazard Detection & Classification Concept**

Rather than sending raw sensor streams to the cloud (which would consume excessive bandwidth), all initial data processing is performed directly on the ESP32 microcontroller (**edge processing**).

### **Road Hazard Classification Matrix**

To distinguish potholes from other road features (such as speed bumps, expansion joints, uneven pavement, and sharp turns), the system analyzes acceleration and rotational gyro signatures:

| Road Surface Feature / Hazard | Vertical Acceleration Signature ($Z$-Axis) | Pitch ($\theta$) & Roll ($\phi$) Signature | Duration ($\Delta t$) | System Action / Severity Metric |
| :--- | :--- | :--- | :--- | :--- |
| **Pothole** | Sudden negative drop (tire falling in) followed by a sharp positive impact spike | Minor transient pitch tilt; low roll | Short (< 200 ms) | **Trigger Hazard Report**: Severity rated (Low, Medium, High) by peak impact magnitude |
| **Road Crack / Joint** | High-frequency, low-amplitude vibration burst | Near Zero pitch and roll tilt | Very Short (< 80 ms) | **Trigger Hazard Report**: Classified based on high-frequency energy |
| **Uneven Pavement** | Continuous medium-amplitude $Z$-axis vibration fluctuation | Sustained variable tilt | Sustained (> 2000 ms) | **Trigger Hazard Report**: Severity calculated from vibration variance over moving window |
| **Depression / Sunken Road** | Gradual downward acceleration dip and recovery | Moderate pitch tilt down then up | Medium (200 ms - 600 ms) | **Trigger Hazard Report**: Rated by depth profile |
| *Speed Bump (Non-Hazard)* | Smooth positive elevation peak followed by smooth negative descent | Symmetrical pitch up then pitch down | Long (500 ms - 1500 ms) | **Filtered Out / Discarded** (Identified as standard road architecture) |
| *Vehicle Turn (Non-Hazard)* | Low vertical impact spike | High Roll Rate | Sustained (1000 ms - 4000 ms) | **Filtered Out / Discarded** (Identified as normal driving maneuver) |

### **How Detection Works (General Concept)**
1. **Continuous Sampling:** The accelerometer continuously reads vertical vibrations while driving.
2. **Noise Reduction & Isolation:** Digital filters strip out engine vibrations, static gravity effects, and low-frequency vehicle sways (e.g., body roll during smooth turns).
3. **Cross-Validation Logic:**
   * **Potholes vs. Speed Bumps:** Potholes create a sudden downward tire drop followed by a sharp vertical impact spike, whereas speed bumps produce a smooth upward rise with symmetrical vehicle tilting. The combined accelerometer and gyroscope data differentiate between the two.
   * **Speed Compensation:** Sensor sensitivity adjusts dynamically according to vehicle speed (as driving faster over a small bump generates stronger vibrations than driving slowly over the same spot).
4. **Event Trigger:** When a vibration signature exceeds calibrated thresholds and passes cross-validation checks, a hazard event is triggered, combined with current GPS data, and queued for upload.

---

## **6. Data Analysis, Cloud Storage & GIS Dashboard**

### **Data Telemetry Payload**
Each hazard report uploaded to the cloud contains:
* Device ID & Timestamp
* GPS Location (Latitude, Longitude, Altitude)
* Vehicle Speed at impact
* Hazard Classification (Pothole, Crack, Uneven Road)
* Severity Level (Low, Medium, High)

### **Cloud Backend & Spatial Data Clustering**
* **Cloud Database:** Stores historical hazard reports and location coordinates.
* **Duplicate Merging (Spatial Clustering):** When multiple vehicles (or the same vehicle on multiple trips) hit the same pothole, the cloud backend automatically groups close-by reports into a single hazard cluster. This prevents map clutter and calculates a confidence score based on repeated detections.

### **LGU Web GIS Dashboard**
The web dashboard provides an intuitive visual interface for municipal engineers:
* **Interactive Map:** Color-coded pins and density heatmaps indicating road condition status.
* **Filtering Controls:** View hazards by severity (e.g., high-priority potholes requiring urgent repair) or hazard type.
* **Maintenance Workflow:** Allows LGU staff to mark hazards as *Reported*, *Under Review*, or *Repaired*.

---

## **7. Testing & Evaluation Methodology**

To evaluate system performance under actual field conditions, testing will be conducted in phases:

### **Phase 1: Controlled Testing & Baseline Calibration**
* Test drives over pre-identified road segments containing:
  1. Smooth asphalt and concrete roads
  2. Known artificial or marked potholes
  3. Standard speed bumps
  4. Uneven gravel and paved roads
* Establishing baseline vibration signatures to calibrate detection thresholds.

### **Phase 2: Real-World Field Evaluation**
* Mounting the system on a vehicle and driving across various local municipal road networks (including flood-damaged sections).
* Comparing system-generated hazard reports against **ground truth manual road inspection logs**.

### **Phase 3: Evaluation Metrics**
The system performance will be measured across four key criteria:
1. **Detection Accuracy:** Precision and Recall (how accurately the system identifies real potholes while ignoring normal bumps and turns).
2. **False Positive Reduction:** Ability to avoid false alerts caused by sharp turns, acceleration, or normal driving maneuvers.
3. **GPS Tagging Precision:** Verifying that reported hazard locations fall within acceptable meter-range accuracy of actual road damage.
4. **End-to-End Latency:** Measuring the time elapsed from physical impact to visual appearance on the LGU web map.

---

## **8. Key Points for Adviser Discussion**

1. **Practical LGU Impact:** Automates road condition monitoring, turning reactive citizen complaints into proactive data-driven road maintenance.
2. **Edge Computing Efficiency:** Lowers cellular data costs by performing sensor filtering and hazard classification directly on the ESP32 rather than streaming raw data to the server.
3. **Robust False-Positive Filtering:** Combines vertical acceleration with rotational gyroscope feedback (pitch & roll) to distinguish potholes from speed bumps and turning maneuvers.
