import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank_layout = prs.slide_layouts[6]

# Theme Colors
C_NAVY = RGBColor(15, 23, 42)          # #0F172A
C_BLUE = RGBColor(37, 99, 235)         # #2563EB
C_TEAL = RGBColor(13, 148, 136)        # #0D9488
C_SLATE = RGBColor(71, 85, 105)        # #475569
C_LIGHT_BG = RGBColor(248, 250, 252)   # #F8FAFC
C_CARD_BG = RGBColor(255, 255, 255)
C_CARD_BORDER = RGBColor(226, 232, 240)
C_WHITE = RGBColor(255, 255, 255)
C_ACCENT_BG = RGBColor(239, 246, 255)  # Light blue card bg

def add_header(slide, title, category="PROJECT TRACKSENSE"):
    cat_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(10), Inches(0.35))
    tf_c = cat_box.text_frame
    tf_c.word_wrap = True
    p_c = tf_c.paragraphs[0]
    p_c.text = category.upper()
    p_c.font.size = Pt(10)
    p_c.font.bold = True
    p_c.font.color.rgb = C_BLUE
    
    t_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.7), Inches(11.7), Inches(0.6))
    tf_t = t_box.text_frame
    tf_t.word_wrap = True
    p_t = tf_t.paragraphs[0]
    p_t.text = title
    p_t.font.size = Pt(22)
    p_t.font.bold = True
    p_t.font.color.rgb = C_NAVY

def create_card(slide, left, top, width, height, bg_color=C_CARD_BG, border_color=C_CARD_BORDER):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = bg_color
    shape.line.color.rgb = border_color
    shape.line.width = Pt(1.2)
    return shape

def add_image_placeholder(slide, left, top, width, height, label="INSERT DIAGRAM / IMAGE HERE"):
    rect = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    rect.fill.solid()
    rect.fill.fore_color.rgb = RGBColor(241, 245, 249) # Slate-100
    rect.line.color.rgb = RGBColor(203, 213, 225) # Slate-300
    rect.line.width = Pt(1.5)
    tf = rect.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = f"[ {label} ]"
    p.alignment = PP_ALIGN.CENTER
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = RGBColor(148, 163, 184)
    return rect

# ==========================================
# SLIDE 1: Title Slide
# ==========================================
s1 = prs.slides.add_slide(blank_layout)
bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
bg1.fill.solid()
bg1.fill.fore_color.rgb = C_NAVY
bg1.line.fill.background()

bar1 = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.2), Inches(1.2), Inches(0.15), Inches(3.6))
bar1.fill.solid()
bar1.fill.fore_color.rgb = C_BLUE
bar1.line.fill.background()

tb1 = s1.shapes.add_textbox(Inches(1.5), Inches(1.1), Inches(10.5), Inches(2.2))
tf1 = tb1.text_frame
tf1.word_wrap = True
p = tf1.paragraphs[0]
p.text = "PROJECT TRACKSENSE"
p.font.size = Pt(13)
p.font.bold = True
p.font.color.rgb = RGBColor(96, 165, 250)

p2 = tf1.add_paragraph()
p2.text = "An Edge-Computed Road Hazard Monitoring System Using Inertial Vibration Sensing, TinyML 1D-CNN, and Web GIS Hazard Mapping"
p2.font.size = Pt(26)
p2.font.bold = True
p2.font.color.rgb = C_WHITE
p2.space_before = Pt(8)

p3 = tf1.add_paragraph()
p3.text = "BS Computer Engineering — Title Defense Presentation"
p3.font.size = Pt(14)
p3.font.color.rgb = RGBColor(203, 213, 225)
p3.space_before = Pt(14)

authors_box = s1.shapes.add_textbox(Inches(1.5), Inches(4.7), Inches(10.5), Inches(1.8))
tf_a = authors_box.text_frame
p_a1 = tf_a.paragraphs[0]
p_a1.text = "Researchers:"
p_a1.font.size = Pt(11)
p_a1.font.bold = True
p_a1.font.color.rgb = RGBColor(148, 163, 184)

