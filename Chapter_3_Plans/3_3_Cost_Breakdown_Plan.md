---
title: "Chapter 3: 3.3 Cost Breakdown Plan"
type: thesis-plan
status: active
created: 2026-08-28
tags:
  - thesis/methodology
  - chapter-3
  - cost-breakdown
  - bom
---

# Section 3.3: Project Cost Breakdown & BOM Plan

This document provides the drafting structure, itemized Bill of Materials (BOM), expense categorization, and scaling analysis for **Section 3.3 (Project Cost Breakdown)** of Chapter 3.

---

## 1. Section Hierarchy & Structural Overview

```markdown
3.3 Bill of Materials & Project Cost Breakdown
    3.3.1 Hardware Component Specifications & Unit Pricing
    3.3.2 Enclosure, Mounting, & Power Supply Expenses
    3.3.3 Operational Telemetry & Cloud Infrastructure Costs
    3.3.4 Economic Feasibility: Prototyping vs. Production Scaling
```

### Bibliographic Cross-References
* Master Repository: [[Master_Project_References]]
* Contextual Reference: *Sattar et al. (2024)* regarding economic viability of IoT-based road monitoring over dedicated profilometer survey vehicles.

---

## 2. Detailed Subsection Drafting Guidelines

### 3.3.1 Itemized Bill of Materials (BOM) Table
The edge unit is engineered to be **low-cost**, providing an economical alternative to specialized laser road inspection vehicles (profilometers) that cost tens of thousands of dollars.

| Item No. | Component Description | Model / Specification | Qty | Estimated Unit Cost (PHP) | Estimated Unit Cost (USD) | Function in System |
| :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| 1 | Microcontroller Unit | ESP32-WROOM-32 (Dual-Core 240 MHz) | 1 | ₱280.00 | $5.00 | Core processing, filtering, & TFLite inference |
| 2 | Inertial Measurement Unit | MPU6050 (6-DOF Accel + Gyro) | 1 | ₱120.00 | $2.15 | 100 Hz road vibration & orientation sensing |
| 3 | Satellite Positioning Module | NEO-6M GPS with Ceramic Antenna | 1 | ₱320.00 | $5.70 | Geographic tagging & ground speed tracking |
| 4 | Cellular Telemetry Modem | SIM7600G-H LTE Cat-4 Module | 1 | ₱1,850.00 | $33.00 | Wireless cloud transmission of hazard reports |
| 5 | DC-DC Step-Down Converter | LM2596 Buck Converter (12V to 5V 3A) | 1 | ₱85.00 | $1.50 | Regulates vehicle accessory power to 5V |
| 6 | Backup Power Buffer | 18650 Li-Ion Cell (2600mAh) + TP4056 | 1 | ₱220.00 | $3.90 | Prevents power brownout during engine crank |
| 7 | Weatherproof Enclosure | IP65 ABS Junction Box (150x100x70mm) | 1 | ₱260.00 | $4.65 | Shields electronics from water, dust, & heat |
| 8 | Structural Mounting Hardware | Aluminum L-bracket & Rubber Isolators | 1 set | ₱150.00 | $2.70 | Rigid, vibration-isolated vehicle frame mount |
| 9 | Wiring Harness & Connectors | JST-XH cables, automotive wiring loom | 1 set | ₱180.00 | $3.20 | Inter-module power and communication wiring |
| 10 | Local Logging Storage | MicroSD Card SPI Module + 32GB Card | 1 | ₱290.00 | $5.20 | High-speed backup raw telemetry logging |
| **Total Hardware Cost** | | | | **₱3,755.00** | **~$67.00** | **Single Vehicle Edge Sensing Unit** |

---

### 3.3.2 Operational & Cloud Telemetry Expenses
In addition to physical hardware, operational costs must be documented for full thesis transparency:
1. **Cellular IoT SIM Subscription:** Pre-paid or IoT M2M SIM card using standard cellular data. Because only validated hazard events are transmitted (averaging $\approx 250\text{ bytes}$ per JSON report), monthly data consumption per vehicle is estimated below $50\text{ MB}$ ($\approx \text{₱50.00 / \$0.90 per month}$).
2. **Cloud Hosting & Serverless Database:** PostgreSQL with PostGIS database hosted on a low-tier cloud instance (e.g., DigitalOcean, AWS EC2, or local school server during testing), estimated at $\approx \text{₱300.00 / \$5.50 per month}$.

---

### 3.3.3 Prototyping vs. Production Scaling Analysis
* **Prototyping Cost:** Demonstrates that a fully functioning prototype can be built for under **₱4,000 (~$70)** using off-the-shelf breakout modules.
* **Commercial Production Scaling:** Custom integrated PCB fabrication (consolidating ESP32, MPU6050, and power circuitry onto a single board) produced in quantities of 100+ units can reduce the bill of materials to **$\approx \text{₱2,200.00 (~$40)}$** per unit.
* **Comparative ROI:** Contrasted against commercial road profiling and laser scanning equipment (e.g., Dynatest, ROMDAS costing $>\$50,000$), TrackSense provides an accessible crowdsensing paradigm for local road authorities.

---

## 3. Checklist for Drafting Section 3.3
* [ ] Ensure all prices reflect current local market rates (Philippine Pesos and USD equivalents).
* [ ] Verify that power backup (TP4056 + battery) and weatherproof housing are explicitly accounted for.
* [ ] Emphasize the edge computing cost advantage: edge inference dramatically reduces cellular data transmission expenses.
* [ ] Cross-link with [[00_Chapter_3_Master_Overview_Plan]] and [[Master_Project_References]].
