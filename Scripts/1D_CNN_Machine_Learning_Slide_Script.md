# Speaker Script: 1D-CNN Machine Learning Model Slide

Members of the panel, this slide illustrates our on-device edge intelligence: an 8-bit quantized 1D Convolutional Neural Network executed locally on the ESP32.

On the left, our model ingests a structured 2D tensor shaped 64 by 13. The 64 rows represent a temporal window of zero-point-six-four seconds sampled at 100 Hertz. The 13 columns combine twelve bilateral front-wheel inertial axes—six degrees of freedom on the left wheel and six on the right—alongside one normalized GPS Doppler speed channel.

This gives us two crucial physical capabilities: bilateral differential observability, which allows the system to distinguish a unilateral pothole hit by only one wheel from a bilateral speed bump hitting both wheels; and speed invariance, ensuring the model learns speed-conditioned vibration patterns across our five to forty kilometer-per-hour operational envelope.

In the center, our model architecture extracts features through two sequential 1D convolutional blocks using temporal kernels of size 3. These kernels act as localized shape detectors, automatically scanning the time-series to capture sharp impact drops, rebound spikes, and high-frequency crack vibrations without manual statistical feature engineering. Max-pooling downsamples the sequence from 64 to 32, and then to 16, providing temporal translation invariance against slight timing offsets.

The network comprises 73,413 trainable parameters. Optimization is driven by the backpropagation algorithm, using the calculus chain rule to propagate error gradients backward from the output layer to the convolutional filters. To solve real-world class imbalance—where smooth roads vastly outnumber potholes—we apply inverse class frequency weighting during backpropagation, heavily penalizing misclassifications on rare hazard classes.

On the right, the Softmax output layer yields posterior probabilities across our five target road conditions: Potholes, Speed Bumps, Road Cracks, Uneven Pavement, and Normal Road baseline.

To deploy this deep learning model onto a low-cost, 5-dollar ESP32, we use post-training integer quantization, compressing weights from 32-bit floats to signed 8-bit integers. This achieves a 75 percent reduction in size—from 294 kilobytes down to just 73.4 kilobytes—running inside a static 30-kilobyte SRAM Tensor Arena with zero heap fragmentation.

On-device benchmarking confirms an inference latency of just 12 to 15 milliseconds, consuming less than 5 percent of our 320-millisecond window stride, leaving ample CPU headroom for background telemetry.