p_a2 = tf_a.add_paragraph()
p_a2.text = "John Ezekiel L. Gonzales   •   Matt Rayner P. Santiago   •   Manuel Gian A. Tipay"
p_a2.font.size = Pt(15)
p_a2.font.bold = True
p_a2.font.color.rgb = C_WHITE
p_a2.space_before = Pt(4)

p_a3 = tf_a.add_paragraph()
p_a3.text = "Department of Computer Engineering  |  Ateneo de Naga University  |  September 2026"
p_a3.font.size = Pt(12)
p_a3.font.color.rgb = RGBColor(203, 213, 225)
p_a3.space_before = Pt(6)

# ==========================================
# SLIDE 2: Background & Problem Statement
# ==========================================
s2 = prs.slides.add_slide(blank_layout)
add_header(s2, "Background & Problem Statement", "Introduction")

cards_data = [
    ("The Road Hazard Reality", [
        "Potholes, surface cracks, and uneven roads cause severe tire/suspension wear and sudden traffic accidents.",
        "Road infrastructure deterioration is a major factor in global and local traffic safety risks.",
        "Local transport operators and daily commuters face recurrent vehicle repair expenses."
    ], Inches(0.8), Inches(1.6), Inches(3.6), Inches(5.1)),
    
    ("The Municipal Bottleneck", [
        "Local Government Units (LGUs) currently rely on visual manual surveys or reactive citizen complaints.",
        "Surveys are labor-intensive, hazardous, and infrequent across secondary roads.",
        "Damages are often reported only after vehicular accidents or breakdowns have already occurred."
    ], Inches(4.8), Inches(1.6), Inches(3.6), Inches(5.1)),
    
    ("Existing Technological Gaps", [
        "Camera & Vision Systems: Heavy compute demand, privacy concerns, and unreliable in darkness or rain.",
        "Conventional IoT Sensing: Continuous raw streaming incurs heavy cellular data and bandwidth costs.",
        "Naive Thresholding: Frequently confuses benign speed bumps and sharp vehicle turns with potholes."
    ], Inches(8.8), Inches(1.6), Inches(3.7), Inches(5.1))
]

for title, bullets, l, t, w, h in cards_data:
    create_card(s2, l, t, w, h)
    tb = s2.shapes.add_textbox(l + Inches(0.2), t + Inches(0.2), w - Inches(0.4), h - Inches(0.4))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = C_BLUE
    
    for b in bullets:
        p_b = tf.add_paragraph()
        p_b.text = "• " + b
        p_b.font.size = Pt(11.5)
        p_b.font.color.rgb = C_SLATE
        p_b.space_before = Pt(10)

# ==========================================
# SLIDE 3: Objectives of the Study
# ==========================================
s3 = prs.slides.add_slide(blank_layout)
add_header(s3, "Objectives of the Study", "Research Goals")

create_card(s3, Inches(0.8), Inches(1.5), Inches(11.7), Inches(1.1), bg_color=C_ACCENT_BG, border_color=C_BLUE)
tb_gen = s3.shapes.add_textbox(Inches(1.0), Inches(1.55), Inches(11.3), Inches(0.95))
tf_g = tb_gen.text_frame
tf_g.word_wrap = True
p_gh = tf_g.paragraphs[0]
p_gh.text = "GENERAL OBJECTIVE"
p_gh.font.size = Pt(10.5)
p_gh.font.bold = True
p_gh.font.color.rgb = C_BLUE

p_gb = tf_g.add_paragraph()
p_gb.text = "To design, develop, and evaluate an edge-computed road hazard monitoring and mapping system (TrackSense) that integrates vehicle-mounted inertial sensing, embedded TinyML classification, and an interactive municipal Web GIS dashboard."
p_gb.font.size = Pt(12)
p_gb.font.bold = True
p_gb.font.color.rgb = C_NAVY
p_gb.space_before = Pt(2)

