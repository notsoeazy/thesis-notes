---
title: "Exploring single-head and multihead CNN and LSTM-based models for road surface classification using on-board vehicle multi-IMU data"
authors:
  - "Luis A. Arce-Saenz"
  - "Javier Izquierdo-Reyes"
  - "Rogelio Bustamante-Bello"
publication_year: 2025
journal_conference: "Scientific Reports (Nature Portfolio), Vol. 15, Art. 24890"
doi_url: "https://doi.org/10.1038/s41598-025-XXXXX"
tags:
  - research/paper
  - literature-review
  - deep-learning
  - cnn
  - lstm
  - multihead-architectures
status: read
---

# Exploring Single-Head and Multihead CNN and LSTM-Based Models for Road Surface Classification Using On-Board Vehicle Multi-IMU Data

## Paper Overview & Abstract Summary
This research investigates single-head versus multihead deep learning architectures for road surface condition classification using vehicle-mounted inertial measurement units (IMUs). By analyzing multi-channel vibration signals captured from both sprung and unsprung masses, the study systematically evaluates different topological configurations of Convolutional Neural Networks (CNN) and Long Short-Term Memory (LSTM) networks. Hyperparameters including filter counts, kernel sizes, and recurrent unit dimensions are optimized via grid search.

## Key Methodology & Hardware Used
- **Sensors Installed:** Three 6-DoF IMUs (measuring linear acceleration $a_x, a_y, a_z$ and rotational velocity $\omega_x, \omega_y, \omega_z$).
- **Placement Configurations:** Strategically positioned on the vehicle chassis (sprung mass) and near suspension links (unsprung mass).
- **Data Modality:** Multi-variate time-series vibration tensors.

## Signal Processing & Architectures Evaluated
- **Single-Head Architectures:** Concatenate multi-sensor channels into a single unified input tensor fed into a common feature extraction backbone (CNN or CNN+LSTM).
- **Multi-Head Architectures:** Assign separate dedicated convolutional/recurrent heads to each individual IMU sensor to extract localized sensor-specific representations before fusing them in a final dense layer.
- **Model Variations:** Standalone 1D-CNN, Standalone LSTM, and Hybrid CNN-LSTM under both single-head and multi-head topologies.

## Experimental Results & Performance
- **Optimal Model Configuration:** The single-head hybrid CNN+LSTM architecture utilizing data from three IMUs achieved the highest classification performance, with a **macro F1-score of 0.9338**.
- **Architecture Insights:** Hybrid CNN+LSTM consistently outperformed pure CNN models because the convolutional layers effectively filtered spatial/transient vibration features while the LSTM captured temporal progression.
- **Single-Head vs. Multi-Head:** Single-head architectures provided better cross-sensor feature interaction with fewer parameters and lower training overhead compared to complex multi-head networks.

## Key Insights & Takeaways for TrackSense
- **Relevance to Edge Microcontrollers:** Single-head architectures with fused multi-axis inputs are computationally leaner and more memory-friendly than multi-head models, making them the superior candidate for conversion to TinyML formats (e.g., TFLite Micro on ESP32).
- **Multi-Axis Benefit:** Integrating both angular rate ($\omega$) and linear acceleration ($a$) significantly improves separation of rotational road features (like speed bumps or banked turns) from impulsive impacts (potholes).
- **Research Gap Addressed by TrackSense:** Arce-Saenz et al. conducted offline and workstation-level evaluations; deploying an optimized, quantized version on an ultra-low-cost standalone ESP32 alongside real-time GPS tagging and crowdsourced web mapping provides the missing end-to-end operational pipeline.

## Related Notes
- [[TrackSense System Overview]]
- [[Signal Processing & Filtering Methods]]
- [[Server-Side ML Hazard Classification Architecture]]
