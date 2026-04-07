import pandas as pd
import pickle
from sklearn.ensemble import IsolationForest

# 1. Load data
df = pd.read_csv("WSN-DS.csv")
df.columns = df.columns.str.strip()

# 2. Filter for ONLY Normal traffic (Zero-Day models learn 'Normal')
normal_data = df[df["Attack type"] == "Normal"]

features = ["DATA_S", "DATA_R", "Data_Sent_To_BS", "Dist_To_CH", "dist_CH_To_BS", "Expaned Energy", "Is_CH"]
X_train = normal_data[features]

# 3. Train Isolation Forest
# contamination=0.05 assumes 5% of your 'normal' data might be noisy
iso_forest = IsolationForest(n_estimators=100, contamination=0.01, random_state=42)
iso_forest.fit(X_train)

# 4. Save the "Anomaly Brain"
with open("iso_forest_model.pkl", "wb") as f:
    pickle.dump(iso_forest, f)

print("🛡️ Zero-Day Detection Model (Isolation Forest) saved!")