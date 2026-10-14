---
title: "Road Surface Monitoring System Through Machine Learning Ensemble Models"
authors:
  - "Luis Alejandro Arce-Saenz"
  - "Javier Izquierdo-Reyes"
  - "Martín Rogelio Bustamante-Bello"
publication_year: 2023
journal_conference: "2023 IEEE 26th International Conference on Intelligent Transportation Systems (ITSC)"
doi_url: "https://doi.org/10.1109/ITSC57777.2023.10422201"
tags:
  - research/paper
  - literature-review
  - machine-learning
  - ensemble-models
  - road-monitoring
  - imu
status: read
---

# Road Surface Monitoring System Through Machine Learning Ensemble Models

## Paper Overview & Abstract Summary
This study addresses automated pavement condition assessment using a low-resource machine learning framework based on on-board vehicle IMU data. Rather than relying on computationally heavy deep neural networks, the authors extract time-domain and frequency-domain features from vehicle vibration signals and evaluate diverse elementary supervised classifiers (SVM, Decision Trees, k-NN, Random Forest). An exhaustive grid search is conducted to construct an optimal ensemble model for multi-class road anomaly detection in Mexico City.

## Key Methodology & Hardware Used
- **Sensors Installed:** Vehicle-mounted 6-DoF Inertial Measurement Units (triaxial accelerometer and gyroscope).
- **Sampling Strategy:** Continuous telemetry logging across diverse urban road segments in Mexico City.
- **Target Road Anomalies:** Smooth asphalt, uneven pavement, manhole covers, potholes, speed bumps, and road patches.

## Signal Processing & Feature Engineering
- **Feature Extraction:**
  - *Time-Domain Statistics:* Root Mean Square (RMS), Peak-to-Peak amplitude, Variance, Standard Deviation, Skewness, Kurtosis, Crest Factor, Shape Factor.
  - *Frequency-Domain Metrics:* Fast Fourier Transform (FFT) peak energy, spectral centroid, power spectral density (PSD) band ratios.
- **Model Ensembling:** Evaluated standalone base learners and combined top-performing classifiers using voting and stacking ensemble strategies.

## Experimental Results & Performance
- **Classification Performance:** The proposed ensemble model achieved a **macro F1-score of 0.827** across multi-class road anomalies under real-world driving conditions.
- **Differentiating Challenging Classes:** Demonstrated that frequency-domain features combined with rotational gyro metrics are critical for distinguishing manhole covers and road patches from sharp potholes.
- **Visualization:** Integrated predictions into a web-based mapping platform for road maintenance tracking.

## Key Insights & Takeaways for TrackSense
- **Strengths for Edge / TinyML:** Tabular time-domain and statistical feature extraction requires minimal mathematical computation (mean, variance, peak-to-peak, RMS), making ensemble or tree-based models highly adaptable for execution on microcontrollers or lightweight server endpoints.
- **Multi-Class Granularity:** Shows the feasibility of moving beyond binary (pothole vs. normal) detection to classify road patches, uneven pavement, and speed bumps.
- **Limitations & Gaps:**
  - Feature extraction and model inference were performed offline / workstation-level rather than directly on an embedded microcontroller (TinyML).
  - Single-vehicle runs suffered from occasional vibration artifacts, highlighting the need for multi-vehicle crowdsourced GPS consensus.

## Related Notes
- [[TrackSense System Overview]]
- [[Signal Processing & Filtering Methods]]
- [[Server-Side ML Hazard Classification Architecture]]
