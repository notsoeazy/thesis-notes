---
title: TrackSense Thesis Master Dashboard & Index
type: moc
tags:
  - thesis/index
  - moc
---

# TrackSense: Master Thesis Dashboard & Knowledge Base

Welcome to the **TrackSense Memory Vault**. This vault serves as the centralized knowledge repository, system design documentation, and research log for the IoT Road Hazard Detection & Live Mapping System thesis.

---

## Quick Navigation Map (MOC)

### 1. Topic Overview & Research
- [[TrackSense System Overview]] — Background, problem statement, research questions & objectives.
- [[Signal Processing & Filtering Methods]] — Digital filters (Butterworth, High-Pass, Low-Pass, Kalman) and thresholding algorithms.
- [[Road Hazard Classification Criteria]] — Vibration signatures of Potholes vs Speed Bumps vs Cracks vs Uneven Pavement.

### 2. System Architecture
- [[Hardware Architecture & Wiring]] — ESP32, MPU6050 IMU, NEO-6M GPS, SIM7600 LTE module, and power management schematics.
- [[Firmware Design & FreeRTOS Logic]] — Dual-core task distribution, 100Hz IMU sampling queue, Z-axis detection logic, GPS tagging.
- [[Cloud Backend & GIS Dashboard]] — Ruby on Rails API, PostGIS spatial clustering (DBSCAN), Docker setup, Leaflet.js dashboard.

### 3. Implementation & Evaluation
- [[Phase Roadmap & Methodology]] — 6-Phase development roadmap from hardware assembly to LGU deployment.
- [[Testing & Validation Metrics]] — Evaluation protocols for Precision, Recall, False-Positive reduction, and Latency benchmarking.

### 4. Mindmaps & Diagrams
- [[TrackSense Visual Mindmap]] — Interactive Mermaid structure & mindmap note.
- `04 - Mindmaps & Canvas/TrackSense Mindmap.canvas` — Visual Canvas file for Obsidian.

### 5. Research Papers & Literature Repository
- [[Research Paper Index]] — Central repository index for uploaded PDFs and literature review summary notes.

### 6. Senior Project Drafts & Refined Strategy
- [[Thesis Scope & Novelty Strategy (Senior Project)]] — Core academic contribution, scope refinement, and defense positioning.
- [[Literature Review Summary & Paper Compendium]] — Comprehensive compendium of foundational (2008) and modern (2020–2025) papers.
- [[Server-Side ML Hazard Classification Architecture]] — 4-Class classification, 7 time-domain features, and scikit-learn training.
- [[Crowdsourced Spatial Validation Engine]] — Radius consensus, 3-tier lifecycle state machine, and centroid smoothing.
- [[Senior Project Implementation & Evaluation Plan]] — Roadmap and 3 core thesis experiments (Confusion matrix, false-alarm reduction, latency).

---

## System Tags
- `#thesis/topic` `#hardware/component` `#firmware/dsp` `#algorithm` `#backend/gis` `#evaluation` `#research/papers`

---

## Antigravity AI Rules
This vault is linked to Antigravity AI via `.gemini/rules/obsidian_vault.md`. The AI will refer to and update notes in this vault throughout the thesis development lifecycle.