spec_objs = [
    ("1. Hardware Telemetry Unit", "Design and develop a vehicle-mounted sensing unit to collect synchronized vibration and GPS data while the vehicle is in motion."),
    ("2. Road Vibration Dataset", "Collect and annotate a road vibration dataset covering five surface classes (potholes, speed bumps, cracks, uneven pavement, normal road) in Naga City."),
    ("3. Edge TinyML Classifier", "Train and deploy a quantized deep learning classifier directly on the microcontroller for real-time inference without streaming raw data."),
    ("4. Spatial Deduplication Pipeline", "Implement a telemetry pipeline and spatial clustering algorithm to consolidate duplicate detections of the same physical defect into verified markers."),
    ("5. Municipal Web GIS Dashboard", "Develop an interactive web dashboard providing color-coded hazard severity mapping, defect shockwave verification, and maintenance status tracking.")
]

lefts = [Inches(0.8), Inches(6.8), Inches(0.8), Inches(6.8), Inches(0.8)]
tops = [Inches(2.8), Inches(2.8), Inches(4.2), Inches(4.2), Inches(5.6)]
widths = [Inches(5.7), Inches(5.7), Inches(5.7), Inches(5.7), Inches(11.7)]
heights = [Inches(1.25), Inches(1.25), Inches(1.25), Inches(1.25), Inches(1.25)]

for idx, (title, desc) in enumerate(spec_objs):
    l, t, w, h = lefts[idx], tops[idx], widths[idx], heights[idx]
    create_card(s3, l, t, w, h)
    tb = s3.shapes.add_textbox(l + Inches(0.2), t + Inches(0.12), w - Inches(0.4), h - Inches(0.24))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = C_BLUE
    
    p_d = tf.add_paragraph()
    p_d.text = desc
    p_d.font.size = Pt(11)
    p_d.font.color.rgb = C_SLATE
    p_d.space_before = Pt(4)

# ==========================================
# SLIDE 4: Related Literature (Part 1)
# ==========================================
s4 = prs.slides.add_slide(blank_layout)
add_header(s4, "Related Literature: Edge Computing & Embedded Deep Learning", "State of the Art (Part 1)")

lit1 = [
    ("Daud et al. (2023)", "Edge Computing for Pavement Roughness", [
        "Methodology: Axle-mounted microcontroller with an IMU and GPS predicting overall road roughness (International Roughness Index) using embedded machine learning.",
        "Technology: ESP32 microcontroller, MEMS IMU, GPS receiver, embedded regression models.",
        "Key Results: Achieved 96.76% accuracy on uniform asphalt highways, but dropped to 63.15% on heterogeneous unpaved roads.",
        "Difference to TrackSense: Daud et al. only predicts an aggregate roughness score over road segments. TrackSense classifies discrete localized hazard classes (isolating potholes from speed bumps)."
    ], Inches(0.8), Inches(1.6), Inches(5.6), Inches(5.2)),

    ("Arce-Saenz et al. (2026)", "Real-Time Embedded Deep Learning Classification", [
        "Methodology: Deployed a hybrid deep learning model on a vehicle suspension IMU array using an automotive embedded computer.",
        "Technology: dSPACE MicroAutoBox III (industrial automotive PC), multi-IMU suspension array, ROS 2, hybrid 1D-CNN + LSTM.",
        "Key Results: Achieved 4.05 ms inference latency and 0.8751 weighted F1-score across five surface types in real time.",
        "Difference to TrackSense: Relies on an industrial computer costing thousands of dollars. TrackSense deploys a quantized TinyML model on an ultra-low-cost ESP32 suitable for public fleets."
    ], Inches(6.9), Inches(1.6), Inches(5.6), Inches(5.2))
]

for author, topic, pts, l, t, w, h in lit1:
    create_card(s4, l, t, w, h)
    tb = s4.shapes.add_textbox(l + Inches(0.25), t + Inches(0.2), w - Inches(0.5), h - Inches(0.4))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = author
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = C_BLUE
    
    p_t = tf.add_paragraph()
    p_t.text = topic
    p_t.font.size = Pt(11)
    p_t.font.bold = True
    p_t.font.color.rgb = C_NAVY
    p_t.space_before = Pt(2)
    
    for pt in pts:
        p_pt = tf.add_paragraph()
        p_pt.text = "• " + pt
        p_pt.font.size = Pt(10.5)
        p_pt.font.color.rgb = C_SLATE
        p_pt.space_before = Pt(6)

