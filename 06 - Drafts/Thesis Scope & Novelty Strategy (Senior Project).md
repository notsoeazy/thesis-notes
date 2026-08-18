---
title: Thesis Scope & Novelty Strategy (Senior Project)
date: 2026-08-13
tags:
  - thesis/strategy
  - research/novelty
  - draft
type: note
status: draft
---

# Thesis Scope & Novelty Strategy: TrackSense

## Executive Summary
This document establishes the streamlined, defensible scope for the **TrackSense** undergraduate senior thesis. While accelerometer-based pothole detection has foundational roots dating back to 2008, simple single-vehicle acceleration thresholding is saturated. This project carves out a clear, high-impact academic contribution by combining **Lightweight Server-Side Machine Learning** with a **Multi-User Crowdsourced Spatial Validation Engine**.

---

## 1. Academic Justification & Contribution

### The Defense Panel's Core Question
> *"There are already numerous studies using accelerometers to detect potholes. What is the unique contribution of your undergraduate thesis?"*

### The Defensible Answer
> *"Individual IMU sensors in moving vehicles are inherently noisy and prone to false positives from transient events (e.g., driver dropping the device, hitting small debris, sharp braking, suspension sway). Our study develops an end-to-end system that addresses this problem through a two-stage pipeline:*
> 1. *A **Server-Side Lightweight Machine Learning Classifier** that extracts statistical time-domain features to accurately categorize road anomalies (Potholes vs. Speed Bumps vs. Uneven Pavements vs. Normal Roads).*
> 2. *A **Crowdsourced Spatial Consensus Engine** that aggregates telemetry from multiple vehicle passes using radius clustering and confidence scoring, effectively eliminating single-pass false positives and validating persistent road defects for municipal maintenance planning."*

---

## 2. Strategic Comparison: What to Avoid vs. What We Are Building

| Dimension | Saturated / Anti-Pattern (Avoid) | TrackSense Approach (Our Scope) |
| :--- | :--- | :--- |
| **Edge Hardware Complexity** | Risky under-car wiring / dual control-arm mounting exposed to water and mud. | **Enclosed cabin/dashboard single-unit** (ESP32 + MPU6050 + GPS), plug-and-play and durable. |
| **Data Transmission** | Streaming continuous 100 Hz raw telemetry over cellular (bandwidth/cost prohibitive). | **Event-triggered transmission**: ESP32 detects candidate vibration shocks and uploads a short 1.5-second buffer (~150 samples). |
| **Classification Logic** | Static single-axis threshold ($|a_z| > T$). | **Server-Side scikit-learn ML** (Random Forest / Decision Tree) using 7 extracted time-domain features. |
| **Validation Layer** | Plotting raw, unverified single-vehicle GPS pins on a map. | **Multi-pass spatial clustering & confidence scoring** (Candidate vs. Verified Hazard). |
| **Target User Value** | Academic toy prototype with no practical LGU workflow. | **Actionable LGU Web GIS Dashboard** with severity grading and maintenance tracking. |

---

## 3. High-Level System Architecture

```mermaid
flowchart TD
    subgraph Vehicle ["In-Vehicle Edge Unit"]
        A[ESP32 + MPU6050 + GPS] -->|100Hz IMU Polling| B[Firmware Peak/Shock Detector]
        B -->|Event Triggered| C[Send 1.5s Data Buffer + GPS]
    end

    subgraph Server ["Server-Side Processing & Cloud"]
        C -->|Wi-Fi / Cellular API| D[Feature Extraction Engine]
        D -->|7 Features| E[Lightweight ML Classifier\nRandom Forest / Decision Tree]
        E -->|Predicted Hazard Class| F[Crowdsourced Spatial Validation Engine]
        F -->|Radius Proximity & Hit Counter| G[(PostGIS / SQL Database)]
    end

    subgraph Dashboard ["LGU GIS Web Dashboard"]
        G --> H[Interactive Hazard Map]
        H --> I[Unverified Candidates: Yellow Dot]
        H --> J[Verified Hazards: Red Marker]
        H --> K[Maintenance Status & Export Reports]
    end
```

---

## 4. Key Notes in this Draft Series
- [[Literature Review Summary & Paper Compendium]] — Comprehensive review of foundational and recent 2020–2025 papers.
- [[Server-Side ML Hazard Classification Architecture]] — Feature extraction formulas, model comparison, and training protocol.
- [[Crowdsourced Spatial Validation Engine]] — Clustering algorithm, confidence state machine, and decay logic.
- [[Senior Project Implementation & Evaluation Plan]] — Practical hardware roadmap and 3 core thesis experiments.

---
*Created on 2026-08-13 | TrackSense Vault Draft Series*
