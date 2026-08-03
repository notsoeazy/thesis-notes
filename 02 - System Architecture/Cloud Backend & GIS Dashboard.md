---
title: Cloud Backend & GIS Dashboard
type: architecture
status: active
tags:
  - backend/gis
  - architecture
---

# Cloud Backend & Web GIS Dashboard Architecture

The backend infrastructure receives raw sensor hazard logs, cleans and deduplicates spatial points, and displays interactive road condition maps for Local Government Unit (LGU) public works officers.

---

## 1. Stack Specifications
- **Framework:** Ruby on Rails (REST API API-only mode / ActionCable for live updates)
- **Database:** PostgreSQL + PostGIS (spatial geometry extension)
- **Containerization:** Docker & Docker Compose
- **Frontend / GIS:** React.js / Vanilla JS + Leaflet.js / OpenStreetMap
- **Spatial Clustering Engine:** PostGIS `ST_ClusterDBSCAN`

---

## 2. Spatial Processing & Deduplication Pipeline

```mermaid
sequenceDiagram
    participant ESP32 as TrackSense Edge Unit
    participant Rails as Rails REST API
    participant PostGIS as PostgreSQL PostGIS
    participant Dash as LGU GIS Dashboard

    ESP32->>Rails: POST /api/v1/hazards (JSON Payload)
    Rails->>PostGIS: INSERT ST_SetSRID(ST_MakePoint(lng, lat), 4326)
    PostGIS->>PostGIS: Execute ST_ClusterDBSCAN (3m radius)
    PostGIS-->>Rails: Updated Centroid & Hazard Confidence Score
    Rails-->>Dash: ActionCable WebSocket Push (Live Map Update)
```

---

## 3. Spatial Deduplication Algorithm (DBSCAN)
Multiple vehicles equipped with TrackSense passing over the same pothole will report slightly different GPS coordinates ($\pm 3$ meters).

To prevent map cluttering and produce a single authoritative hazard marker with a high confidence rating:
1. `ST_ClusterDBSCAN(geom, eps := 0.00003, minpoints := 2)` groups points within $\approx 3$ meters.
2. Centroid calculation: `ST_Centroid(ST_Collect(geom))` determines the precise pothole location.
3. Verification rating increases as more distinct vehicle IDs report the same cluster ($\text{Count} > 3 \rightarrow \text{Confirmed Hazard}$).

---

## 4. LGU Dashboard Features
- **Live Interactive Map:** Color-coded pins (Red = High Severity Pothole, Yellow = Medium Pothole, Blue = Uneven Pavement).
- **Hazard Heatmap Layer:** Identifies heavily damaged road stretches requiring full re-paving.
- **Maintenance Action Workflow:** LGU admins can mark hazards as `Reported`, `Scheduled for Repair`, or `Repaired`.
- **CSV / PDF Export:** Generates road maintenance reports for municipal budgeting.

---

## 5. Related Notes
- [[TrackSense System Overview]]
- [[Firmware Design & FreeRTOS Logic]]
- [[Phase Roadmap & Methodology]]
- [[Dashboard & Index]]
