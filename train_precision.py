import pandas as pd
import pickle
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split

# 1. Load the base dataset
df = pd.read_csv("WSN-DS.csv")
df.columns = df.columns.str.strip()

# Defining features exactly as they appear in your dataset
features = ["DATA_S", "DATA_R", "Data_Sent_To_BS", "Dist_To_CH", "dist_CH_To_BS", "Expaned Energy", "Is_CH"]
X = df[features].copy()
y = df["Attack type"].copy()

# 2. Add "Extra Intelligence" (Manual samples to strengthen detection)
extra_attacks = pd.DataFrame([
    [500.0, 10.0, 5.0, 100.0, 150.0, 50.0, 1, "Flooding"],
    [1000.0, 5.0, 2.0, 150.0, 200.0, 80.0, 1, "Flooding"],
    [5000.0, 0.0, 0.0, 200.0, 250.0, 150.0, 1, "Flooding"],
    [5.0, 0.0, 0.0, 50.0, 100.0, 10.0, 0, "Blackhole"]
], columns=features + ["Attack type"])

# Combine raw WSN-DS data with your extra attack signatures
X = pd.concat([X, extra_attacks[features]], ignore_index=True)
y = pd.concat([y, extra_attacks["Attack type"]], ignore_index=True)

# 3. SPLIT DATA: 80% for training, 20% for testing (Paper Results)
# Use '=' for assignment; 0.2 creates the 20% test set
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. SAVE TEST DATA: This creates the CSV your Decision Agent evaluates
pd.concat([X_test, y_test], axis=1).to_csv("test_dataset.csv", index=False)

# 5. Encode Labels and Train Random Forest
le = LabelEncoder()
y_train_encoded = le.fit_transform(y_train)

rf = RandomForestClassifier(n_estimators=100, random_state=42)
rf.fit(X_train, y_train_encoded)

# 6. Save the trained model components
with open("model.pkl", "wb") as f: 
    pickle.dump(rf, f)
with open("label_encoder.pkl", "wb") as f: 
    pickle.dump(le, f)

print("✅ Final Training complete. 'test_dataset.csv' and models are ready!")



# import pandas as pd
# import pickle
# import numpy as np
# from sklearn.ensemble import RandomForestClassifier
# from sklearn.preprocessing import LabelEncoder

# df = pd.read_csv("WSN-DS.csv")
# df.columns = df.columns.str.strip()

# features = ["DATA_S", "DATA_R", "Data_Sent_To_BS", "Dist_To_CH", "dist_CH_To_BS", "Expaned Energy", "Is_CH"]
# X = df[features].copy()
# y = df["Attack type"].copy()
# extra_attacks = pd.DataFrame([
#     [500.0, 10.0, 5.0, 100.0, 150.0, 50.0, 1, "Flooding"],
#     [1000.0, 5.0, 2.0, 150.0, 200.0, 80.0, 1, "Flooding"],
#     [5000.0, 0.0, 0.0, 200.0, 250.0, 150.0, 1, "Flooding"],
#     [5.0, 0.0, 0.0, 50.0, 100.0, 10.0, 0, "Blackhole"]
# ], columns=features + ["Attack type"])

# X = pd.concat([X, extra_attacks[features]], ignore_index=True)
# y = pd.concat([y, extra_attacks["Attack type"]], ignore_index=True)

# # Encode and Train
# le = LabelEncoder()
# y_encoded = le.fit_transform(y)

# rf = RandomForestClassifier(n_estimators=100, random_state=42)
# rf.fit(X, y_encoded)

# # Save
# with open("model.pkl", "wb") as f: pickle.dump(rf, f)
# with open("label_encoder.pkl", "wb") as f: pickle.dump(le, f)

# print("✅ Precision Model Saved. It now understands high-traffic attacks!")