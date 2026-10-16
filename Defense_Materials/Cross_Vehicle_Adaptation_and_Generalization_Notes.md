# Cross-Vehicle Generalization & SUV Adaptation Notes

> **Context:** Architectural and methodological roadmap for scaling *TrackSense* across different vehicle classifications (Sedan vs. SUV vs. Utility Pickup).  
> **Status:** Research & Defense Notes (To be referenced in methodology discussions, panel Q&A, and Chapter 5 Future Work).

---

## 1. Problem Statement: Cross-Vehicle Domain Shift

When a vibration-based road condition monitoring system trained on a standard passenger sedan is deployed on a heavier vehicle (such as an SUV or municipal utility pickup), differences in vehicle geometry, mass distribution, and suspension characteristics alter the recorded kinematic signals.

Under the **Two-Degree-of-Freedom (2-DOF) Quarter-Car model** (Section 2.1.2), five physical parameters change significantly between vehicle classes:

| Dynamic Parameter | Sedan Baseline (e.g., Mazda 3 / Civic) | SUV / Utility Pickup (e.g., Fortuner / Hilux) | Physical Effect on Kinematic Signal |
| :--- | :--- | :--- | :--- |
| **Sprung Mass ($m_s$)** | $\approx 300\text{--}350\,\text{kg}$ per wheel | $\approx 450\text{--}650\,\text{kg}$ per wheel | Heavier chassis alters body pitch inertia and low-frequency bounce. |
| **Unsprung Mass ($m_u$)** | $\approx 35\text{--}45\,\text{kg}$ (knuckle, hub, rim) | $\approx 55\text{--}75\,\text{kg}$ (heavy-duty hub, larger wheel) | Shifts unsprung wheel-hop resonance frequency ($\omega_u \approx \sqrt{(k_t + k_s)/m_u}$) lower. |
| **Suspension Stiffness & Damping ($k_s, c_s$)** | Softer springs, lighter passenger damping | Stiffer heavy-duty springs, firmer damping | Absorbs larger shock energy; alters post-impact rebound ringdown. |
| **Tire Sidewall Compliance ($k_t, c_t$)** | Lower profile, stiffer sidewalls | High profile, large air volume, compliant sidewalls | Thick SUV tires act as acoustic low-pass filters, absorbing micro-fissures. |
| **Wheelbase ($L_{\text{wheelbase}}$)** | $\approx 2.6\text{--}2.7\,\text{m}$ | $\approx 2.8\text{--}3.1\,\text{m}$ | Affects inter-axle arrival latency and angular pitch excitation ($\omega_y$). |

---

## 2. TrackSense Architectural Advantage: Unsprung Mass Isolation

Conventional vehicular sensing systems (e.g., smartphone crowdsensing or in-cabin telematics) mount accelerometers on the dashboard, windshield, or cabin floor (**sprung mass**). In those architectures, the road impact must pass through the suspension spring ($k_s$) and hydraulic shock absorber ($c_s$). Consequently, changing the vehicle completely reshapes the received signal.

*TrackSense* avoids this fundamental trap through **direct unsprung knuckle mounting**:
* Dual ICM-20649 IMUs are rigidly bolted to the front left and right steering knuckles, **below the suspension springs and dampers**.
* The mechanical shock transfers directly from the pavement through the tire and wheel bearing to the knuckle.
* **Result:** The primary geometric morphology of road distresses (sharp negative plunge for potholes, smooth convex heave for speed bumps) remains structurally preserved regardless of vehicle chassis differences.

---

## 3. The 3-Tier Layered Adaptation Strategy

Rather than attempting to build multiple fragmented systems, *TrackSense* handles cross-vehicle variability through a unified, 3-tier modular architecture:

```
┌────────────────────────────────────────────────────────┐
│  Tier 3: Offline Data / Simulation Layer (Python)      │
│  • Quarter-Car numerical simulation (Section 2.1.11)   │
│  • Swappable vehicle parameter profiles (ms, mu, ks)   │
│  • Synthetic dataset generation without re-surveying   │
└──────────────────────────┬─────────────────────────────┘
                           │ Model Retraining / Fine-Tuning
┌──────────────────────────▼─────────────────────────────┐
│  Tier 2: Edge Signal Processing Layer (ESP32-S3)       │
│  • Distance-based spatial windowing (L = 3.2 m, N = 64)│
│  • Per-window Z-score standardization ((x - μ) / σ)    │
│  • Focuses 1D-CNN on waveform shape, not raw amplitude │
└──────────────────────────┬─────────────────────────────┘
                           │ Direct Mechanical Telemetry
┌──────────────────────────▼─────────────────────────────┐
│  Tier 1: Mechanical Hardware Layer (Vehicle Physical)   │
│  • Knuckle unsprung mounting (bypasses chassis damping)│
│  • Synchronous dual-wheel lateral separation (0x68/0x69│
└────────────────────────────────────────────────────────┘
```