# ==========================================
# SLIDE 5: Related Literature (Part 2)
# ==========================================
s5 = prs.slides.add_slide(blank_layout)
add_header(s5, "Related Literature: Vehicle Dynamics & Spatial Clustering", "State of the Art (Part 2)")

lit2 = [
    ("Carlos et al. (2018)", "Speed & Terrain Incline Dynamics (RoADS)", [
        "Methodology: Evaluated how vehicle speed and terrain slope degrade vibration-based anomaly detection across 30 road segments.",
        "Technology: Smartphone tri-axial accelerometer, statistical and wavelet features, SVM classifier, Pothole Lab dataset.",
        "Key Results: Heuristic thresholds failed when speed or slope changed; supervised machine learning significantly outperformed thresholding.",
        "Difference to TrackSense: Treated speed and slope as noise to be filtered out. TrackSense directly injects speed into the neural network and uses slope in the hazard priority matrix."
    ], Inches(0.8), Inches(1.6), Inches(5.6), Inches(5.2)),

    ("Al-Sabbagh et al. (2023)", "Spatial Clustering for Crowdsensed Road Anomalies", [
        "Methodology: Applied spatial clustering (DBSCAN) to group crowdsourced GPS detections from multiple vehicle passes.",
        "Technology: Density-based spatial clustering (DBSCAN), crowdsourced GNSS telemetry.",
        "Key Results: Multi-pass consensus reduced single-vehicle false-positive rates from 20–30% down to under 2%.",
        "Difference to TrackSense: Used clustering strictly as an offline post-processing tool for coordinate cleaning. TrackSense embeds spatial clustering directly into a live cloud database and Web GIS."
    ], Inches(6.9), Inches(1.6), Inches(5.6), Inches(5.2))
]

for author, topic, pts, l, t, w, h in lit2:
    create_card(s5, l, t, w, h)
    tb = s5.shapes.add_textbox(l + Inches(0.25), t + Inches(0.2), w - Inches(0.5), h - Inches(0.4))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = author
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = C_BLUE
    
    p_t = tf.add_paragraph()
    p_t.text = topic
    p_t.font.size = Pt(11)
    p_t.font.bold = True
    p_t.font.color.rgb = C_NAVY
    p_t.space_before = Pt(2)
    
    for pt in pts:
        p_pt = tf.add_paragraph()
        p_pt.text = "• " + pt
        p_pt.font.size = Pt(10.5)
        p_pt.font.color.rgb = C_SLATE
        p_pt.space_before = Pt(6)

# ==========================================
# SLIDE 6: Methodology — System Model
# ==========================================
s6 = prs.slides.add_slide(blank_layout)
add_header(s6, "Methodology: System Model & Architecture Overview", "System Engineering")

img_path = "/home/notsoeazy/Documents/Thesis/Title Defense Notes/extracted_images/system_model_diagram.png"
if os.path.exists(img_path):
    s6.shapes.add_picture(img_path, Inches(1.5), Inches(1.5), width=Inches(10.3))
else:
    add_image_placeholder(s6, Inches(1.5), Inches(1.5), Inches(10.3), Inches(3.2), "SYSTEM MODEL BLOCK DIAGRAM")

phases = [
    ("Phase 1: Ingestion", "Dual wheel IMUs + GPS speed filtered and unified into sliding windows."),
    ("Phase 2: Training", "1D-CNN trained offline with class weighting to handle class imbalance."),
    ("Phase 3: Edge AI", "Model quantized to INT8 format and deployed on ESP32 Core 1."),
    ("Phase 4: Telemetry", "Event-driven transmission of verified alerts via MQTT broker."),
    ("Phase 5: Web GIS", "PostGIS DBSCAN deduplication and interactive priority mapping.")
]

