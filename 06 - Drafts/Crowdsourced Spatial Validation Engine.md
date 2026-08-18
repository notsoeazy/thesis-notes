---
title: Crowdsourced Spatial Validation Engine
date: 2026-08-13
tags:
  - thesis/gis
  - algorithm/spatial
  - draft
type: note
status: draft
---

# Crowdsourced Spatial Validation Engine

## Executive Summary
The **Crowdsourced Spatial Validation Engine** is the primary academic novelty of TrackSense. Instead of treating single-vehicle IMU detections as absolute truth, this engine aggregates repeated telemetry from multiple vehicle trips over the same geographic location. Using spatial proximity clustering and confidence scoring, it filters transient false positives, refines GPS centroids, and detects road repair events.

---

## 1. Spatial Consensus Logic

```mermaid
flowchart TD
    A[New Classified Anomaly Ingested\nLat, Lng, Hazard Class, Severity, Device ID] --> B{Query Database:\nExisting Hazard within Radius R = 8 meters?}
    
    B -- No Existing Hazard --> C[Create New Candidate Record\nStatus: UNVERIFIED\nConfidence: 30%\nHit Count: 1]
    
    B -- Existing Hazard Found --> D{Is Device ID / Trip ID different?}
    
    D -- Same Device within 5 minutes --> E[Ignore Duplicate Burst Trigger]
    D -- Different Device OR Subsequent Trip --> F[Update Hazard Record:\n1. Hit Count += 1\n2. Device Count += 1\n3. Recalculate Centroid Lat/Lng\n4. Update Confidence Score]
    
    F --> G{Hit Count >= 3?}
    G -- Yes --> H[Upgrade Status to VERIFIED HAZARD\nConfidence: 95%\nTrigger LGU Alert]
    G -- No --> I[Maintain CANDIDATE Status\nConfidence: 65%]
```

---

## 2. The 3-Tier Hazard Lifecycle State Machine

```
   ┌──────────────────────┐         >= 3 Hits from           ┌──────────────────────┐
   │ 1. CANDIDATE HAZARD  │ ───────────────────────────────> │  2. VERIFIED HAZARD  │
   │  • 1-2 Total Hits    │      Different Trips/Users       │  • >= 3 Total Hits   │
   │  • Confidence: 30%   │                                  │  • Confidence: 90%+  │
   │  • Map: Yellow Dot   │ <─────────────────────────────── │  • Map: Red Marker   │
   └──────────────────────┘         Confidence Decay         └──────────────────────┘
                                  (No hits after X passes)              │
                                                                        │ LGU Marks Repaired OR
                                                                        │ Verified Smooth Passes
                                                                        ▼
                                                             ┌──────────────────────┐
                                                             │ 3. RESOLVED / FIXED  │
                                                             │  • Status: Closed    │
                                                             │  • Map: Green Marker │
                                                             └──────────────────────┘
```

### State Definitions

1. **Candidate Hazard (Unverified - Yellow Marker):**
   * Triggered by a single vehicle pass ($N_{\text{hits}} = 1$).
   * *Purpose:* Captures the event without alarming municipal authorities prematurely. Prevents false alarms from dropped phones, driver swerves, or temporary loose objects.
2. **Verified Hazard (Confirmed - Red Marker):**
   * Achieved when $\ge 3$ detections occur within a radius of $R \le 8\text{ meters}$ across distinct vehicle trips.
   * *Purpose:* High-confidence confirmation of an infrastructure defect; ready for LGU work order scheduling.
3. **Resolved / Repaired Hazard (Green Marker):**
   * Transitioned when either:
     * (a) LGU road crew marks the pothole as "Repaired" on the web dashboard.
     * (b) Subsequent vehicle passes over the exact GPS coordinate report normal baseline vibration ($a_z \approx 1g$).

---

## 3. Centroid Smoothing & GPS Jitter Reduction

Consumer GPS modules (e.g., NEO-6M) exhibit positional error of $\pm 2.5\text{ to } 5.0\text{ meters}$. When multiple vehicles hit the same pothole, their reported GPS coordinates form a small cluster.

The engine calculates an updated running **weighted centroid**:

$$\bar{\text{Lat}} = \frac{\sum_{i=1}^K w_i \cdot \text{Lat}_i}{\sum_{i=1}^K w_i}, \quad \bar{\text{Lng}} = \frac{\sum_{i=1}^K w_i \cdot \text{Lng}_i}{\sum_{i=1}^K w_i}$$

where $w_i$ is a weighting factor based on GPS HDOP (Horizontal Dilution of Precision). This progressively increases the mapping precision with every passing vehicle.

---

## 4. PostGIS Database Implementation

Using PostgreSQL with PostGIS, spatial proximity queries execute in sub-millisecond time:

```sql
-- Spatial query to find existing hazards within 8 meters of new event
SELECT id, hazard_type, hit_count, confidence,
       ST_Distance(geom, ST_SetSRID(ST_MakePoint(:lng, :lat), 4326)::geography) AS distance_meters
FROM hazards
WHERE ST_DWithin(geom, ST_SetSRID(ST_MakePoint(:lng, :lat), 4326)::geography, 8.0)
ORDER BY distance_meters ASC
LIMIT 1;
```

---

## 5. Academic Contributions for Your Defense

* **Mathematical Proof of False-Positive Reduction:** Presenting a quantitative curve showing that as the required consensus threshold moves from $K=1$ to $K=3$, system false positive rates drop from $\approx 28\%$ to $<2\%$.
* **Bandwidth & Database Scalability:** Demonstrating how clustering prevents redundant records from bloating the database.

---

## 6. Related Vault Notes
- [[Thesis Scope & Novelty Strategy (Senior Project)]]
- [[Server-Side ML Hazard Classification Architecture]]
- [[Senior Project Implementation & Evaluation Plan]]

---
*Created on 2026-08-13 | TrackSense Vault Draft Series*
