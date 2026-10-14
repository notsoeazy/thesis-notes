# Panelist Defense Q&A: 1D-CNN Machine Learning Model

### 1. Why 1D-CNN over LSTM or GRU?
**Answer:**
> "While Recurrent Neural Networks such as LSTMs and GRUs are common for temporal sequences, their recurrent gating mechanisms require sequential floating-point computations that incur high execution latency (>80 ms) and larger memory footprints. In contrast, 1D-CNN operates feedforward with localized convolution kernels, achieves an inference latency of just 12 to 15 milliseconds on the ESP32, and quantizes cleanly into uniform INT8 integer arithmetic supported directly by TensorFlow Lite for Microcontrollers."

---

### 2. What is the role of the Dropout layer (0.25)?
**Answer:**
> "The Dropout layer with a rate of 0.25 randomly deactivates 25% of neurons during each training forward-pass. This prevents co-adaptation of feature weights and discourages the network from overfitting to specific test vehicles or surface quirks. Crucially, Dropout is strictly active only during training; during on-device inference on the ESP32, it is completely bypassed, incurring zero latency or SRAM penalty."

---

### 3. Why choose a temporal window of 64 samples at 100 Hz?
**Answer:**
> "At a sampling rate of 100 Hz, 64 samples correspond to an observation duration of exactly 0.64 seconds. Physical vehicular impacts over localized anomalies resolve within characteristic timeframes: potholes and road cracks generate transient impact spikes lasting 80 to 200 ms, while speed bumps cause suspension excitation lasting approximately 400 to 500 ms. A 0.64-second window captures the complete approach, impact, and rebound profile without diluting transient signal energy over an excessively broad window."

---

### 4. Why include vehicle speed as the 13th channel in the input tensor?
**Answer:**
> "Mechanical shock and vibration frequencies scale nonlinearly with forward vehicular velocity: hitting a pothole at 35 km/h produces sharp, high-frequency acceleration spikes, whereas crossing the same pothole at 10 km/h produces a wider, lower-amplitude wave. Feeding normalized vehicle speed as a dedicated channel allows the convolutional kernels to learn speed-conditioned dynamic response filters across the entire 5 to 40 km/h operational speed range."
