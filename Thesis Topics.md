**TrackSense: An IoT-Based Road Hazard Detection and Mapping System Using Accelerometer-Gyroscope Sensor with Signal Processing** 

---

# **Background of the Problem**

Poor road conditions such as potholes, cracks, and uneven pavement pose significant risks to motorists, cyclists, and pedestrians. In the Bicol region, heavy rains and flooding degrade road infrastructure, increasing maintenance costs and safety hazards.

Most local government units (LGUs) rely on manual inspections or citizen reports to identify damaged roads. This process is often slow, inconsistent, and reactive, allowing hazards to remain unattended for long periods.

Recent advances in embedded systems, GPS technology, IoT, and cloud computing provide opportunities to automate road condition monitoring. By equipping vehicles with sensors capable of detecting abnormal road vibrations and recording their geographic locations, road hazards can be automatically identified, mapped, and reported to local authorities in near real time. Such a system can support data-driven maintenance planning, improve road safety, and reduce response times.

---

# **Statement of the Problem**

This study aims to develop an accurate, IoT-based road hazard detection system capable of automatically identifying, cross-validating, and live mapping road surface anomalies. 

Specifically, the study seeks to answer the following questions:

1. How can embedded sensors with signal processing be used to detect road hazards such as potholes, cracks, and uneven pavement?  
2. How can noise-reduction filters be implemented to isolate clean telemetry from raw driving vibrations?   
3. How can GPS technology and IoT communication reliably transmit validated telemetry to a centralized cloud database?   
4. How can a web dashboard visualize reported hazards to assist local government units in road maintenance planning?  
5. What level of detection accuracy can be achieved by the developed system under actual road conditions?

---

# **Objective**

To develop an accurate IoT-based road hazard detection and mapping system that automatically detects road surface anomalies, records their locations using GPS, and provides live visualization for local government road maintenance planning.

1. To design and develop a vehicle-mounted embedded system integrating microcontrollers, IMUs (accelerometers and gyroscopes), and GPS.   
2. To implement digital filters directly in the microcontroller's firmware to process raw sensor data.   
3. To develop validation logic that uses Z-axis thresholding with pitch and roll analysis to filter out standard road architectures.   
4. To implement wireless communication for transmitting validated hazard telemetry to a cloud backend.   
5. To develop a web-based dashboard that displays detected hazards on an interactive map.  
6. To evaluate the system's precision, recall, false-positive reduction, and telemetry latency across varied local road conditions.

---

# **Scope**

The study focuses on detecting common road hazards including:

* Potholes  
* Road cracks  
* Uneven pavement  
* Depressions

The system will:

* Be installed on a car  
* Continuously collect sensor data while moving  
* Record GPS coordinates  
* Upload detected hazards via Wi-Fi or cellular connectivity  
* Display hazards on an online map  
* Store historical hazard data

The study will not include automatic road repair recommendations

---

# **Proposed Methodology**

## **Phase 1: System Design**

Design the hardware architecture consisting of:

* ESP32 or Raspberry Pi Pico W  
* Accelerometer and gyroscope (e.g., MPU6050)  
* GPS module  
* Cellular or Wi-Fi communication module  
* Power management

---

## **Phase 2: Data Collection**

Mount the device on a vehicle.

Collect data while driving on:

* Smooth roads  
* Roads with potholes  
* Speed bumps  
* Uneven pavement  
* Gravel roads

Analyze the raw IMU telemetry to establish accurate baseline thresholds for the Z-axis, pitch, and roll. 

---

## **Phase 3: Hazard Detection Algorithm**

Process the sensor readings.

Possible methods include:

* Threshold-based detection using acceleration peaks  
* Statistical filtering  
* Machine learning classification (optional)

When a hazard is detected:

* Save timestamp  
* Record GPS coordinates  
* Calculate severity based on vibration intensity

---

## **Phase 4: Cloud Communication**

Transmit hazard reports to a cloud database.

Each report contains:

* GPS location  
* Date and time  
* Hazard type  
* Severity level  
* Vehicle speed

---

## **Phase 5: Dashboard Development**

Develop a web dashboard that:

* Displays detected hazards on an interactive map  
* Filters hazards by type and severity  
* Generates maintenance reports  
* Shows hazard density by location

---

## **Phase 6: System Evaluation**

Evaluate the system based on:

* Detection accuracy  
* False positive rate  
* GPS accuracy  
* Communication latency  
* Dashboard responsiveness  
* User acceptance from LGU personnel

---

# **Conceptual Framework**

```
Vehicle
      │
      ▼
Accelerometer + Gyroscope
      │
      ▼
On-Board Signal Filtering (ESP32 Firmware) 
      │ 
      ▼ 
Algorithmic Validation (Z-Axis Peak + Pitch/Roll) 
      │
      ▼
GPS Module
      │
      ▼
 Wi-Fi / Cellular
      │
      ▼
Backend
      │
      ▼
Web Dashboard
```

---

# **Suggested Hardware**

* **Microcontroller:** ESP32  
* **Sensors:** MPU6050 (IMU)  
* **Localization:** NEO-6M GPS Module  
* **Communication:** SIM7600 LTE module  
* **Power:** Li-ion battery with charging module  
* **Software Stack:** C++ (ESP32 Logic), Ruby on Rails (Backend), Docker (Containerization)

