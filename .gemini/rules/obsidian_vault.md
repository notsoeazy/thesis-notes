# Antigravity Rule: Obsidian Memory Vault Integration & Maintenance

## Purpose
This project root (`/home/notsoeazy/Documents/Thesis`) functions as an **Obsidian Memory Vault** containing all technical research, system architecture, signal processing algorithms, hardware specifications, and evaluation protocols for the **TrackSense IoT Road Hazard Detection System** thesis project.

Antigravity MUST use this vault as its persistent memory store and keep it continuously synchronized as project work progresses.

---

## 1. Information Retrieval Protocol
- **Primary Entry Point:** Always read `00 - Meta/Dashboard & Index.md` (Map of Content) first to locate relevant project context, system requirements, or architectural decisions.
- **Context Awareness:** Before proposing or modifying code (firmware C++, Rails API, React dashboard, or Docker configs), inspect existing system specifications in:
  - Hardware specs: `02 - System Architecture/Hardware Architecture & Wiring.md`
  - Signal processing & filtering: `01 - Topic Overview & Research/Signal Processing Methods.md`
  - Hazard signatures: `01 - Topic Overview & Research/Road Hazard Classification Criteria.md`
  - Firmware & FreeRTOS structure: `02 - System Architecture/Firmware Design & FreeRTOS Logic.md`
  - Cloud Backend & PostGIS: `02 - System Architecture/Cloud Backend & GIS Dashboard.md`
  - Literature repository: `05 - Research Papers/Research Paper Index.md`

---

## 2. Formatting & Visual Guidelines
- **No Emojis in Titles/Headers:** Keep titles and section headers clean, academic, and professional. Avoid decorative emojis in headings.
- **Mermaid Diagrams:** Use standard Mermaid diagrams (`flowchart`, `sequenceDiagram`, `gantt`, `graph TD`, `mindmap`) for architectural flows, hardware schematics, and signal processing steps.

---

## 3. Research Paper Analysis Protocol
When new PDF or text research papers are added to `05 - Research Papers/` (or requested for analysis):

1. **Scan & Extract:** Read the paper content to extract core methodology, sensor setups, DSP filtering techniques, machine learning models, baseline thresholds, and performance metrics (Precision, Recall, F1).
2. **Generate Literature Review Note:** Create a markdown summary note in `05 - Research Papers/Literature Reviews/` using `00 - Meta/Templates/Research Paper Review Template.md`.
3. **Update Inventory Table:** Add the new paper entry to the table in `05 - Research Papers/Research Paper Index.md`.
4. **Cross-Reference & Synthesize Insights:** Update core technical notes (e.g. `01 - Topic Overview & Research/Signal Processing Methods.md`) with key insights, algorithm improvements, or benchmark comparisons derived from the paper.

---

## 4. Vault Update & Synchronization Protocol
Whenever code, hardware configurations, signal processing logic, circuit schematics, or experimental findings are added, updated, or refactored:

1. **Update Existing Notes:** Modify corresponding markdown notes in `01`, `02`, `03`, `04`, or `05` to reflect the latest design decisions or implementations.
2. **Create New Notes Using Templates:** If a new component, algorithm, or test suite is introduced, create a new note in the appropriate directory using templates in `00 - Meta/Templates/`.
3. **Maintain Wikilink Graph Integrity:** Use standard Obsidian Wikilink syntax `[[Note Title]]` for cross-references to preserve Obsidian's interactive Graph View connectivity.
4. **Update Master Index (MOC):** Ensure `00 - Meta/Dashboard & Index.md` is updated with Wikilinks to any newly created notes.
5. **Preserve Frontmatter:** Every markdown note must maintain YAML frontmatter with `title`, `type`, `status`, and `tags`.

---

## 5. Visual & Mindmap Maintenance
- When structural changes occur in system architecture, update both `04 - Mindmaps & Canvas/TrackSense Visual Mindmap.md` (Mermaid diagram) and `04 - Mindmaps & Canvas/TrackSense Mindmap.canvas` (Obsidian Canvas JSON).
