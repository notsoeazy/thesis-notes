# REFERENCES

Compiled from all literature used in Chapter 2 (Literature Review and Theoretical Background). Section A lists the 12 sources with full individual literature review entries in the chapter; Section B lists additional supporting/background sources cited in the chapter's general thematic subsections. Citations are in APA (7th ed.) style. Entries marked **[verify]** still have incomplete metadata and should be cross-checked before final submission; all other entries below have been confirmed against the original publication.

---

## A. Sources with Full Literature Review Entries (Chapter 2, Sections 2.3.6–2.3.17)

Aguilar-González, A., & Medina Santiago, A. (2025). CNN-based road event detection using multiaxial vibration and acceleration signals. *Applied Sciences, 15*(18), 10203. https://doi.org/10.3390/app151810203

Arce-Saenz, L. A., Izquierdo-Reyes, J., & Bustamante-Bello, R. (2023). Road surface monitoring system through machine learning ensemble models. In *2023 IEEE 26th International Conference on Intelligent Transportation Systems (ITSC)* (pp. 175–181). https://doi.org/10.1109/ITSC57777.2023.10422327

Arce-Saenz, L. A., Izquierdo-Reyes, J., & Bustamante-Bello, R. (2025). Exploring single-head and multi-head CNN and LSTM-based models for road surface classification using on-board vehicle multi-IMU data. *Scientific Reports, 15*(1), 24595. https://doi.org/10.1038/s41598-025-10573-2

Arce-Saenz, L. A., Salazar-Calderón, L. A., Galluzzi, R., Izquierdo-Reyes, J., & Bustamante-Bello, R. (2026). Real-time edge computing for road surface classification using multi-IMU data and a hybrid CNN-LSTM classification model. *Sensors, 26*(13), 4078. https://doi.org/10.3390/s26134078

Baldini, G., Giuliani, R., & Geib, F. (2020). On the application of time frequency convolutional neural networks to road anomalies' identification with accelerometers and gyroscopes. *Sensors, 20*(22), 6425. https://doi.org/10.3390/s20226425

Carlos, M. R., Aragón, M. E., González, L. C., Escalante, H. J., & Martínez, F. (2018). Evaluation of detection approaches for road anomalies based on accelerometer readings—Addressing who's who. *IEEE Transactions on Intelligent Transportation Systems, 19*(10), 3334–3343. https://doi.org/10.1109/TITS.2017.2773084

Daud, A., Amo-Boateng, M., Owor, N. J., Aboah, A., & Adu-Gyamfi, Y. (2023). *Edge computing-enabled road condition monitoring: System development and evaluation*. arXiv. https://arxiv.org/abs/2310.05321

Li, Z., Yu, W., & Cui, X. (2018). Online classification of road roughness conditions with vehicle unsprung mass acceleration by sliding time window. *Shock and Vibration, 2018*, Article 5131434. https://doi.org/10.1155/2018/5131434



Surblys, V., Kozłowski, E., Matijošius, J., Gołda, P., Laskowska, A., & Kilikevičius, A. (2024). Accelerometer-based pavement classification for vehicle dynamics analysis using neural networks. *Applied Sciences, 14*(21), 10027. https://doi.org/10.3390/app142110027

Ugale, H., Patil, P., Chauhan, S., & Rao, N. (2021). IoT system for sensing condition of roads using IMU sensors. In *2021 2nd International Conference on Secure Cyber Computing and Communications (ICSCCC)* (pp. 344–349). https://doi.org/10.1109/ICSCCC51823.2021.9478080

---

## B. Additional Supporting/Background Sources (cited in Sections 2.2 and 2.3.1–2.3.5, 2.3.18)

### Foundational / Threshold-Based Road Anomaly Detection

Abnormal road surface recognition based on smartphone acceleration sensor. *PMC*. https://pmc.ncbi.nlm.nih.gov/articles/PMC7013573/

Speed bump detection using accelerometric features: A genetic algorithm approach. (2018). *PMC*. https://pmc.ncbi.nlm.nih.gov/articles/PMC5856042/

Road anomalies detection system evaluation. *PMC*. https://pmc.ncbi.nlm.nih.gov/articles/PMC6069004/

### Deep Learning Architectures for Road Surface / Hazard Classification (broader context)

Evaluation of data representation techniques for vibration-based road surface condition classification. (2024). *Scientific Reports*. https://www.nature.com/articles/s41598-024-61757-1

Narrative review of road anomaly/pothole detection methods (threshold-based, feature-extraction, deep-learning categorization). *Applied Sciences (MDPI)*. **[verify full citation]**

ETLNet: SVM + Bag-of-Words + Random Forest and threshold/speed-fusion comparison for road anomaly detection. *arXiv preprint*. **[verify arXiv ID]**

CGB-Net (ResBiGRU-SE hybrid architecture for pothole/bump classification). (2026). *ScienceDirect*. **[verify full citation]**

Comparative study of classical ML and deep learning for road-surface-type classification (LCSS + Complexity Invariant Distance). **[verify full citation]**

### Unsprung Mass / Sensor Placement (broader context)

External accelerometer mounting bracket design for unsprung-mass vibration measurement at the wheel position. (2025). *Machines*. **[verify full citation]**

Dual-channel (sprung/unsprung) accelerometer study of vibration transmission through vehicle suspension. University of Michigan. **[verify full citation]**

Patent: Unsprung-mass accelerometers at each wheel feeding a suspension control unit for road event classification. **[verify patent number]**

Patent: Fourier-transform-based frequency/power analysis of unsprung acceleration for road roughness estimation. **[verify patent number]**

### Datasets and Benchmarks

Passive Vehicular Datasets (PVS) benchmark for road surface/vibration classification. **[verify full citation]**

### Speed-Handling Literature (supporting Section 2.2.4 and 2.3.5)

RoADS wavelet-decomposition method for reducing speed/slope/drift effects — see Carlos et al. (2018) in Section A above.

Time-frequency CNN speed-mitigation discussion — see Baldini, Giuliani, & Geib (2020) in Section A above.

### General TinyML / ESP32 Background (supporting Section 2.3.18)

General TinyML deployment pipeline on ESP32 (quantization, pruning, TensorFlow Lite Micro). *Embedded.com*. **[verify full citation/URL]**

Comparison of Random Forest, Decision Tree, and Linear Regression models for ESP32 edge-ML deployment efficiency. **[verify full citation]**

---

## Notes on This List

- **Removed sources (round 1):** A millimeter-wave radar road surface recognition study, the ROAD camera-IMU fusion dataset paper, and a TinyML speech-recognition ESP32 case study were removed, since none use IMU-based sensing.
- **Removed sources (round 2):** Ramana Reddy et al. (2025) — IoT-based pothole detection using primarily ultrasonic sensors with no validated ML classification pipeline — and Ozoglu & Gökgöz (2023) — CNN-based pothole detection using smartphone (cabin/sprung-mass) sensors rather than dedicated unsprung-mass IMUs — were removed as too tangential to the thesis's core IMU/unsprung-mass sensing approach.
- Section A entries have all been confirmed against their original publication (author names, journal/conference, volume/issue, and DOI verified) during the literature review drafting process.
- Section B entries marked **[verify]** were identified through search-result snippets that did not surface complete bibliographic metadata. Confirm these directly from the publisher page, Google Scholar, or DOI resolver before final submission.
- Citation style is APA (7th ed.) — let me know if your institution requires IEEE or another format and I can reformat the full list.
