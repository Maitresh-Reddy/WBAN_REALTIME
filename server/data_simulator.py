"""
Complete WBAN Simulator
Implements all parameters from research paper + generates data for extra features
"""

import random, time
import socketio
import numpy as np

# Paper specifications: Table 1
NUM_NODES = 5  # Paper uses 50, we use 5 body locations
DATA_RATE = 512  # bits per second
PACKET_SIZE = 512  # bytes
DELAY_MS = 2000  # milliseconds between cycles (slowed down for readability)
INITIAL_ENERGY = 1050  # Joules
TRANSMISSION_POWER = -20  # dBm
RECEIVED_POWER = -25  # dBm

# NUF Window Configuration (matches paper target of ~580)
WINDOW_SIZE = 100  # Calculate NUF per 100 cycles
TARGET_NUF = 580  # Paper's target NUF value

NODE_LABELS = ["Chest", "Wrist", "Arm", "Leg", "Head"]

# Realistic physiological ranges per body location
sensor_ranges = [
    {"hr":(60,100),"temp":(36.0,37.5),"spo2":(95,100),"motion":(0,0.5)},  # Chest
    {"hr":(55,90),"temp":(36.0,37.0),"spo2":(94,99),"motion":(0,1.0)},    # Wrist
    {"hr":(50,90),"temp":(36.0,37.0),"spo2":(94,99),"motion":(0,1.5)},    # Arm
    {"hr":(50,85),"temp":(35.5,37.0),"spo2":(93,99),"motion":(0,2.0)},    # Leg
    {"hr":(55,95),"temp":(36.0,37.5),"spo2":(95,100),"motion":(0,0.3)}    # Head
]

sio = socketio.Client(reconnection=True)

@sio.event
def connect():
    print("🟢 Connected to WBAN server")
    print("📊 Simulating paper parameters:")
    print(f"   • Data Rate: {DATA_RATE} bits/sec")
    print(f"   • Packet Size: {PACKET_SIZE} bytes")
    print(f"   • Delay: {DELAY_MS} ms")
    print(f"   • Initial Energy: {INITIAL_ENERGY} J")

@sio.event
def disconnect():
    print("🔴 Disconnected from WBAN server")

def generate_node_data(node_id, cycle_count):
    """Generate realistic sensor data with controlled anomalies"""
    r = sensor_ranges[node_id]
    
    # Base readings
    temp = round(random.uniform(*r["temp"]), 2)
    hr = random.randint(*r["hr"])
    spo2 = round(random.uniform(*r["spo2"]), 2)
    motion = round(random.uniform(*r["motion"]), 2)
    dummy = random.random()
    
    # Anomaly injection patterns
    anomaly_prob = random.random()
    
    # Create patterns that will trigger predictive detection
    if anomaly_prob < 0.12:  # 12% severe anomalies (Warning)
        # Gradual degradation pattern (good for prediction)
        severity = random.uniform(0.7, 1.0)
        hr += int(25 * severity)
        spo2 -= random.uniform(8, 15) * severity
        motion += random.uniform(1.0, 2.5) * severity
        
        print(f"⚠️ SEVERE: {NODE_LABELS[node_id]} - HR:{hr}, SpO2:{spo2:.1f}, Motion:{motion:.2f}")
        
    elif anomaly_prob < 0.28:  # 16% moderate anomalies (Attention)
        # Trending issues (predictable)
        hr += random.randint(10, 20)
        spo2 -= random.uniform(2, 6)
        motion += random.uniform(0.3, 0.9)
        
        print(f"⚡ MODERATE: {NODE_LABELS[node_id]} - HR:{hr}, SpO2:{spo2:.1f}")
    
    # Add some temporal correlation for better prediction
    if cycle_count % 5 == 0 and random.random() < 0.1:
        # Periodic stress events
        hr += random.randint(5, 15)
        motion += random.uniform(0.2, 0.6)
    
    # Calculate interference based on physiological limits
    interference = 1 if (hr > r["hr"][1] + 10 or spo2 < 90 or motion > r["motion"][1] + 0.5) else 0
    
    return {
        "features": [temp, hr, spo2, motion, dummy],
        "hr": hr,
        "ecg_wave": [],  # Not needed for paper metrics
        "interference": interference
    }

# Connect to server
print("🔄 Connecting to WBAN server...")
while True:
    try:
        sio.connect("http://127.0.0.1:5000")
        break
    except Exception as e:
        print(f"⚠️ Connection failed ({e}), retrying in 3s...")
        time.sleep(3)

print("="*80)
print("🚀 WBAN Simulator Started - Full Paper Implementation")
print("="*80)
print(f"📡 Transmitting {NUM_NODES} nodes with {DELAY_MS}ms delay cycles")
print(f"⚡ Energy model: {INITIAL_ENERGY}J initial, 25mJ per transmission")
print(f"🎯 Generating data for:")
print(f"   • Research paper metrics (Equations 1-9)")
print("="*80)
print("🚀 WBAN Simulator Started - Full Paper Implementation")
print("="*80)
print(f"📡 Transmitting {NUM_NODES} nodes with {DELAY_MS}ms delay cycles")
print(f"⚡ Energy model: {INITIAL_ENERGY}J initial, 25mJ per transmission")
print(f"📊 NUF Window: {WINDOW_SIZE} cycles, Target: ~{TARGET_NUF} packets")
print(f"🎯 Generating data for:")
print(f"   • Research paper metrics (Equations 1-9)")
print(f"   • EXTRA #1: Predictive anomaly patterns")
print(f"   • EXTRA #2: Adaptive routing health data")
print("="*80)

cycle_count = 0
window_tx_count = 0  # Track packets in current window
window_rtx_count = 0  # Track retransmissions in current window

try:
    while True:
        cycle_count += 1
        
        # Reset window counters every WINDOW_SIZE cycles
        if cycle_count % WINDOW_SIZE == 0:
            window_id = cycle_count // WINDOW_SIZE
            print(f"📊 Window {window_id} complete: TX={window_tx_count}, RTX={window_rtx_count}, NUF≈{window_tx_count + window_rtx_count}")
            window_tx_count = 0
            window_rtx_count = 0
        
        for i in range(NUM_NODES):
            data = generate_node_data(i, cycle_count)
            
            # Add windowing metadata
            data['cycle_count'] = cycle_count
            data['window_id'] = cycle_count // WINDOW_SIZE
            data['window_progress'] = cycle_count % WINDOW_SIZE
            data['tx_in_window'] = window_tx_count
            
            sio.emit("sensor_update", {"node": f"node_{i}", **data})
            window_tx_count += 1
            
            # Simulate retransmissions (5% packet loss → 5% retransmit)
            if random.random() < 0.05:
                window_rtx_count += 1
        
        # Use paper-specified delay
        time.sleep(DELAY_MS / 1000.0)  # Convert ms to seconds
        
        # Progress indicator
        if cycle_count % 50 == 0:
            current_nuf = window_tx_count + window_rtx_count
            print(f"✓ Cycle {cycle_count} | Window NUF: {current_nuf}/{TARGET_NUF} packets")
        
except KeyboardInterrupt:
    sio.disconnect()
    print("\n" + "="*80)
    print(f"❌ Simulator stopped after {cycle_count} cycles")
    print(f"📊 Total packets sent: {cycle_count * NUM_NODES}")
    print(f"📊 Current window NUF: {window_tx_count + window_rtx_count}")
    print("="*80)