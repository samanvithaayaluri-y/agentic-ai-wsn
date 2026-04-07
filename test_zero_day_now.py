import pickle
import pandas as pd
import numpy as np

# 1. Load the Anomaly Brain
with open("iso_forest_model.pkl", "rb") as f:
    iso_model = pickle.load(f)

# 2. TEST CASE A: A perfectly 'Normal' packet
# Based on WSN-DS patterns for healthy nodes
normal_data = pd.DataFrame([{
    "DATA_S": 50.0, 
    "DATA_R": 45.0, 
    "Data_Sent_To_BS": 40.0, 
    "Dist_To_CH": 15.0, 
    "dist_CH_To_BS": 25.0, 
    "Expaned Energy": 2.5, 
    "Is_CH": 0
}])

# 3. TEST CASE B: A 'Zero-Day' Anomaly
# High Energy and High Hops, but Low Data (Strange signature)
anomaly_data = pd.DataFrame([{
    "DATA_S": 10.0, 
    "DATA_R": 2.0, 
    "Data_Sent_To_BS": 1.0, 
    "Dist_To_CH": 150.0, 
    "dist_CH_To_BS": 200.0, 
    "Expaned Energy": 85.0, 
    "Is_CH": 1
}])

# 4. Get Predictions
# Isolation Forest returns 1 for Normal and -1 for Anomaly
pred_normal = iso_model.predict(normal_data)[0]
pred_anomaly = iso_model.predict(anomaly_data)[0]

print(f"✅ Normal Test Result: {'PASSED (Normal)' if pred_normal == 1 else 'FAILED'}")
print(f"🚨 Anomaly Test Result: {'PASSED (Detected Zero-Day)' if pred_anomaly == -1 else 'FAILED'}")