### Tier 1: Hardware Layer (Mechanical Isolation)
* Unsprung knuckle mounting isolates sensors from vehicle body mass ($m_s$) and suspension damping ($c_s$).
* Provides baseline mechanical invariance across different chassis types.

### Tier 2: Edge / Signal Processing Layer (Shape-Based Feature Extraction)
* Instead of relying on static peak acceleration thresholds, each $3.2\,\text{m}$ spatial window undergoes per-window standardization:
  $$\hat{\mathbf{x}} = \frac{\mathbf{x} - \mu_{\text{window}}}{\sigma_{\text{window}}}$$
* Normalizing by window variance forces the 1D-CNN to learn the **geometric shape and spatial signature** of the defect rather than absolute g-force amplitude (which naturally scales with vehicle unsprung mass).

### Tier 3: Offline Data & Simulation Layer (Quarter-Car Vehicle Profiling)
* When onboarding a new municipal vehicle class (e.g., pickup truck or SUV), physical re-collection of 50 km of road surveys is unnecessary.
* The team updates the 5 Quarter-Car physical constants ($m_s, m_u, k_s, c_s, k_t$) in the existing Python simulation script (Section 2.1.11).
* The numerical solver re-synthesizes vehicle-specific training data in minutes, enabling rapid model transfer learning or fine-tuning of the 1D-CNN classification head.

---

## 4. Defense Q&A Script for Panelists

### Question:
> *"Your system was trained on a sedan. If a local government unit mounts this device on an SUV or a utility pickup truck, will the model fail, and how do you ensure accuracy?"*

### Response Script:
> **1. Scope Delimitation (Chapter 1):**  
> "Sir/Ma'am, for this undergraduate thesis, our primary empirical validation is scoped to a standardized passenger sedan to prove the feasibility of the end-to-end TinyML and Web GIS pipeline under controlled baseline conditions."
>
> **2. Inherent Mechanical Protection (Chapter 2):**  
> "However, our hardware architecture was specifically engineered to minimize vehicle-dependent distortion. Unlike smartphone or dashboard systems where the vibration is filtered by the car's suspension and seat cushions, our dual IMUs are mounted directly on the unsprung steering knuckles. Because the sensors sit below the suspension springs and dampers, the fundamental shock morphology—such as the sharp downward plunge of a pothole or the symmetric heave of a speed bump—remains preserved regardless of vehicle body differences."
>
> **3. Input Normalization (Chapter 3):**  
> "At the signal processing level, our distance-based spatial windowing applies per-window normalization, standardizing the input buffer so the 1D-CNN classifies the relative geometric shape of the distress rather than relying on absolute g-force amplitudes that scale with vehicle weight."
>
> **4. The Synthetic Adaptation Pathway (Future Scaling):**  
> "Finally, if a municipal fleet introduces heavier vehicles like pickup trucks, our framework does not require weeks of manual road re-surveying. Our Quarter-Car simulation model (Section 2.1.11) allows us to simply update the vehicle mass and spring constants ($m_s, m_u, k_s, k_t$) in our Python synthesis script. This generates vehicle-adapted synthetic training data in minutes, allowing the 1D-CNN classification head to be fine-tuned via transfer learning."

---

## 5. Summary of Future Work Recommendations (For Chapter 5)

When drafting Chapter 5 (Conclusions and Recommendations), include these specific items:
1. **Multi-Vehicle Fleet Evaluation:** Conduct comparative field runs using identical sensor mounts across three vehicle classes: a compact sedan, a mid-size SUV, and a commercial utility pickup.
2. **Transfer Learning Benchmark:** Evaluate the classification accuracy of a sedan-trained 1D-CNN on an SUV before and after fine-tuning the final dense classification head with Quarter-Car synthetic profiles.
3. **Firmware Vehicle Presets:** Implement an on-device vehicle configuration profile stored in ESP32-S3 Non-Volatile Storage (NVS) allowing technicians to select the vehicle type during installation.