card_w = Inches(2.18)
for idx, (p_title, p_desc) in enumerate(phases):
    c_left = Inches(0.8) + idx * Inches(2.38)
    create_card(s6, c_left, Inches(4.8), card_w, Inches(2.0))
    tb = s6.shapes.add_textbox(c_left + Inches(0.12), Inches(4.9), card_w - Inches(0.24), Inches(1.8))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = p_title
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = C_BLUE
    
    p_d = tf.add_paragraph()
    p_d.text = p_desc
    p_d.font.size = Pt(9.5)
    p_d.font.color.rgb = C_SLATE
    p_d.space_before = Pt(4)

# ==========================================
# SLIDE 7: Methodology — Physical Hardware Setup
# ==========================================
s7 = prs.slides.add_slide(blank_layout)
add_header(s7, "Methodology: Physical Hardware Setup & Enclosures", "Hardware Packaging")

create_card(s7, Inches(0.8), Inches(1.5), Inches(5.8), Inches(5.3))
tb7 = s7.shapes.add_textbox(Inches(1.0), Inches(1.7), Inches(5.4), Inches(4.9))
tf7 = tb7.text_frame
tf7.word_wrap = True

p = tf7.paragraphs[0]
p.text = "Two-Part Physical Architecture"
p.font.size = Pt(15)
p.font.bold = True
p.font.color.rgb = C_BLUE

items7 = [
    ("Dual Front-Wheel IMU Nodes", "Two 6-DOF IMUs mounted directly on the front unsprung wheel assemblies (steering knuckles / lower control arms). Bypasses vehicle suspension dampers to capture true, unattenuated impact transients."),
    ("In-Cabin Central Unit", "Dashboard-mounted enclosure housing the ESP32 microcontroller, u-blox NEO-M8N GPS module, and 4G LTE Wi-Fi modem stick. Powered via the vehicle's standard 12V auxiliary port."),
    ("Custom 3D-Printed Enclosures", "Fabricated from durable thermoplastic (PETG/PLA) with internal rigid PCB clamping and sealed cable pass-throughs to protect against continuous road vibration, mud, and water spray."),
    ("Pre-Deployment Calibration", "Benchtop leveling on a flat reference plate and stationary zero-offset nulling stored in flash memory to ensure clean resting baselines before driving.")
]

for title, desc in items7:
    p_i = tf7.add_paragraph()
    p_i.text = "• " + title + ":"
    p_i.font.size = Pt(11)
    p_i.font.bold = True
    p_i.font.color.rgb = C_NAVY
    p_i.space_before = Pt(8)
    
    p_d = tf7.add_paragraph()
    p_d.text = desc
    p_d.font.size = Pt(10)
    p_d.font.color.rgb = C_SLATE
    p_d.space_before = Pt(1)

add_image_placeholder(s7, Inches(6.9), Inches(1.5), Inches(5.6), Inches(2.55), "3D MODEL / PHOTO: WHEEL IMU ENCLOSURE")
add_image_placeholder(s7, Inches(6.9), Inches(4.25), Inches(5.6), Inches(2.55), "3D MODEL / PHOTO: IN-CABIN MAIN UNIT")

# ==========================================
# SLIDE 8: Methodology — Data Ingestion
# ==========================================
s8 = prs.slides.add_slide(blank_layout)
add_header(s8, "Methodology: Data Ingestion & Signal Conditioning", "Phase 1 Processing")

create_card(s8, Inches(0.8), Inches(1.5), Inches(5.8), Inches(5.3))
tb8 = s8.shapes.add_textbox(Inches(1.0), Inches(1.7), Inches(5.4), Inches(4.9))
tf8 = tb8.text_frame
tf8.word_wrap = True

p = tf8.paragraphs[0]
p.text = "Signal Conditioning Pipeline"
p.font.size = Pt(15)
p.font.bold = True
p.font.color.rgb = C_BLUE

