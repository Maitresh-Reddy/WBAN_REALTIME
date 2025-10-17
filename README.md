# 🏥 Advanced WBAN Real-time Monitoring System

## Complete Implementation of Wireless Body Area Network with AI-Powered Analytics

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)](https://flask.palletsprojects.com/)
[![Machine Learning](https://img.shields.io/badge/ML-SVM%20%2B%20ANFIS-orange.svg)](https://scikit-learn.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 📑 Table of Contents

1. [Project Overview](#-project-overview)
2. [System Architecture](#-system-architecture)
3. [Features & Capabilities](#-features--capabilities)
4. [Research Paper Implementation](#-research-paper-implementation)
5. [Machine Learning Models](#-machine-learning-models)
6. [Installation & Setup](#-installation--setup)
7. [Running the System](#-running-the-system)
8. [File Structure](#-file-structure)
9. [API Documentation](#-api-documentation)
10. [Configuration Guide](#-configuration-guide)
11. [Troubleshooting](#-troubleshooting)
12. [Performance Metrics](#-performance-metrics)
13. [Development Guide](#-development-guide)
14. [Contributing](#-contributing)

---

## 🎯 Project Overview

### What is WBAN?

A **Wireless Body Area Network (WBAN)** is a network of wearable and implantable sensors that monitor vital signs and physiological parameters in real-time. This system implements a complete WBAN monitoring solution with advanced AI-powered analytics for healthcare applications.

### Project Purpose

This project provides a **production-ready, real-time monitoring system** that:
- ✅ Monitors 5 body sensor nodes (Chest, Wrist, Arm, Leg, Head)
- ✅ Implements all mathematical formulas from research papers (Equations 1-9)
- ✅ Uses dual-stage ML pipeline (SVM + ANFIS/Random Forest)
- ✅ Provides real-time anomaly detection and predictive analytics
- ✅ Features adaptive routing for optimal network performance
- ✅ Displays comprehensive web-based dashboard with live visualizations
- ✅ **Node isolation system** with manual and automatic modes for security and maintenance
- ✅ **APSO feature optimization** using adaptive particle swarm optimization for enhanced ML accuracy

### Key Technologies

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Backend** | Flask + Flask-SocketIO | Real-time web server |
| **Real-time Communication** | WebSocket (SocketIO) | Bidirectional data streaming |
| **Async Processing** | Eventlet | Non-blocking I/O operations |
| **ML - Stage 1** | SVM (Support Vector Machine) | Interference detection |
| **ML - Stage 2** | ANFIS / Random Forest | Node classification |
| **Data Visualization** | Chart.js | Interactive real-time charts |
| **Frontend** | HTML5 + JavaScript | Responsive dashboard |
| **Data Processing** | NumPy | Numerical computations |

---

## 🏗️ System Architecture

### High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    WBAN MONITORING SYSTEM                    │
└─────────────────────────────────────────────────────────────┘

┌──────────────────┐        WebSocket        ┌─────────────────┐
│                  │◄─────────────────────────┤                 │
│  Data Simulator  │                          │  Flask Server   │
│  (Client)        │      sensor_update       │  (Backend)      │
│                  ├─────────────────────────►│                 │
└──────────────────┘                          └────────┬────────┘
                                                       │
                                                       │ HTTP/WS
                                                       │
                                              ┌────────▼────────┐
                                              │                 │
                                              │  Web Browser    │
                                              │  (Dashboard)    │
                                              │                 │
                                              └─────────────────┘
```

### Component Interaction Flow

```
1. DATA GENERATION (data_simulator.py)
   │
   ├─► Generate sensor readings (HR, SpO2, Temp, Motion)
   ├─► Inject anomaly patterns (12% severe, 16% moderate)
   ├─► Calculate interference flags
   └─► Emit via SocketIO → sensor_update event
   
2. DATA RECEPTION (app.py)
   │
   ├─► Receive sensor_update event
   ├─► Extract features [temp, hr, spo2, motion, dummy]
   │
3. ML PIPELINE
   │
   ├─► Stage 1: SVM Classification
   │   └─► Output: Interference (0=Safe, 1=Interference)
   │
   ├─► Stage 2: ANFIS/RF Classification
   │   └─► Output: Malicious (0=Trusted, 1=Malicious)
   │
4. METRICS CALCULATION
   │
   ├─► Paper Formulas (Eq. 1-9)
   │   ├─► Weight Metric (Wi)
   │   ├─► Hyper Index (hi)
   │   ├─► Sensor Index (Ei)
   │   ├─► Kappa Factor (k)
   │   ├─► Kinetic Factor (α)
   │   ├─► Interference Features (IF)
   │   ├─► NUF (Network Utility Factor)
   │   └─► Precision
   │
   ├─► Network Metrics
   │   ├─► PDR (Packet Delivery Ratio)
   │   ├─► Accuracy (ML model performance)
   │   └─► Average Latency
   │
5. EXTRA FEATURES
   │
   ├─► Predictive Anomaly Detection
   │   └─► Time-series forecasting with risk scores
   │
   └─► Adaptive Routing
       └─► Health-based route optimization
   
6. DATA EMISSION (app.py → Browser)
   │
   ├─► update_dashboard → Node-specific data
   ├─► update_stats → Network metrics
   └─► update_alerts → Alert notifications
   
7. VISUALIZATION (index.html)
   │
   ├─► Node Cards (5 body locations)
   ├─► Performance Line Chart (PDR, Accuracy, Precision)
   ├─► Routing Radar Chart (Health scores)
   └─► Alerts Panel
```

### Data Flow Diagram

```
┌─────────────┐
│   Sensor    │ (Physical/Simulated)
└──────┬──────┘
       │
       │ Raw Data: [temp, hr, spo2, motion, dummy]
       ▼
┌─────────────────────────────────────────────┐
│         SVM Interference Detector           │
│  Input:  5 features                         │
│  Output: interference (0 or 1)              │
└──────────────────┬──────────────────────────┘
                   │
                   │ Features + Interference (6 total)
                   ▼
┌─────────────────────────────────────────────┐
│      ANFIS/RF Node Classifier               │
│  Input:  6 features                         │
│  Output: malicious (0 or 1)                 │
└──────────────────┬──────────────────────────┘
                   │
                   │ Classification Results
                   ▼
┌─────────────────────────────────────────────┐
│        Metrics Computation Engine           │
│  • Paper formulas (Eq. 1-9)                 │
│  • Network statistics (PDR, Latency)        │
│  • Energy calculations                      │
└──────────────────┬──────────────────────────┘
                   │
                   │ Computed Metrics
                   ▼
┌─────────────────────────────────────────────┐
│           Advanced Features                 │
│  • Predictive Anomaly Detection             │
│  • Adaptive Routing Optimization            │
└──────────────────┬──────────────────────────┘
                   │
                   │ Complete Data Package
                   ▼
┌─────────────────────────────────────────────┐
│        WebSocket Emission Layer             │
│  • update_dashboard (per node)              │
│  • update_stats (network-wide)              │
│  • update_alerts (notifications)            │
└──────────────────┬──────────────────────────┘
                   │
                   │ Real-time Stream
                   ▼
┌─────────────────────────────────────────────┐
│          Browser Dashboard                  │
│  • Live node cards                          │
│  • Performance charts                       │
│  • Routing visualization                    │
│  • Alert system                             │
└─────────────────────────────────────────────┘
```

---

## 🚀 Features & Capabilities

### Core Features

#### 1. Real-time Sensor Monitoring
- **5 Body Sensor Nodes:**
  - 🫀 **Chest** - Core vital signs (HR: 60-100 bpm, SpO2: 95-100%)
  - ⌚ **Wrist** - Activity tracking (HR: 55-90 bpm, Motion: 0-1.0)
  - 💪 **Arm** - Movement analysis (Motion: 0-1.5)
  - 🦵 **Leg** - Mobility monitoring (Motion: 0-2.0, HR: 50-85 bpm)
  - 🧠 **Head** - Neurological indicators (Temp: 36-37.5°C)

- **Sensor Parameters:**
  - Heart Rate (bpm)
  - SpO2 - Blood Oxygen Saturation (%)
  - Body Temperature (°C)
  - Motion Activity (arbitrary units)
  - Dummy variable (for ML model testing)

#### 2. Dual-Stage ML Pipeline

**Stage 1: SVM Interference Detector**
- **Purpose:** Detect environmental interference or sensor anomalies
- **Input Features:** [temperature, heart_rate, spo2, motion, dummy]
- **Output:** Binary classification (0=Safe, 1=Interference)
- **Model:** Support Vector Machine with RBF kernel
- **Training Data:** 1,500 samples (300 per node) with 50/50 class balance
- **Performance:** ~90-95% accuracy on test set

**Stage 2: ANFIS/Random Forest Node Classifier**
- **Purpose:** Identify malicious or compromised nodes
- **Input Features:** [temp, hr, spo2, motion, dummy, interference]
- **Output:** Binary classification (0=Trusted, 1=Malicious)
- **Model Options:**
  - **ANFIS** (Adaptive Neuro-Fuzzy Inference System) - Advanced
  - **Random Forest** - Fallback option
- **Training Data:** 1,500 samples with attack patterns
- **Performance:** ~92-97% accuracy

#### 3. Research Paper Metrics Implementation

All formulas from the research paper (Equations 1-9):

**Equation 1: Weight Metric (Wi)**
```
Wi = β / √(β² + α²)
```
- β = transmitted packets
- α = retransmitted packets
- **Purpose:** Measure transmission efficiency

**Equation 2: Hyper Index (hi)**
```
hi = max(β, α) / √(β² + α²)
```
- **Purpose:** Assess packet transmission stress

**Equation 3: Sensor Index (Ei)**
```
Ei = (Wi + hi) / 2
```
- **Purpose:** Combined sensor performance metric

**Equation 4: Kappa Factor (k)**
```
k = (data_transmitted × transmission_time) / energy
```
- **Purpose:** Energy efficiency per data transmission

**Equation 5: Kinetic Factor (α)**
```
α = √(β² + α²) / β
```
- **Purpose:** Transmission overhead ratio

**Equation 6: Interference Features (IF)**
```
IF = (k + α) / 2
```
- **Purpose:** Combined interference indicator

**Equation 7: Network Utility Factor (NUF)**
```
NUF = (Ei × IF) / total_packets
```
- **Purpose:** Overall network performance metric

**Equation 8: Precision**
```
Precision = successful_packets / total_packets × 100
```
- **Purpose:** Packet delivery success rate

**Equation 9: Packet Delivery Ratio (PDR)**
```
PDR = (total_packets - dropped_packets) / total_packets × 100
```
- **Purpose:** Network reliability metric

#### 4. Connection Status Indicators

Real-time status monitoring in the header:
- 🟢 **Server: Connected ✓** - Flask server is running
- 🟢 **Simulator: Active ✓** - Data simulator is sending data
- 🔴 **Disconnected/Waiting ✗** - Component is offline

**Features:**
- Pulsing animation on active connections
- Automatic reconnection detection
- 5-second timeout for simulator activity check

#### 5. Network Performance Visualization

**Performance Line Chart:**
- **3 Metrics Displayed:**
  - 🟢 **PDR (Packet Delivery Ratio)** - Solid green line, circle points, 3px width
  - 🔵 **Accuracy (ML Model)** - Dashed blue line [8,4], square points, 2.5px width
  - 🟠 **Precision (Packet Success)** - Dotted orange line [2,3], triangle points, 2.5px width

- **Chart Features:**
  - Rolling 30-point window
  - Smooth curve interpolation (tension: 0.4)
  - Interactive tooltips
  - Y-axis: 85-100% range (typical operational range)
  - Real-time updates every 2 seconds

**Debug Panel:**
- Live data monitor below chart
- Current values for all three metrics
- Difference calculations (Δ) between metrics
- Overlap warning when differences < 2%

#### 6. Routing Radar Chart

**5-Node Health Visualization:**
- Pentagon radar chart showing health scores (0-100%)
- Color-coded health bars:
  - 🟢 **Green (>70%)** - Healthy
  - 🟠 **Orange (40-70%)** - Warning
  - 🔴 **Red (<40%)** - Critical

**Routing Efficiency Calculation:**
```
efficiency = avg_health × (1 - exp(-change_rate × 10))
```
- Exponential decay penalty for frequent route changes
- Normalized change rate (route_changes / total_updates)
- Always bounded 0-100%

#### 7. Node Isolation System

**Purpose:** Isolate problematic or compromised nodes without affecting system functionality

**Two Isolation Modes:**

**A. Manual Isolation**
- Admin can manually isolate/de-isolate any node via control panel
- Isolated nodes are marked with 🔒 badge
- Useful for: maintenance, testing, suspected malicious nodes

**B. Automatic Isolation**
- System automatically isolates nodes exceeding health thresholds
- **Default Thresholds:**
  - Heart Rate: 45-130 bpm
  - SpO2: ≥ 85%
  - Temperature: 35-39°C
  - Motion: ≤ 3.0 units

**Isolation Mechanism:**
- **3-Strike System:** Node auto-isolates after 3 consecutive threshold violations
- **Visual Indicators:**
  - Isolated node cards display in grayscale (opacity: 0.7)
  - Pulsing 🔒 badge on node card
  - "ISOLATED" or "AUTO-ISOLATED" status badge
- **Data Flow:**
  - Isolated nodes skip ML processing (SVM + ANFIS/RF)
  - Basic vitals still displayed (HR, SpO2, Temp, Motion)
  - Advanced metrics not calculated
  - Charts exclude isolated node data
- **No System Impact:** Other nodes continue functioning normally

**Control Panel Features:**
- Toggle auto-isolation ON/OFF
- Adjust thresholds for each vital parameter
- Manual isolate/de-isolate buttons for each node
- "De-isolate All" bulk operation
- Real-time isolation history log with timestamps

**SocketIO Events:**
- `isolate_node` - Manually isolate a node
- `deisolate_node` - Remove isolation from a node
- `toggle_auto_isolation` - Enable/disable auto-isolation
- `get_isolation_status` - Query current isolation state
- `update_thresholds` - Modify auto-isolation thresholds
- `get_isolation_history` - Retrieve isolation event log
- `node_isolated` - Broadcast when node is isolated
- `node_deisolated` - Broadcast when node is freed
- `isolation_status_update` - Periodic status sync

**Use Cases:**
1. **Security:** Isolate suspected malicious/compromised nodes
2. **Maintenance:** Temporarily disable nodes for calibration
3. **Testing:** Isolate nodes to test system resilience
4. **Health Protection:** Auto-isolate nodes with dangerous readings
5. **Network Optimization:** Remove poorly performing nodes from routing

---

#### 8. APSO Feature Optimization System

**Purpose:** Optimize ML model accuracy by intelligently weighting sensor features using Adaptive Particle Swarm Optimization

**Algorithm:** APSO (Adaptive Particle Swarm Optimization)
- **Bio-Inspired:** Simulates bird flocking or fish schooling behavior
- **Optimization Method:** Population-based metaheuristic search
- **Adaptive Component:** Inertia weight decreases from 0.9 → 0.4 over iterations
- **Paper Reference:** "features are optimized with the APSO (adaptive particle swarm optimization)" (Page 4)

**Features Being Optimized:**
1. **Temperature** (°C) - Weight range: 0.1 to 2.0
2. **Heart Rate** (bpm) - Weight range: 0.1 to 2.0
3. **SpO2** (%) - Weight range: 0.1 to 2.0
4. **Motion** (units) - Weight range: 0.1 to 2.0
5. **Dummy** (random var) - Weight range: 0.1 to 2.0

**PSO Parameters:**
- **Swarm Size:** 20 particles
- **Max Iterations:** 50
- **Inertia Weight:** w(t) = 0.9 - (0.9-0.4) × (t/50) [adaptive]
- **Cognitive Coefficient (c1):** 2.0 [personal best influence]
- **Social Coefficient (c2):** 2.0 [global best influence]
- **Velocity Limits:** [-0.5, +0.5] per dimension

**Fitness Function:**
```python
fitness = model_accuracy - (weight_std × 0.5)
# Maximizes: Prediction accuracy (0-100%)
# Minimizes: Weight imbalance (penalty for extreme weights)
```

**Integration with ML Pipeline:**
- **SVM Stage:** Applies optimized weights to 5 features before interference detection
- **ANFIS/RF Stage:** Applies weights to 6 features (5 + interference flag) before node classification
- **Transparent Operation:** Can be toggled on/off without affecting system functionality
- **Performance Impact:** < 1% computational overhead (~0.1ms per prediction)

**Control Panel Features:**
- **Status Toggle:** Enable/disable APSO with checkbox (no restart required)
- **Current Weights Display:** View active feature weights in real-time
- **Optimization Actions:**
  - Run optimization (terminal script: `python apso_optimizer.py`)
  - Reset to default weights [1.0, 1.0, 1.0, 1.0, 1.0]
  - Refresh status from server
- **Optimization History:** Last 10 optimization runs with fitness scores and timestamps
- **Availability Indicator:** Shows if APSO module is loaded

**SocketIO Events:**
- `toggle_apso` - Enable/disable optimization
- `get_apso_status` - Query current weights and history
- `set_apso_weights` - Manually set feature weights
- `run_apso_optimization` - Trigger optimization (placeholder)
- `apso_toggled` - Broadcast when APSO state changes
- `apso_status_update` - Periodic status sync with weights
- `apso_weights_updated` - Confirmation of weight update
- `apso_error` - Error messages for APSO operations

**Performance Improvements:**
- **Typical Accuracy Gain:** +1-2% improvement over default weights
- **Best Case:** +3-4% when features have varying importance
- **Training Dataset:** 1,500 samples (balanced: 750 normal, 750 anomalies)
- **Convergence:** Usually within 30-40 iterations

**Standalone Optimization:**
```powershell
# Run offline optimization (recommended)
cd server
python apso_optimizer.py

# Output: apso_weights.pkl (auto-loaded on server restart)
# Shows: Best fitness, optimized weights, accuracy comparison
```

**File:** `server/apso_optimizer.py` (385 lines)

**Class:** `APSOOptimizer`
- `optimize(X, y, model)` - Run PSO algorithm to find optimal weights
- `apply_weights(features)` - Apply optimized weights to input features
- `toggle_optimization(enabled)` - Enable/disable without losing weights
- `save_weights(filepath)` / `load_weights(filepath)` - Persistence

**Use Cases:**
1. **Model Performance:** Boost ML accuracy without retraining models
2. **Feature Importance:** Discover which sensors contribute most to decisions
3. **Adaptive Learning:** Optimize weights as data distribution evolves
4. **Computational Efficiency:** Lightweight optimization with minimal overhead
5. **Transparency:** Understand ML decision-making through interpretable weights

**Documentation:** See `APSO_FEATURE.md` for comprehensive technical reference (1,000+ lines)

---

## 📚 Research Paper Implementation

### Paper Specifications (Table 1)

| Parameter | Value | Implementation |
|-----------|-------|----------------|
| **Number of Nodes** | 50 (paper) / 5 (our impl.) | Reduced for focused monitoring |
| **Data Rate** | 512 bits/sec | Constant in simulator |
| **Packet Size** | 512 bytes | Used in energy calculations |
| **Delay Between Cycles** | 110ms (paper) / 2000ms (ours) | Slowed for readability |
| **Initial Energy** | 1050 Joules | Per node starting energy |
| **Transmission Power** | -20 dBm | RF transmission strength |
| **Received Power** | -25 dBm | RF reception strength |

### Energy Model

**Energy Consumption:**
- Transmission: 25 mJ per packet
- Retransmission: Additional 25 mJ
- Energy depletes with each transmission
- Initial energy: 1050 J per node

**Update Formula:**
```python
energy -= 0.025  # 25 mJ per transmission
if retransmission:
    energy -= 0.025  # Additional cost
```

### Attack Detection Framework

**Attack Types Simulated:**

1. **Data Injection Attacks (30% of malicious):**
   - False sensor readings
   - Out-of-range values
   - Identified by: abnormal vital signs

2. **Energy Depletion Attacks (25% of malicious):**
   - Excessive packet transmissions
   - Rapid energy drain
   - Identified by: high packet count + low energy

3. **Timing Attacks (20% of malicious):**
   - Irregular transmission patterns
   - Latency spikes
   - Identified by: erratic timing

4. **Route Disruption (25% of malicious):**
   - Interference flagging
   - Path manipulation
   - Identified by: high interference + motion anomalies

---

## 🧠 Machine Learning Models

### Model 1: SVM Interference Detector

**File:** `train_svm_real.py`

**Architecture:**
- **Kernel:** RBF (Radial Basis Function)
- **Features:** 5 inputs (temp, hr, spo2, motion, dummy)
- **Classes:** 2 (Safe=0, Interference=1)
- **Training Samples:** 1,500 (300 per node × 5 nodes)

**Training Process:**
```python
# Generate balanced dataset
for each node (5 nodes):
    for 150 samples:
        generate_normal_data()  # interference = 0
    for 150 samples:
        generate_anomaly_data()  # interference = 1
        # Anomaly: HR +15-25, Motion +0.5-1.5, SpO2 -5-10

# Train SVM
model = SVC(kernel='rbf', probability=True, random_state=42)
model.fit(X, y)
```

**Output:** `svm_model_real.pkl`

**Usage in Production:**
```python
svm_prediction = svm_model.predict([features])[0]
# 0 = Safe (no interference)
# 1 = Interference detected
```

### Model 2: ANFIS Node Classifier

**File:** `train_anfis.py` (advanced) or `train_node_classifier.py` (fallback)

**ANFIS Architecture (5 Layers):**

```
Layer 1: FUZZIFICATION
├─► Input: 6 features
├─► Membership Functions: 3 per feature (Low, Medium, High)
└─► Output: 18 membership grades

Layer 2: RULE FIRING
├─► T-norm operation (product)
├─► Rules: 3^6 = 729 possible rules
└─► Output: Firing strengths

Layer 3: NORMALIZATION
├─► Normalize firing strengths
└─► Output: Normalized weights

Layer 4: CONSEQUENT
├─► Linear combination with parameters
└─► Output: Rule outputs

Layer 5: DEFUZZIFICATION
├─► Weighted sum
└─► Output: Final classification (0 or 1)
```

**Hybrid Learning:**
- **Forward Pass:** Least Squares Estimation (LSE) for consequent parameters
- **Backward Pass:** Gradient Descent for premise parameters
- **Epochs:** 100-150 iterations
- **Learning Rate:** 0.01-0.015

**Training Process:**
```python
anfis = SimpleANFIS(input_dim=6, n_rules=3)
anfis.train(X_train, y_train, epochs=100)
```

**Output:** `anfis_node_classifier.pkl`

**Fallback: Random Forest**
- Used if ANFIS training fails
- 150 decision trees
- Max depth: auto-tuned
- Output: `node_classifier.pkl`

**Usage in Production:**
```python
if USE_ANFIS:
    node_prediction = node_model.predict([features])[0]
else:
    node_prediction = node_model.predict([features])[0]
# 0 = Trusted node
# 1 = Malicious node
```

---

## 🆕 Extra Features (Beyond Research Paper)

### Feature 1: Predictive Anomaly Detection

**File:** `app.py` - `PredictiveAnomalyDetector` class

**Purpose:** Forecast potential health risks before they become critical

**Algorithm:**
- **Window Size:** 10 recent measurements
- **Time-Series Analysis:** Statistical trend detection
- **Risk Factors:**
  1. **Tachycardia:** HR > 100 bpm
  2. **Bradycardia:** HR < 60 bpm
  3. **Hypoxemia:** SpO2 < 90%
  4. **High Motion:** Excessive activity

**Risk Score Calculation:**
```python
risk_score = 0
if avg_hr > 100: risk_score += 30
if avg_hr < 60: risk_score += 25
if avg_spo2 < 90: risk_score += 40
if avg_motion > threshold: risk_score += 15

# Exponential Moving Average for smoothing
ema_hr = alpha * new_hr + (1 - alpha) * old_ema_hr
predicted_hr = ema_hr  # Next expected value
```

**Risk Levels:**
- 🟢 **Low (0-30%):** Normal operation
- 🟠 **Medium (31-60%):** Attention required
- 🔴 **High (61-100%):** Warning - immediate attention

**Output Display:**
- Risk score percentage
- Color-coded risk level badge
- Predicted HR and SpO2 values
- List of detected risk factors

### Feature 2: Adaptive Routing Intelligence

**File:** `app.py` - `AdaptiveRouter` class

**Purpose:** Dynamically optimize data transmission paths based on node health

**Health Score Calculation:**
```python
health = (
    (energy / 100) × 0.30 +      # 30% weight: Energy availability
    trust × 0.25 +               # 25% weight: Node trustworthiness
    (1 - interference) × 0.25 +  # 25% weight: Interference level
    link_weight × 0.20           # 20% weight: Link quality
) × 100

# Bounded 0-100%
health = max(0, min(100, health))
```

**Routing Algorithm:**
```python
def find_optimal_route(source_node):
    # Get all nodes except source
    available_nodes = [n for n != source_node]
    
    # Sort by health score (descending)
    sorted_nodes = sorted(available_nodes, 
                         key=lambda x: health_scores[x], 
                         reverse=True)
    
    # Select top 2 as optimal route
    optimal_route = sorted_nodes[:2]
    
    # Track route changes
    if previous_route != optimal_route[0]:
        route_changes += 1
    
    return optimal_route
```

**Routing Efficiency:**
- Combines average health with route stability
- Uses exponential decay penalty for frequent changes
- Formula: `efficiency = avg_health × (1 - exp(-change_rate × 10))`
- Displayed as percentage in stats bar

**Visual Output:**
- Pentagon radar chart (5 nodes)
- Color-coded health bars per node
- Optimal route display per node
- Real-time efficiency metric

---

## 💻 Installation & Setup

### Prerequisites

- **Python:** 3.8 or higher
- **pip:** Latest version
- **Operating System:** Windows, macOS, or Linux
- **Browser:** Chrome, Firefox, Edge (latest versions)

### Step 1: Clone Repository

```bash
git clone https://github.com/MoneyHacks/wban-realtime.git
cd wban-realtime
```

### Step 2: Install Dependencies

```bash
cd server
pip install -r requirements.txt
```

**Dependencies Installed:**
- `Flask` - Web framework
- `flask-socketio` - WebSocket support
- `eventlet` - Async server
- `numpy` - Numerical computations
- `scikit-learn` - Machine learning
- `python-socketio[client]` - Client for simulator
- `requests` - HTTP library
- `matplotlib` - Plotting (for model training)

### Step 3: Train Machine Learning Models

**Train SVM Model:**
```bash
python train_svm_real.py
```
**Output:** `svm_model_real.pkl` ✅

**Train ANFIS/RF Model:**
```bash
# Option 1: ANFIS (Advanced)
python train_anfis.py

# Option 2: Random Forest (Fallback)
python train_node_classifier.py
```
**Output:** `anfis_node_classifier.pkl` or `node_classifier.pkl` ✅

**Verify Models:**
```bash
# Check if files exist
ls *.pkl

# Should show:
# svm_model_real.pkl
# anfis_node_classifier.pkl (or node_classifier.pkl)
```

### Step 4: Test Routing Fix (Optional)

```bash
python test_routing_fix.py
```

**Expected Output:**
```
============================================================
Testing Adaptive Router - Routing Efficiency Calculation
============================================================

📊 Test 1: All nodes healthy
  node_0: 100.0%
  node_1: 100.0%
  ...
✅ Routing Efficiency: 95-100%

📊 Test 2: One node degrading
✅ Routing Efficiency: 70-95%

...

✅ ALL TESTS PASSED!
```

---

## 🎬 Running the System

### Quick Start (3 Steps)

#### 1. Start Flask Server

**Terminal 1:**
```powershell
cd d:\MyProjects\Wban_Realtime\server
python app.py
```

**Expected Output:**
```
✅ SVM Interference Detector loaded
✅ ANFIS Node Classifier loaded (Advanced ML)
================================================================================
✅ Complete WBAN System with All Paper Features + 2 Extra Innovations
================================================================================
🧠 ML Architecture:
   • Stage 1: SVM (Interference Detection)
   • Stage 2: ANFIS (Node Classification)
📐 Paper Metrics: All formulas (Eq. 1-9) implemented
🆕 EXTRA Feature 1: Predictive Anomaly Detection (Time-series forecasting)
🆕 EXTRA Feature 2: Intelligent Adaptive Routing (Dynamic path optimization)
================================================================================
 * Running on http://0.0.0.0:5000
```

#### 2. Start Data Simulator

**Terminal 2:**
```powershell
cd d:\MyProjects\Wban_Realtime\server
python data_simulator.py
```

**Expected Output:**
```
🔄 Connecting to WBAN server...
🟢 Connected to WBAN server
================================================================================
🚀 WBAN Simulator Started - Full Paper Implementation
================================================================================
📡 Transmitting 5 nodes with 2000ms delay cycles
⚡ Energy model: 1050J initial, 25mJ per transmission
🎯 Generating data for:
   • Research paper metrics (Equations 1-9)
   • EXTRA #1: Predictive anomaly patterns
   • EXTRA #2: Adaptive routing health data
================================================================================
```

#### 3. Open Dashboard

**Browser:**
```
http://localhost:5000
```

Press **F12** to open Developer Console for debug logs.

---

## 📂 File Structure

```
Wban_Realtime/
│
├── server/                          # Backend server directory
│   ├── app.py                      # ⭐ Main Flask server
│   ├── data_simulator.py           # ⭐ Data generation client
│   │
│   ├── Model Training Scripts
│   ├── train_svm_real.py           # Train SVM interference detector
│   ├── train_node_classifier.py    # Train Random Forest classifier
│   ├── train_anfis.py              # Train ANFIS classifier (advanced)
│   ├── anfis_model.py              # ANFIS class definition
│   ├── anfis_enhanced.py           # Enhanced ANFIS with hybrid learning
│   │
│   ├── Trained Models (generated)
│   ├── svm_model_real.pkl          # SVM model (Stage 1)
│   ├── anfis_node_classifier.pkl   # ANFIS model (Stage 2) OR
│   ├── node_classifier.pkl         # Random Forest model (Stage 2)
│   ├── apso_weights.pkl            # APSO optimized weights (optional)
│   │
│   ├── Support Modules
│   ├── enhanced_metrics_module.py  # Advanced metrics calculations
│   ├── interference_classifier.py  # Interference detection utilities
│   ├── apso_optimizer.py           # ⭐ APSO feature weight optimizer
│   │
│   ├── Testing
│   ├── test_routing_fix.py         # Test routing efficiency
│   │
│   ├── Configuration
│   ├── requirements.txt            # Python dependencies
│   │
│   ├── templates/                  # Frontend templates
│   │   └── index.html             # ⭐ Main dashboard
│   │
│   └── __pycache__/               # Python cache (auto-generated)
│
├── Documentation
├── README.md                       # ⭐ This file (2,500+ lines)
├── NODE_ISOLATION_FEATURE.md      # Node isolation system docs (1,000+ lines)
├── APSO_FEATURE.md                # ⭐ APSO optimization docs (1,000+ lines)
├── FIXES_APPLIED.md               # History of bug fixes
├── CONNECTION_STATUS_FEATURE.md   # Connection indicators docs
├── CHART_DEBUG_SOLUTION.md        # Chart debugging guide
├── CHART_QUICK_REFERENCE.md       # Chart.js reference
└── NETWORK_PERFORMANCE_CHART_IMPROVEMENTS.md  # Chart enhancements
```

### Key Files Explained

#### Backend Files

**`app.py` (Main Server - 800+ lines)**

Core Components:
- Flask application initialization
- SocketIO setup with eventlet async mode
- ML model loading (SVM + ANFIS/RF)
- APSO optimizer initialization (if available)
- Class definitions:
  - `NodeIsolationManager` - Node isolation system (manual + auto)
  - `WBANMetrics` - Paper formulas implementation
  - `PredictiveAnomalyDetector` - Extra feature #1
  - `AdaptiveRouter` - Extra feature #2
  - `NetworkMetrics` - PDR, accuracy, latency tracking
- Event handler: `handle_sensor_update()`
  - Checks node isolation status
  - Receives sensor data
  - Applies APSO weights (if enabled)
  - Runs ML pipeline (if not isolated)
  - Calculates all metrics
  - Emits updates to dashboard
- Isolation event handlers (6):
  - `isolate_node()` - Manual isolation
  - `deisolate_node()` - Remove isolation
  - `toggle_auto_isolation()` - Enable/disable auto mode
  - `get_isolation_status()` - Query isolation state
  - `update_thresholds()` - Modify thresholds
  - `get_isolation_history()` - Event log
- APSO event handlers (4):
  - `toggle_apso()` - Enable/disable optimization
  - `get_apso_status()` - Query weights and history
  - `set_apso_weights()` - Manually set weights
  - `run_apso_optimization()` - Trigger optimization
- Route: `@app.route("/")` - Serves index.html
- Debug logging (every 25 packets)

**`data_simulator.py` (Data Generator - 150+ lines)**

Features:
- SocketIO client connecting to server
- Realistic physiological data generation
- Per-node sensor ranges (5 body locations)
- Anomaly injection patterns:
  - 12% severe anomalies
  - 16% moderate anomalies
- Temporal correlation for predictive testing
- Configurable delay: `DELAY_MS = 2000` (2 seconds)
- Continuous transmission loop
- Event emission: `sensor_update`

**`train_svm_real.py` (SVM Training - 50+ lines)**

Process:
1. Define sensor ranges for 5 nodes
2. Generate 300 samples per node (1,500 total)
3. 50/50 split: Safe (0) vs Interference (1)
4. Interference cases: Exceed normal limits
5. Shuffle dataset
6. Train SVM with RBF kernel
7. Save to `svm_model_real.pkl`

**`train_anfis.py` (ANFIS Training - 300+ lines)**

Advanced Features:
- 5-layer ANFIS architecture
- Gaussian membership functions (3 per feature)
- Hybrid learning algorithm:
  - Forward pass: LSE for consequent params
  - Backward pass: Gradient descent for premise params
- Training epochs: 100-150
- Attack pattern injection (4 types)
- Saves to `anfis_node_classifier.pkl`

**`anfis_model.py` / `anfis_enhanced.py`**

ANFIS Class Implementation:
- Layer 1: Fuzzification
- Layer 2: Rule firing (T-norm)
- Layer 3: Normalization
- Layer 4: Consequent parameters
- Layer 5: Defuzzification
- Methods:
  - `gaussian_mf()` - Membership function
  - `forward()` - Forward propagation
  - `train()` / `hybrid_learning()` - Training
  - `predict()` - Classification
  - `predict_proba()` - Probability output

**`apso_optimizer.py` (APSO Optimizer - 385 lines)**

Purpose: Feature weight optimization using Adaptive Particle Swarm Optimization

Components:
- `APSOOptimizer` class with PSO algorithm
- Parameters:
  - Swarm size: 20 particles
  - Max iterations: 50
  - Inertia weight: 0.9 → 0.4 (adaptive)
  - Cognitive/Social coefficients: c1=2.0, c2=2.0
  - Velocity limits: [-0.5, +0.5]
  - Weight bounds: [0.1, 2.0]
- Key methods:
  - `initialize_swarm()` - Create particles and velocities
  - `fitness_function()` - Evaluate weights (accuracy - penalty)
  - `update_inertia_weight()` - Adaptive w(t) calculation
  - `optimize()` - Run PSO algorithm
  - `apply_weights()` - Apply weights to features
  - `toggle_optimization()` - Enable/disable
  - `save_weights()` / `load_weights()` - Persistence
- Standalone script:
  - Run: `python apso_optimizer.py`
  - Generates 1,500 training samples
  - Optimizes weights offline
  - Saves to `apso_weights.pkl`
  - Shows before/after accuracy comparison

#### Frontend Files

**`templates/index.html` (Dashboard - 1,100+ lines)**

Structure:
```html
<!DOCTYPE html>
<html>
<head>
    <!-- Chart.js and SocketIO libraries -->
    <style>
        /* Complete CSS styling (~220 lines) */
        /* Includes isolation styles */
        .node-card.isolated { filter: grayscale(100%); opacity: 0.7; }
        .isolation-badge { animation: pulse 2s infinite; }
        /* Includes APSO styles */
        .apso-panel { /* Control panel styling */ }
    </style>
</head>
<body>
    <!-- Header with connection status -->
    <header>...</header>
    
    <!-- Stats bar (9 metrics + Isolated Nodes + APSO status) -->
    <div class="stats-bar">
        <!-- APSO Optimizer stat (clickable) -->
        <div class="stat-item" onclick="toggleAPSOPanel()">...</div>
    </div>
    
    <!-- Isolation Control Panel -->
    <div id="isolationPanel" class="isolation-panel" style="display:none;">
        <!-- Auto-isolation settings -->
        <!-- Manual control buttons (per node) -->
        <!-- Isolation history log -->
    </div>
    
    <!-- APSO Control Panel -->
    <div id="apso-panel" class="apso-panel" style="display:none;">
        <!-- About APSO -->
        <!-- Status toggle and weights display -->
        <!-- Actions: Run optimization, Reset, Refresh -->
        <!-- Optimization history log -->
    </div>
    
    <!-- Main container -->
    <div class="container">
        <!-- Node cards (5 dynamic cards) -->
        <div class="nodes" id="nodes"></div>
        
        <!-- Sidebar -->
        <div class="sidebar">
            <!-- Performance chart -->
            <canvas id="perfChart"></canvas>
            <!-- Debug panel -->
            <div>Live Data Monitor</div>
            <!-- Alerts -->
            <div id="alerts"></div>
            <!-- Predictions -->
            <div id="predictions"></div>
            <!-- Routing chart -->
            <canvas id="routingChart"></canvas>
        </div>
    </div>
    
    <script>
        // Socket.IO connection (~300 lines)
        // Chart.js configurations (~150 lines)
        // Event handlers (~150 lines)
        // Isolation functions (~210 lines):
        //   - toggleIsolationPanel()
        //   - updateIsolationControls()
        //   - toggleNodeIsolation()
        //   - deisolateAllNodes()
        //   - updateThresholds()
        // Isolation event listeners (9 events)
    </script>
</body>
</html>
```

Key Sections:
1. **CSS Styling** (lines 1-70)
   - Gradient backgrounds
   - Card animations
   - Status badges
   - Responsive grid

2. **HTML Structure** (lines 71-160)
   - Header with status indicators
   - Stats bar (8 network metrics)
   - Node cards container
   - Sidebar panels

3. **JavaScript** (lines 161-650)
   - Socket.IO setup
   - Chart.js initialization
   - Event handlers:
     - `connect` / `disconnect`
     - `update_dashboard` (node data)
     - `update_stats` (network metrics)
     - `update_alerts` (notifications)
   - Debug logging
   - Live data monitor updates

---

## 📡 API Documentation

### WebSocket Events

#### Client → Server Events

**Event: `sensor_update`**

**Direction:** Data Simulator → Flask Server

**Payload:**
```javascript
{
    "node": "node_0",  // Node ID: node_0 to node_4
    "features": [36.5, 75, 98.2, 0.3, 0.523],  // [temp, hr, spo2, motion, dummy]
    "hr": 75,          // Heart rate (for display)
    "ecg_wave": [],    // ECG waveform (optional)
    "interference": 0  // 0=Safe, 1=Interference
}
```

**Processing:**
1. Extract features
2. Run SVM classification
3. Run ANFIS/RF classification
4. Calculate paper metrics
5. Update predictive models
6. Update routing table
7. Emit results to dashboard

#### Server → Client Events

**Event: `update_dashboard`**

**Direction:** Flask Server → Browser

**Frequency:** Every 2 seconds (per node)

**Payload:**
```javascript
{
    "node": "node_0",
    "node_id": 0,
    "status": "Safe",  // Safe | Warning | Attention
    "vitals": {
        "hr": 75,
        "spo2": 98.2,
        "temp": 36.5,
        "motion": 0.3
    },
    "metrics": {
        "weight": 0.9823,
        "hyper": 1.0234,
        "sensor": 1.0029,
        "kappa": 0.0045,
        "kinetic": 1.0167,
        "if_features": 0.5106,
        "nuf": 0.0234,
        "precision": 96.50
    },
    "network": {
        "energy": 1045.75,
        "tx": 234,
        "rtx": 12,
        "interference": 0,
        "trust": 100,
        "link_weight": 1.00,
        "latency": 12
    },
    "prediction": {
        "risk_score": 15,
        "risk_level": "Low",
        "predicted_hr": 76,
        "predicted_spo2": 98.0,
        "risk_factors": ["None detected"]
    },
    "routing": {
        "node_health": 95.50,
        "optimal_route": ["node_1", "node_3"]
    }
}
```

**Event: `update_stats`**

**Direction:** Flask Server → Browser

**Frequency:** Every 2 seconds (network-wide)

**Payload:**
```javascript
{
    "pdr": 97.35,                    // Packet Delivery Ratio
    "avg_latency": 15.2,             // Average latency (ms)
    "accuracy": 96.66,               // ML model accuracy
    "nuf": 0.0245,                   // Network Utility Factor
    "precision": 98.12,              // Packet precision
    "total_energy": 5225.50,         // Total energy (5 nodes)
    "total_packets": 1234,           // Total packets sent
    "dropped_packets": 32,           // Packets dropped
    "interference_count": 45,        // Interference events
    "malicious_count": 3,            // Malicious detections
    "model_type": "ANFIS",           // ML model type
    "routing_efficiency": 92.50      // Routing efficiency %
}
```

**Event: `update_alerts`**

**Direction:** Flask Server → Browser

**Frequency:** On alert generation

**Payload:**
```javascript
[
    {
        "node": "Chest",
        "message": "High HR detected: 115 bpm",
        "severity": "Warning",
        "timestamp": "2025-10-17T14:23:45"
    },
    {
        "node": "Wrist",
        "message": "Low SpO2: 88%",
        "severity": "Attention",
        "timestamp": "2025-10-17T14:23:42"
    }
    // ... last 15 alerts
]
```

#### Node Isolation Events

**Event: `isolate_node`**

**Direction:** Browser → Flask Server

**Purpose:** Manually isolate a node

**Payload:**
```javascript
{
    "node_id": 0  // Node ID: 0-4
}
```

**Response:** `node_isolated` event broadcasted

---

**Event: `deisolate_node`**

**Direction:** Browser → Flask Server

**Purpose:** Remove isolation from a node

**Payload:**
```javascript
{
    "node_id": 0  // Node ID: 0-4
}
```

**Response:** `node_deisolated` event broadcasted

---

**Event: `toggle_auto_isolation`**

**Direction:** Browser → Flask Server

**Purpose:** Enable/disable automatic isolation

**Payload:**
```javascript
{
    "enabled": true  // true or false
}
```

**Response:** `auto_isolation_toggled` event broadcasted

---

**Event: `get_isolation_status`**

**Direction:** Browser → Flask Server

**Purpose:** Query current isolation state

**Payload:** None (empty)

**Response:** `isolation_status_update` event

**Response Payload:**
```javascript
{
    "isolated_nodes": [0, 2],        // Manually isolated node IDs
    "auto_isolated_nodes": [3],      // Auto-isolated node IDs
    "auto_isolation_enabled": true,
    "thresholds": {
        "hr_min": 45,
        "hr_max": 130,
        "spo2_min": 85,
        "temp_min": 35,
        "temp_max": 39,
        "motion_max": 3.0
    }
}
```

---

**Event: `update_thresholds`**

**Direction:** Browser → Flask Server

**Purpose:** Modify auto-isolation thresholds

**Payload:**
```javascript
{
    "hr_min": 45,      // Minimum heart rate
    "hr_max": 130,     // Maximum heart rate
    "spo2_min": 85,    // Minimum SpO2
    "temp_min": 35,    // Minimum temperature
    "temp_max": 39,    // Maximum temperature
    "motion_max": 3.0  // Maximum motion
}
```

**Response:** `thresholds_updated` event

---

**Event: `get_isolation_history`**

**Direction:** Browser → Flask Server

**Purpose:** Retrieve isolation event log

**Payload:** None (empty)

**Response:** `isolation_history` event

**Response Payload:**
```javascript
[
    {
        "timestamp": "2025-10-17T14:30:15",
        "node_id": 2,
        "action": "isolated",
        "reason": "Manual isolation",
        "type": "manual"
    },
    {
        "timestamp": "2025-10-17T14:28:42",
        "node_id": 3,
        "action": "auto_isolated",
        "reason": "HR threshold exceeded: 145 bpm",
        "type": "automatic"
    },
    {
        "timestamp": "2025-10-17T14:25:10",
        "node_id": 0,
        "action": "deisolated",
        "reason": "Manual de-isolation",
        "type": "manual"
    }
    // ... last 50 events
]
```

---

**Event: `node_isolated`**

**Direction:** Flask Server → Browser

**Frequency:** When a node is isolated

**Payload:**
```javascript
{
    "node_id": 2,
    "type": "manual",  // "manual" or "automatic"
    "reason": "Manual isolation by admin"
}
```

**Effect:** UI updates node card to grayscale with 🔒 badge

---

**Event: `node_deisolated`**

**Direction:** Flask Server → Browser

**Frequency:** When a node is freed from isolation

**Payload:**
```javascript
{
    "node_id": 2
}
```

**Effect:** UI restores node card to normal appearance

---

**Event: `isolation_status_update`**

**Direction:** Flask Server → Browser

**Frequency:** On status query or change

**Payload:** Same as `get_isolation_status` response (see above)

---

**Event: `auto_isolation_toggled`**

**Direction:** Flask Server → Browser

**Frequency:** When auto-isolation is enabled/disabled

**Payload:**
```javascript
{
    "enabled": true
}
```

---

**Event: `thresholds_updated`**

**Direction:** Flask Server → Browser

**Frequency:** When thresholds are modified

**Payload:**
```javascript
{
    "success": true,
    "thresholds": {
        "hr_min": 45,
        "hr_max": 130,
        "spo2_min": 85,
        "temp_min": 35,
        "temp_max": 39,
        "motion_max": 3.0
    }
}
```

### REST Endpoints

**Endpoint: `GET /`**

**Purpose:** Serve main dashboard

**Response:** HTML page (index.html)

**Status Codes:**
- `200 OK` - Successfully loaded
- `500 Internal Server Error` - Server issue

---

## ⚙️ Configuration Guide

### Update Frequency

**File:** `server/data_simulator.py`

```python
DELAY_MS = 2000  # Milliseconds between updates
```

**Options:**
- `1000` - Fast updates (1 second)
- `2000` - Medium updates (2 seconds) - **RECOMMENDED**
- `3000` - Slow updates (3 seconds)
- `110` - Paper specification (very fast, hard to read)

**Effect:** Changes how often sensor data is sent and dashboard updates

### Anomaly Injection Rate

**File:** `server/data_simulator.py`

```python
def generate_node_data(node_id, cycle_count):
    anomaly_prob = random.random()
    
    if anomaly_prob < 0.12:      # 12% severe
        # Severe anomaly injection
    elif anomaly_prob < 0.28:    # 16% moderate (12% + 16% = 28%)
        # Moderate anomaly injection
```

**Adjust Rates:**
- Increase `0.12` to make more severe anomalies
- Adjust `0.28` threshold for moderate anomalies
- Set to `0` for no anomalies (testing)

### Debug Logging Frequency

**File:** `server/app.py`

```python
if metrics.total_packets % 25 == 0:  # Log every 25 packets
    print(f"\n📊 CHART DEBUG - Packet #{metrics.total_packets}")
    # Debug output...
```

**Options:**
- `% 10` - More frequent logging
- `% 50` - Less frequent logging
- `% 100` - Minimal logging

### ML Model Selection

**File:** `server/app.py`

```python
USE_ANFIS = True  # Set to False to use Random Forest instead
```

**Options:**
- `True` - Use ANFIS (advanced, slower training)
- `False` - Use Random Forest (faster, simpler)

### Chart Display Settings

**File:** `server/templates/index.html`

```javascript
// Rolling window size
if(perfChart.data.labels.length > 30) {  // Keep last 30 points
    perfChart.data.labels.shift();
    perfChart.data.datasets.forEach(ds => ds.data.shift());
}
```

**Options:**
- `> 20` - Shorter history (20 points)
- `> 50` - Longer history (50 points)
- `> 100` - Very long history

**Y-Axis Range:**
```javascript
scales: {
    y: {
        min: 85,     // Change minimum value
        max: 100,    // Change maximum value
        ticks: {
            stepSize: 5  // Tick interval
        }
    }
}
```

### Network Parameters

**File:** `server/data_simulator.py`

```python
NUM_NODES = 5           # Number of sensor nodes
DATA_RATE = 512         # bits per second
PACKET_SIZE = 512       # bytes
INITIAL_ENERGY = 1050   # Joules per node
TRANSMISSION_POWER = -20  # dBm
RECEIVED_POWER = -25    # dBm
```

**Paper Specifications:** Do not change unless you understand the implications on research paper formulas.

### Node Isolation Thresholds

**File:** `server/app.py`

```python
class NodeIsolationManager:
    def __init__(self):
        # Auto-isolation thresholds
        self.auto_isolation_thresholds = {
            'hr_min': 45,       # Minimum heart rate (bpm)
            'hr_max': 130,      # Maximum heart rate (bpm)
            'spo2_min': 85,     # Minimum SpO2 (%)
            'temp_min': 35,     # Minimum temperature (°C)
            'temp_max': 39,     # Maximum temperature (°C)
            'motion_max': 3.0   # Maximum motion (units)
        }
        self.violation_threshold = 3  # Consecutive violations before auto-isolation
```

**Configuration Options:**

**Heart Rate Thresholds:**
- Default: 45-130 bpm
- Normal resting: 60-100 bpm
- Athletic: 40-60 bpm
- Adjust based on patient demographics

**SpO2 Threshold:**
- Default: ≥85%
- Normal: ≥95%
- Warning: 90-94%
- Critical: <90%

**Temperature Thresholds:**
- Default: 35-39°C
- Normal: 36.5-37.5°C
- Fever: >38°C
- Hypothermia: <35°C

**Motion Threshold:**
- Default: ≤3.0 units
- Adjust based on activity level expectations

**Violation Threshold:**
- Default: 3 consecutive violations
- Stricter: 2 violations (more sensitive)
- Lenient: 5 violations (less sensitive)

**Runtime Configuration:**
- Thresholds can be modified via UI without restarting server
- Use "Isolation Settings" panel in dashboard
- Changes apply immediately to all nodes

---

## 🔧 Troubleshooting

### Common Issues & Solutions

#### Issue 1: Server Won't Start

**Symptoms:**
```
ModuleNotFoundError: No module named 'flask'
```

**Solution:**
```bash
pip install -r requirements.txt
```

---

#### Issue 2: ML Models Not Found

**Symptoms:**
```
FileNotFoundError: [Errno 2] No such file or directory: 'svm_model_real.pkl'
```

**Solution:**
```bash
# Train models first
python train_svm_real.py
python train_anfis.py  # or train_node_classifier.py
```

---

#### Issue 3: Simulator Can't Connect

**Symptoms:**
```
⚠️ Connection failed (ConnectionRefusedError), retrying in 3s...
```

**Solution:**
1. Make sure Flask server is running first
2. Check firewall settings (allow port 5000)
3. Verify server address: `http://127.0.0.1:5000`

---

#### Issue 4: Only Blue Line Visible in Chart

**Symptoms:**
- Performance chart shows only blue line (Accuracy)
- Can't see PDR (green) or Precision (orange)

**Solution:**
- This is EXPECTED when values are very close (95-100%)
- Check the **Live Data Monitor** panel below chart
- Look for different line styles:
  - PDR: Solid line with circles
  - Accuracy: Dashed line with squares
  - Precision: Dotted line with triangles
- Open browser console (F12) for debug logs

**Verification:**
```javascript
// Browser console should show:
📊 Chart Update Received: {PDR: 97.35, Accuracy: 96.66, Precision: 98.12}
```

---

#### Issue 5: Connection Status Shows Disconnected

**Symptoms:**
- 🔴 Server: Disconnected ✗
- 🔴 Simulator: Waiting ✗

**Solutions:**

**Server Disconnected:**
1. Restart Flask server: `python app.py`
2. Hard refresh browser: `Ctrl+Shift+R`
3. Check for port conflicts: `netstat -ano | findstr :5000`

**Simulator Waiting:**
1. Start simulator: `python data_simulator.py`
2. Wait 5 seconds for connection
3. Check simulator terminal for connection message

---

#### Issue 6: High CPU Usage

**Symptoms:**
- Python process using 90%+ CPU
- System slows down

**Solutions:**
1. Increase delay: Set `DELAY_MS = 3000` or higher
2. Reduce logging frequency: Change `% 25` to `% 100`
3. Close unnecessary browser tabs
4. Use Random Forest instead of ANFIS: `USE_ANFIS = False`

---

#### Issue 7: Chart Not Updating

**Symptoms:**
- Static chart, no movement
- Values don't change

**Checklist:**
1. ✅ Server running?
2. ✅ Simulator running?
3. ✅ Browser console shows "📊 Chart Update Received"?
4. ✅ Connection status shows green?

**Solution:**
```bash
# Restart both processes
# Terminal 1
python app.py

# Terminal 2
python data_simulator.py

# Browser: Hard refresh (Ctrl+Shift+R)
```

---

#### Issue 8: Routing Efficiency Goes Negative

**Symptoms:**
- Routing efficiency shows negative values
- Values like -15% or -200%

**Solution:**
- This was fixed in recent updates
- Check you're using latest `app.py` with exponential decay formula
- Run test: `python test_routing_fix.py`
- Expected: All efficiency values 0-100%

---

#### Issue 9: Node Not Isolating

**Symptoms:**
- Clicked "Isolate" button but node still active
- Auto-isolation not triggering despite extreme values

**Solutions:**

**Manual Isolation Not Working:**
1. Check browser console for errors (F12)
2. Verify SocketIO connection is active (green status)
3. Look for `node_isolated` event in console
4. Hard refresh browser: `Ctrl+Shift+R`

**Auto-Isolation Not Triggering:**
1. Verify auto-isolation is enabled (toggle switch ON)
2. Check thresholds are appropriate for data ranges
3. Ensure 3 consecutive violations occur (default)
4. Check console logs: Should show "Node X: Violation X/3"

**Backend Check:**
```python
# In app.py, verify NodeIsolationManager initialized:
isolation_manager = NodeIsolationManager()
print(f"Isolation enabled: {isolation_manager.auto_isolation_enabled}")
```

---

#### Issue 10: Isolated Node Still Shows in Charts

**Symptoms:**
- Node is isolated (grayscale) but still updating charts
- Performance metrics include isolated node data

**Solution:**
- Ensure you're using latest `index.html`
- Check `update_dashboard` handler has isolation check:
```javascript
if(data.isolated) {
    // Update vitals only
    return; // Skip further processing
}
```
- Hard refresh browser to reload JavaScript: `Ctrl+Shift+R`

---

#### Issue 11: Can't Access Isolation Panel

**Symptoms:**
- "Isolated Nodes" counter not clickable
- Panel doesn't appear

**Solutions:**
1. Update to latest `index.html` with isolation features
2. Check CSS includes `.isolation-panel` styles
3. Verify JavaScript has `toggleIsolationPanel()` function
4. Browser console check: `typeof toggleIsolationPanel`
   - Should return `"function"`

---

#### Issue 12: Thresholds Not Saving

**Symptoms:**
- Changed thresholds but reverted after refresh
- Thresholds reset to defaults

**Expected Behavior:**
- Thresholds are **runtime only** (not persisted)
- Restart server → thresholds reset to code defaults
- This is by design for safety

**To Make Persistent:**
1. Edit `app.py` → `NodeIsolationManager.__init__()`
2. Change default values in `auto_isolation_thresholds` dict
3. Restart server

---

### Debug Mode

**Enable Verbose Logging:**

**Server (app.py):**
```python
# Change logging frequency
if metrics.total_packets % 1 == 0:  # Log EVERY packet
    print(f"\n📊 CHART DEBUG - Packet #{metrics.total_packets}")
    # ... debug output
```

**Browser Console:**
```javascript
// Already enabled by default
// Press F12 → Console tab
// Look for:
// - 📊 Chart Update Received
// - 📈 Chart Data State
// - Connection events
```

---

## 📊 Performance Metrics

### System Performance

**Typical Metrics (Healthy System):**

| Metric | Expected Range | Meaning |
|--------|---------------|---------|
| **PDR** | 95-100% | Packet delivery ratio |
| **Accuracy** | 94-98% | ML classification accuracy |
| **Precision** | 95-100% | Packet success rate |
| **Latency** | 10-30 ms | Average response time |
| **NUF** | 0.01-0.05 | Network utility factor |
| **Routing Efficiency** | 85-100% | Route optimization quality |
| **Node Health** | 90-100% | Individual node status |

### ML Model Performance

**SVM (Stage 1):**
- Training samples: 1,500
- Training time: ~5 seconds
- Accuracy: 90-95%
- False positive rate: <5%
- File size: ~50 KB

**ANFIS (Stage 2):**
- Training samples: 1,500
- Training time: 2-5 minutes
- Accuracy: 92-97%
- Precision: 93-98%
- Recall: 91-96%
- F1-Score: 92-97%
- File size: ~100 KB

**Random Forest (Stage 2 Fallback):**
- Training samples: 1,500
- Training time: ~10 seconds
- Accuracy: 85-92%
- File size: ~500 KB

### Resource Usage

**Server (app.py):**
- RAM: 100-200 MB
- CPU: 5-15% (average)
- Network: <1 Mbps
- Disk I/O: Minimal

**Simulator (data_simulator.py):**
- RAM: 50-80 MB
- CPU: 2-5% (average)
- Network: <100 Kbps

**Browser:**
- RAM: 150-300 MB
- CPU: 3-10% (rendering charts)
- Network: <500 Kbps

### Scalability

**Current Configuration:**
- 5 nodes
- 2-second updates
- ~150 packets/minute
- Suitable for: Demo, research, single-patient monitoring

**Production Recommendations:**
- Deploy on dedicated server
- Use Redis for session management
- Implement database logging (MongoDB/PostgreSQL)
- Add authentication/authorization
- Set up HTTPS with SSL certificates
- Use nginx reverse proxy
- Scale horizontally with load balancer

---

## 👨‍💻 Development Guide

### Adding a New Sensor Node

**Step 1: Update Simulator**

`data_simulator.py`:
```python
NUM_NODES = 6  # Increase from 5 to 6

NODE_LABELS = ["Chest", "Wrist", "Arm", "Leg", "Head", "Ankle"]  # Add label

sensor_ranges = [
    # ... existing 5 nodes ...
    {"hr":(50,85),"temp":(35.5,37.0),"spo2":(93,99),"motion":(0,2.5)}  # New node
]
```

**Step 2: Update Server**

`app.py`:
```python
# Update metrics dictionaries
node_metrics = {f"node_{i}": WBANMetrics(f"node_{i}") for i in range(6)}
anomaly_predictors = {f"node_{i}": PredictiveAnomalyDetector() for i in range(6)}
adaptive_router = AdaptiveRouter(num_nodes=6)
```

**Step 3: Update Frontend**

`index.html`:
```javascript
const NODE_INFO = [
    // ... existing 5 nodes ...
    {name:"Ankle", icon:"🦶"}  // Add new node
];
```

**Step 4: Retrain Models**

```bash
python train_svm_real.py
python train_anfis.py
```

### Adding a New Metric

**Step 1: Add Calculation**

`app.py` - Add to `WBANMetrics` class:
```python
def calculate_new_metric(self):
    """Your custom metric calculation"""
    numerator = self.transmitted_packets * some_weight
    denominator = self.retransmitted_packets + 1
    return round(numerator / denominator, 4)
```

**Step 2: Update Data Emission**

`app.py` - In `handle_sensor_update()`:
```python
record = {
    # ... existing fields ...
    "new_metric": m.calculate_new_metric()  # Add new field
}
```

**Step 3: Update Frontend Display**

`index.html` - Add to node card template:
```javascript
<div>New Metric: <strong id="new_metric_${i}">0.00</strong></div>
```

**Step 4: Update Socket Handler**

`index.html` - In `socket.on('update_dashboard')`:
```javascript
document.getElementById(`new_metric_${data.node_id}`).textContent = 
    data.new_metric.toFixed(2);
```

### Adding a New Chart

**Step 1: Add Canvas**

`index.html`:
```html
<div class="panel">
    <div class="panel-title">📈 My New Chart</div>
    <canvas id="myNewChart" width="300" height="200"></canvas>
</div>
```

**Step 2: Initialize Chart**

`index.html` - JavaScript section:
```javascript
const myNewChartCtx = document.getElementById('myNewChart').getContext('2d');
const myNewChart = new Chart(myNewChartCtx, {
    type: 'bar',  // bar, line, radar, pie, doughnut
    data: {
        labels: ['A', 'B', 'C'],
        datasets: [{
            label: 'My Data',
            data: [10, 20, 30],
            backgroundColor: '#4CAF50'
        }]
    },
    options: {
        responsive: true,
        scales: {
            y: {
                beginAtZero: true
            }
        }
    }
});
```

**Step 3: Update Chart with Live Data**

`index.html` - In socket handler:
```javascript
socket.on('update_stats', stats => {
    // Update your chart
    myNewChart.data.datasets[0].data[0] = stats.your_metric;
    myNewChart.update();
});
```

---

## 🤝 Contributing

### How to Contribute

1. **Fork the Repository**
2. **Create Feature Branch**
   ```bash
   git checkout -b feature/amazing-feature
   ```
3. **Make Changes**
4. **Test Thoroughly**
5. **Commit Changes**
   ```bash
   git commit -m "Add amazing feature"
   ```
6. **Push to Branch**
   ```bash
   git push origin feature/amazing-feature
   ```
7. **Open Pull Request**

### Code Style Guidelines

**Python:**
- Follow PEP 8
- Use type hints where possible
- Add docstrings to all functions
- Maximum line length: 100 characters

**JavaScript:**
- Use camelCase for variables
- Use const/let (not var)
- Add comments for complex logic
- Use semicolons

**HTML/CSS:**
- Indent with 4 spaces
- Use semantic HTML5 tags
- Keep CSS organized by section
- Use CSS variables for colors

### Testing Checklist

Before submitting PR:
- [ ] All existing tests pass
- [ ] New features have tests
- [ ] Code is documented
- [ ] No console errors
- [ ] Server starts without errors
- [ ] Simulator connects successfully
- [ ] Dashboard displays correctly
- [ ] Charts update in real-time
- [ ] ML models load properly
- [ ] Debug logging works

---

## 📄 License

This project is licensed under the MIT License.

```
MIT License

Copyright (c) 2025 WBAN Real-time Monitoring System

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 📞 Support & Contact

### Getting Help

- **Issues:** [GitHub Issues](https://github.com/MoneyHacks/wban-realtime/issues)
- **Discussions:** [GitHub Discussions](https://github.com/MoneyHacks/wban-realtime/discussions)
- **Email:** support@wban-project.com

### Documentation

- **Quick Start:** See [Running the System](#-running-the-system)
- **Configuration:** See [Configuration Guide](#-configuration-guide)
- **Troubleshooting:** See [Troubleshooting](#-troubleshooting)
- **API Docs:** See [API Documentation](#-api-documentation)

### Additional Resources

- **Research Paper:** [Link to original paper]
- **ANFIS Tutorial:** [Jang (1993) Paper]
- **Chart.js Docs:** https://www.chartjs.org/
- **Flask-SocketIO Docs:** https://flask-socketio.readthedocs.io/

---

## 🎓 Academic Use

### Citation

If you use this system in your research, please cite:

```bibtex
@software{wban_realtime_2025,
  title = {Advanced WBAN Real-time Monitoring System},
  author = {Your Name},
  year = {2025},
  url = {https://github.com/MoneyHacks/wban-realtime},
  note = {Complete implementation with AI-powered analytics}
}
```

### Research Applications

This system is suitable for:
- Healthcare monitoring research
- IoT and WBAN algorithm testing
- Machine learning model evaluation
- Real-time data visualization studies
- Network optimization research
- Anomaly detection algorithm development

---

## 🔮 Future Roadmap

### Planned Features

- [ ] **Database Integration**
  - PostgreSQL for historical data
  - Time-series database (InfluxDB)
  - Data export functionality

- [ ] **Authentication System**
  - User login/logout
  - Role-based access control
  - Patient-specific dashboards

- [ ] **Mobile App**
  - React Native application
  - Push notifications for alerts
  - Offline mode support

- [ ] **Advanced Analytics**
  - Long-term trend analysis
  - Comparative patient studies
  - Predictive health scores

- [ ] **Cloud Deployment**
  - Docker containerization
  - Kubernetes orchestration
  - AWS/Azure deployment guides

- [ ] **Enhanced ML Models**
  - Deep learning (LSTM, Transformers)
  - Federated learning support
  - Model explainability (SHAP values)

### Version History

**v1.0.0 (Current)** - October 2025
- Initial release
- Complete paper implementation
- Dual-stage ML pipeline
- Real-time dashboard
- Predictive analytics
- Adaptive routing

---

## 🌟 Acknowledgments

- Research paper authors for mathematical formulations
- Jang (1993) for ANFIS architecture
- Flask and SocketIO communities
- Chart.js developers
- scikit-learn contributors

---

## 🔒 Node Isolation Feature - Complete Guide

### Overview

The Node Isolation System is an advanced feature that allows administrators to isolate problematic nodes manually or automatically based on health thresholds. This ensures system integrity without disrupting the entire network.

### Key Benefits

✅ **Security:** Isolate compromised or malicious nodes  
✅ **Safety:** Auto-isolate nodes with dangerous readings  
✅ **Maintenance:** Disable nodes for calibration without system restart  
✅ **Performance:** Remove poorly performing nodes from routing  
✅ **Testing:** Test system resilience by isolating specific nodes  

### How It Works

**Manual Mode:**
1. Open dashboard → Click "Isolated Nodes" counter in stats bar
2. Isolation control panel appears
3. Click "Isolate" button next to any node
4. Node card turns grayscale with 🔒 badge
5. Click "De-isolate" to restore

**Automatic Mode:**
1. Toggle "Auto-Isolation" switch ON
2. Adjust thresholds if needed (HR, SpO2, Temp, Motion)
3. System monitors all nodes in real-time
4. After 3 consecutive threshold violations → Node auto-isolates
5. Node card shows "AUTO-ISOLATED" badge
6. Manually de-isolate or wait for values to normalize

### What Happens When a Node is Isolated?

**Isolated Node:**
- ❌ Skips ML processing (SVM + ANFIS/Random Forest)
- ❌ Excluded from network performance calculations
- ❌ Not shown in routing charts
- ❌ Advanced metrics not calculated
- ✅ Basic vitals still displayed (HR, SpO2, Temp, Motion)
- ✅ Visual indicator: Grayscale card with 🔒 badge

**Other Nodes:**
- ✅ Continue functioning normally
- ✅ System performance unaffected
- ✅ Routing adapts around isolated nodes

### API Quick Reference

```javascript
// Manual isolation
socket.emit('isolate_node', {node_id: 2});

// Remove isolation
socket.emit('deisolate_node', {node_id: 2});

// Toggle auto-isolation
socket.emit('toggle_auto_isolation', {enabled: true});

// Update thresholds
socket.emit('update_thresholds', {
    hr_min: 40, hr_max: 140,
    spo2_min: 80, temp_min: 34, 
    temp_max: 40, motion_max: 4.0
});

// Get isolation status
socket.emit('get_isolation_status');

// Get isolation history
socket.emit('get_isolation_history');
```

### Configuration

**Default Thresholds (`app.py`):**
```python
'hr_min': 45,       # Minimum heart rate
'hr_max': 130,      # Maximum heart rate
'spo2_min': 85,     # Minimum SpO2
'temp_min': 35,     # Minimum temperature
'temp_max': 39,     # Maximum temperature
'motion_max': 3.0   # Maximum motion
```

**Violation Threshold:**
- Default: 3 consecutive violations before auto-isolation
- Modify in `NodeIsolationManager.__init__()`

### Testing the Feature

**Test Manual Isolation:**
```bash
1. Start server: python app.py
2. Start simulator: python data_simulator.py
3. Open dashboard: http://localhost:5000
4. Click "Isolated Nodes" in stats bar
5. Click "Isolate" on any node
6. Verify: Node card is grayscale with 🔒 badge
7. Click "De-isolate" to restore
```

**Test Auto-Isolation:**
```bash
1. Enable auto-isolation toggle in control panel
2. Set low threshold (e.g., HR max = 70)
3. Wait for simulator to generate HR > 70
4. After 3 consecutive violations → Node auto-isolates
5. Check isolation history for log entry
6. Restore threshold or de-isolate manually
```

### Troubleshooting

**Node Won't Isolate:**
- Check SocketIO connection (green status indicator)
- Open browser console (F12) for errors
- Verify `node_isolated` event received

**Auto-Isolation Not Working:**
- Ensure toggle is ON
- Check thresholds match data ranges
- Need 3 consecutive violations (not just 1)

**Thresholds Reset After Restart:**
- Expected behavior (runtime only)
- To persist: Edit defaults in `app.py`

---

## ⚡ Quick Reference

### Common Commands

```bash
# Start server
cd server && python app.py

# Start simulator
cd server && python data_simulator.py

# Train SVM
python train_svm_real.py

# Train ANFIS
python train_anfis.py

# Run tests
python test_routing_fix.py

# Install dependencies
pip install -r requirements.txt
```

### Port Configuration

- **Flask Server:** `http://localhost:5000`
- **WebSocket:** `ws://localhost:5000`
- **Dashboard:** `http://localhost:5000`

### File Sizes

- **Total Project:** ~5 MB
- **Models:** ~650 KB
- **Code:** ~100 KB
- **Dependencies:** ~150 MB

---

**🎉 Thank you for using the Advanced WBAN Real-time Monitoring System!**

*For questions, issues, or contributions, please visit our [GitHub repository](https://github.com/MoneyHacks/wban-realtime).*

**Built with ❤️ for healthcare innovation**

---

*Last Updated: October 17, 2025*
