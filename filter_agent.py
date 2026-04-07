import time
import json
import os
import pandas as pd
import numpy as np

CAP = "captured_packets.json"
CSV = "feature_dataset.csv"
LIVE = "feature_dataset_live.json"
WINDOW = 5.0  # seconds

def read_all_packets():
    if not os.path.exists(CAP):
        open(CAP, "a").close()
        return []

    try:
        with open(CAP, "r") as f:
            lines = f.readlines()
            if not lines:
                return []
            return [json.loads(l.strip()) for l in lines if l.strip()]
    except (json.JSONDecodeError, IOError):
        return []

def extract_features(window_packets):
    if len(window_packets) == 0: return None

    total_packets = len(window_packets)
    
    # Base Raw Calculations
    raw_data_s = sum(p["packet_size"] for p in window_packets)
    dropped_packets = sum(1 for p in window_packets if p.get("dropped", False))
    received_count = total_packets - dropped_packets
    
    # Calculate Data Received based on actual success
    raw_data_r = sum(p["packet_size"] for p in window_packets if not p.get("dropped", False))
    # Destination "Node1" mapping from your C++ WriteLog function
    raw_data_to_bs = sum(p["packet_size"] for p in window_packets if p.get("destination") == "Node1")

    # Hop Count and Distance
    avg_hop = float(np.mean([p["hop_count"] for p in window_packets]))

    # Energy Model (Agentic calculation)
    tx_e = total_packets * 0.0012 
    rx_e = received_count * 0.0006
    # Penalty for distance and drops
    raw_energy = tx_e + rx_e + (avg_hop * 0.05) + (dropped_packets * 0.01)

    # CH logic: If many sources are sending to this window, it's acting as a hub
    is_ch = 1 if len(set(p["source"] for p in window_packets)) > 5 else 0

    # --- THE CALIBRATION SHIFT (Matching WSN-DS ranges) ---
    row = {
        # Dividing by 100 brings 512/1024 bytes down to the 5.0-15.0 range
        "DATA_S": round(raw_data_s / 100.0, 3), 
        "DATA_R": round(raw_data_r / 100.0, 3), 
        "Data_Sent_To_BS": round(raw_data_to_bs / 100.0, 3),
        
        # Scaling distance to match WSN-DS (approx 0-50)
        "Dist_To_CH": round(avg_hop * 5.0, 3), 
        "dist_CH_To_BS": round(avg_hop * 7.5, 3),
        
        # Shrinking energy to match WSN-DS (approx 0.01-0.2)
        "Expaned Energy": round(raw_energy / 20.0, 4), 
        
        "Is_CH": is_ch
    }
    return row

if __name__ == "__main__":
    print("🚀 Filtering Agent started (Calibrated for WSN-DS Model)")

    # Clean start: Ensure files are fresh for the demo
    if os.path.exists(CSV):
        os.remove(CSV)
    if os.path.exists(LIVE):
        os.remove(LIVE)
        
    open(CSV, "a").close()
    open(LIVE, "w").close()

    while True:
        packets = read_all_packets()

        if not packets:
            time.sleep(0.5)
            continue

        # Get packets from the last 5 seconds based on their simulated timestamp
        # We use the max timestamp in the file as "now" for simulated time consistency
        if packets:
            latest_sim_time = max(p["timestamp"] for p in packets)
            window_packets = [p for p in packets if latest_sim_time - p["timestamp"] <= WINDOW]
            
            feat = extract_features(window_packets)

            if feat:
                df = pd.DataFrame([feat])
                if os.stat(CSV).st_size == 0:
                    df.to_csv(CSV, index=False)
                else:
                    df.to_csv(CSV, mode="a", header=False, index=False)

                with open(LIVE, "w") as f:
                    f.write(json.dumps(feat) + "\n")

                print(f"📊 Feature Window Extracted: Energy={feat['Expaned Energy']} | Drop Ratio Detected")

        time.sleep(WINDOW)





