steps8 = [
    ("Bilateral Sensor Polling", "Synchronously samples left and right front-wheel IMUs over I2C at 100 Hz. Differential observation reliably separates one-wheel impacts (potholes) from full-lane excitations (speed bumps)."),
    ("GPS Velocity Ingestion", "Acquires vehicle ground speed directly from satellite Doppler shift measurements rather than noisy coordinate differencing."),
    ("Digital Bandpass Filtering", "High-pass filtering decouples constant 1g gravity and road slope drift; low-pass filtering attenuates high-frequency engine and drivetrain mechanical noise."),
    ("Standstill Speed Gating", "Temporarily pauses data recording when vehicle speed drops below 3 km/h to prevent engine idling vibrations from contaminating road data."),
    ("Unified Tensor Windowing", "Combines left-wheel signals, right-wheel signals, and normalized speed into an overlapping sliding window buffer for the classifier.")
]

for title, desc in steps8:
    p_i = tf8.add_paragraph()
    p_i.text = "• " + title + ":"
    p_i.font.size = Pt(11)
    p_i.font.bold = True
    p_i.font.color.rgb = C_NAVY
    p_i.space_before = Pt(6)
    
    p_d = tf8.add_paragraph()
    p_d.text = desc
    p_d.font.size = Pt(10)
    p_d.font.color.rgb = C_SLATE
    p_d.space_before = Pt(1)

add_image_placeholder(s8, Inches(6.9), Inches(1.5), Inches(5.6), Inches(5.3), "SIGNAL FILTERING & TENSOR FORMATION DIAGRAM (FIG 3.2)")

# ==========================================
# SLIDE 9: Methodology — Edge TinyML Classifier
# ==========================================
s9 = prs.slides.add_slide(blank_layout)
add_header(s9, "Methodology: Edge TinyML Classifier & Deployment", "Phases 2 & 3 Machine Learning")

create_card(s9, Inches(0.8), Inches(1.5), Inches(5.8), Inches(5.3))
tb9 = s9.shapes.add_textbox(Inches(1.0), Inches(1.7), Inches(5.4), Inches(4.9))
tf9 = tb9.text_frame
tf9.word_wrap = True

p = tf9.paragraphs[0]
p.text = "1D-CNN & Microcontroller Execution"
p.font.size = Pt(15)
p.font.bold = True
p.font.color.rgb = C_BLUE

steps9 = [
    ("1D Convolutional Architecture", "Applies convolutional filters along the temporal axis to automatically extract shock peaks, oscillations, and cross-channel correlations without manual feature engineering."),
    ("Target Road Surface Classes", "Classifies inputs into 5 functional categories: Pothole, Speed Bump, Road Crack, Uneven Pavement, and Normal Road."),
    ("Class-Weighted Loss", "Applies inverse class frequency weighting during offline training to prevent abundant smooth road samples from biasing the model against minority hazard classes."),
    ("Model Quantization (TinyML)", "Compresses model parameters from 32-bit floating-point to 8-bit integers, reducing memory size by 75% to fit entirely within the ESP32 internal memory."),
    ("On-Device Real-Time Inference", "Executes directly on the microcontroller in real time—transmitting only confirmed hazard alerts rather than streaming continuous raw sensor data.")
]

for title, desc in steps9:
    p_i = tf9.add_paragraph()
    p_i.text = "• " + title + ":"
    p_i.font.size = Pt(11)
    p_i.font.bold = True
    p_i.font.color.rgb = C_NAVY
    p_i.space_before = Pt(6)
    
    p_d = tf9.add_paragraph()
    p_d.text = desc
    p_d.font.size = Pt(10)
    p_d.font.color.rgb = C_SLATE
    p_d.space_before = Pt(1)

add_image_placeholder(s9, Inches(6.9), Inches(1.5), Inches(5.6), Inches(5.3), "1D-CNN LAYER TOPOLOGY & QUANTIZATION WORKFLOW (FIG 3.3)")

# ==========================================
# SLIDE 10: Methodology — Cloud Telemetry & Web GIS
# ==========================================
s10 = prs.slides.add_slide(blank_layout)
add_header(s10, "Methodology: Cloud Telemetry & Web GIS Dashboard", "Phases 4 & 5 Mapping Pipeline")

create_card(s10, Inches(0.8), Inches(1.5), Inches(5.8), Inches(5.3))
tb10 = s10.shapes.add_textbox(Inches(1.0), Inches(1.7), Inches(5.4), Inches(4.9))
tf10 = tb10.text_frame
tf10.word_wrap = True

p = tf10.paragraphs[0]
p.text = "From Wheel Alert to Municipal Map"
p.font.size = Pt(15)
p.font.bold = True
p.font.color.rgb = C_BLUE

steps10 = [
    ("Event-Driven Alert Packaging", "The device transmits only when an actionable hazard is confirmed with high confidence. Normal road vibrations are purged locally, saving over 99% of network bandwidth."),
    ("Compact Telemetry Payload", "Sends lightweight JSON packets via MQTT over Wi-Fi containing GPS coordinates, hazard class, confidence, peak impact magnitude, road slope, and a short shockwave array."),
    ("Cloud Spatial Deduplication", "Cloud database automatically executes DBSCAN clustering to group scattered GPS coordinates from multiple passes over the same defect into a single verified map marker."),
    ("2D Priority Matrix", "Combines physical vibration severity with road slope—elevating defects on steep downhill descents where vehicle stopping distances increase."),
    ("Work-Order Management", "Dashboard tracks defect lifecycle status (Reported -> Under Review -> Repaired) supporting municipal public works maintenance triage.")
]

for title, desc in steps10:
    p_i = tf10.add_paragraph()
    p_i.text = "• " + title + ":"
    p_i.font.size = Pt(11)
    p_i.font.bold = True
    p_i.font.color.rgb = C_NAVY
    p_i.space_before = Pt(6)
    
    p_d = tf10.add_paragraph()
    p_d.text = desc
    p_d.font.size = Pt(10)
    p_d.font.color.rgb = C_SLATE
    p_d.space_before = Pt(1)

add_image_placeholder(s10, Inches(6.9), Inches(1.5), Inches(5.6), Inches(5.3), "WEB GIS DASHBOARD UI & 2D PRIORITY MATRIX (FIG 3.5)")

# ==========================================
# SLIDE 11: Methodology — Testing & Evaluation
# ==========================================
s11 = prs.slides.add_slide(blank_layout)
add_header(s11, "Methodology: Testing, Evaluation & Results Analysis", "Validation Strategy")

create_card(s11, Inches(0.8), Inches(1.5), Inches(11.7), Inches(1.8))
tb11_top = s11.shapes.add_textbox(Inches(1.0), Inches(1.6), Inches(11.3), Inches(1.6))
tf11_t = tb11_top.text_frame
tf11_t.word_wrap = True

p = tf11_t.paragraphs[0]
p.text = "Controlled Ground-Truth Field Loop Protocol"
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = C_BLUE

p_b1 = tf11_t.add_paragraph()
p_b1.text = "• Route Survey: 2–3 km urban loop in Naga City pre-cataloged on foot with handheld GPS to establish the ground-truth answer key: 5 potholes, 3 speed bumps, 2 cracks, 1 uneven section, and 1 smooth control segment."
p_b1.font.size = Pt(10.5)
p_b1.font.color.rgb = C_SLATE
p_b1.space_before = Pt(3)

p_b2 = tf11_t.add_paragraph()
p_b2.text = "• Multi-Speed Passes: Test vehicle performs 5 passes across 4 operational speed bands (5–10, 10–20, 20–30, 30–40 km/h) yielding 20 total evaluation runs conducted in a single session."
p_b2.font.size = Pt(10.5)
p_b2.font.color.rgb = C_SLATE
p_b2.space_before = Pt(2)

eval_dims = [
    ("1. Classification Accuracy", "Evaluated via per-class confusion matrices and Macro F1-Score across all 5 surface classes (Target: Macro F1 >= 0.88)."),
    ("2. Speed Invariance", "Measuring classification consistency across slow and fast driving speed bands (Target: F1 variance <= 3.0%)."),
    ("3. Spatial Localization", "Measuring Haversine geodesic distance between clustered map pin and true physical GPS defect position (Target: offset <= 3.0 m)."),
    ("4. System Latency", "Benchmarking on-device inference speed (Target: <= 15 ms) and total edge-to-cloud transmission latency (Target: <= 3.0 s).")
]

for idx, (title, desc) in enumerate(eval_dims):
    c_left = Inches(0.8) + (idx % 2) * Inches(5.95)
    c_top = Inches(3.5) + (idx // 2) * Inches(1.75)
    create_card(s11, c_left, c_top, Inches(5.75), Inches(1.55))
    tb = s11.shapes.add_textbox(c_left + Inches(0.2), c_top + Inches(0.15), Inches(5.35), Inches(1.25))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = C_BLUE
    
    p_d = tf.add_paragraph()
    p_d.text = desc
    p_d.font.size = Pt(10)
    p_d.font.color.rgb = C_SLATE
    p_d.space_before = Pt(3)

# ==========================================
# SLIDE 12: Summary & Project Viability
# ==========================================
s12 = prs.slides.add_slide(blank_layout)
add_header(s12, "Summary & Project Viability", "Conclusion & Timeline")

create_card(s12, Inches(0.8), Inches(1.5), Inches(5.8), Inches(5.3))
tb12 = s12.shapes.add_textbox(Inches(1.0), Inches(1.7), Inches(5.4), Inches(4.9))
tf12 = tb12.text_frame
tf12.word_wrap = True

p = tf12.paragraphs[0]
p.text = "Key Engineering Contributions"
p.font.size = Pt(15)
p.font.bold = True
p.font.color.rgb = C_BLUE

strengths = [
    ("Affordable & Scalable Hardware", "Total prototype hardware cost under ₱3,500 ($57 USD), enabling realistic fleet integration across public utility vehicles and municipal patrols."),
    ("Edge-Computed Intelligence", "Runs a quantized 1D-CNN locally on an ESP32, eliminating high continuous cellular data costs by transmitting only verified hazard events."),
    ("Actionable Decision Support", "Provides city engineers with spatially clustered, slope-weighted road condition data ready for immediate maintenance dispatch."),
    ("Practical Project Budget", "Total operational budget of ~₱5,445 (hardware, survey fuel, and zero-cost cloud tiers).")
]

for title, desc in strengths:
    p_i = tf12.add_paragraph()
    p_i.text = "• " + title + ":"
    p_i.font.size = Pt(11)
    p_i.font.bold = True
    p_i.font.color.rgb = C_NAVY
    p_i.space_before = Pt(8)
    
    p_d = tf12.add_paragraph()
    p_d.text = desc
    p_d.font.size = Pt(10)
    p_d.font.color.rgb = C_SLATE
    p_d.space_before = Pt(1)

gantt_path = "/home/notsoeazy/Documents/Thesis/Title Defense Notes/extracted_images/all-020.png"
if os.path.exists(gantt_path):
    s12.shapes.add_picture(gantt_path, Inches(6.9), Inches(1.5), width=Inches(5.6))
else:
    add_image_placeholder(s12, Inches(6.9), Inches(1.5), Inches(5.6), Inches(2.6), "PROJECT GANTT CHART (27 WEEKS)")

create_card(s12, Inches(6.9), Inches(4.3), Inches(5.6), Inches(2.5), bg_color=C_NAVY, border_color=C_NAVY)
tb_qa = s12.shapes.add_textbox(Inches(7.1), Inches(4.7), Inches(5.2), Inches(1.7))
tf_qa = tb_qa.text_frame
tf_qa.word_wrap = True
p_q1 = tf_qa.paragraphs[0]
p_q1.text = "THANK YOU!"
p_q1.font.size = Pt(24)
p_q1.font.bold = True
p_q1.font.color.rgb = RGBColor(96, 165, 250)
p_q1.alignment = PP_ALIGN.CENTER

p_q2 = tf_qa.add_paragraph()
p_q2.text = "We are now open for questions, comments, and recommendations from the Panel of Examiners."
p_q2.font.size = Pt(12)
p_q2.font.color.rgb = RGBColor(226, 232, 240)
p_q2.alignment = PP_ALIGN.CENTER
p_q2.space_before = Pt(8)

output_path = "/home/notsoeazy/Documents/Thesis/Title Defense Notes/TrackSense_Title_Defense.pptx"
prs.save(output_path)
print(f"Presentation saved successfully to: {output_path}")
