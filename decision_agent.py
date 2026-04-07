import time
import json
import os
import pickle
import pandas as pd
import numpy as np

# File paths
LIVE = "feature_dataset_live.json"
ALERTS = "alerts.json"
TEST_DATA = "test_dataset.csv"  # The 20% split created by train_precision.py

FEATURE_COLUMNS = [
    "DATA_S",
    "DATA_R",
    "Data_Sent_To_BS",
    "Dist_To_CH",
    "dist_CH_To_BS",
    "Expaned Energy",
    "Is_CH"
]

def load_pickle(path):
    try:
        with open(path, "rb") as f:
            return pickle.load(f)
    except Exception as e:
        print(f"❌ Failed to load {path}: {e}")
        return None

if __name__ == "__main__":
    print("Dual-Core Decision Agent started (Known + Zero-Day Detection)")

    # 1. Load trained components
    rf_model = load_pickle("model.pkl")
    label_encoder = load_pickle("label_encoder.pkl")
    iso_model = load_pickle("iso_forest_model.pkl")

    if any(m is None for m in [rf_model, label_encoder, iso_model]):
        print("❌ Models missing. Run training scripts first.")
        exit(1)

    # --- EVALUATION BLOCK FOR IEEE RESEARCH PAPER ---
    if os.path.exists(TEST_DATA):
        try:
            from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
            import matplotlib.pyplot as plt

            print("📊 Generating Performance Matrix from unseen test data...")
            test_df = pd.read_csv(TEST_DATA)
            X_test = test_df[FEATURE_COLUMNS]
            
            # Encode text labels to numbers to match model output
            y_test_raw = test_df["Attack type"]
            y_test_encoded = label_encoder.transform(y_test_raw)

            # Generate Predictions
            y_pred = rf_model.predict(X_test)
            
            # Plot and Save
            plt.figure(figsize=(10, 8), dpi=300)
            cm = confusion_matrix(y_test_encoded, y_pred)
            disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=label_encoder.classes_)
            disp.plot(cmap='Greys', values_format='d')
            plt.title("Confusion Matrix: Agentic-IDS Performance")
            
            plt.savefig("confusion-matrix.png", bbox_inches='tight')
            print("✅ confusion_matrix.png saved! Upload this to Overleaf.")
        except Exception as e:
            print(f"⚠️ Performance evaluation skipped: {e}")
    else:
        print("ℹ️ test_dataset.csv not found. Skipping static matrix generation.")

    # --- REAL-TIME MONITORING LOOP ---
    open(ALERTS, "a").close()
    last_alert = None 

    while True:
        if not os.path.exists(LIVE):
            time.sleep(0.5)
            continue

        try:
            with open(LIVE, "r") as f:
                raw = f.read().strip()
                if not raw:
                    time.sleep(0.5)
                    continue
                feat = json.loads(raw)
        except Exception:
            time.sleep(0.5)
            continue

        try:
            X = pd.DataFrame([[feat[col] for col in FEATURE_COLUMNS]], columns=FEATURE_COLUMNS)

            # LAYER 1: RANDOM FOREST (KNOWN ATTACKS)
            pred_id = rf_model.predict(X)[0]
            raw_attack_type = label_encoder.inverse_transform([pred_id])[0]
            probs = rf_model.predict_proba(X)[0]
            confidence = max(probs)

            # LAYER 2: ISOLATION FOREST (ZERO-DAY DETECTION)
            is_anomaly = iso_model.predict(X)[0]

            # Explainable Reasoning
            importances = rf_model.feature_importances_
            top_feat_idx = np.argmax(importances)
            reasoning = f"High influence from {FEATURE_COLUMNS[top_feat_idx]}"

            # OVERRIDE LOGIC for Zero-Day Detection
            if raw_attack_type == "Normal" and is_anomaly == -1:
                raw_attack_type = "Zero-Day Anomaly"
                confidence = 0.99
                reasoning = "⚠️ Unseen data pattern detected (Zero-Day Outlier)"

            print(f"🔍 Scan: {raw_attack_type} ({confidence:.2f}) | Reasoning: {reasoning}")

            # ALERT GENERATION
            if "normal" not in raw_attack_type.lower():
                alert_key = f"{raw_attack_type}_{round(feat['Expaned Energy'], 1)}"

                if alert_key != last_alert:
                    alert = {
                        "time": time.time(),
                        "attack": raw_attack_type.strip(),
                        "confidence": round(float(confidence), 3),
                        "reasoning": reasoning,
                        "features": feat
                    }
                    with open(ALERTS, "a") as f:
                        f.write(json.dumps(alert) + "\n")
                    print(f"🚨 ALERT: {raw_attack_type} detected!")
                    last_alert = alert_key

        except Exception as e:
            print(f"❌ Decision Logic Error: {e}")

        time.sleep(1)








# import time
# import json
# import os
# import pickle
# import pandas as pd
# import numpy as np

# LIVE = "feature_dataset_live.json"
# ALERTS = "alerts.json"

# FEATURE_COLUMNS = [
#     "DATA_S",
#     "DATA_R",
#     "Data_Sent_To_BS",
#     "Dist_To_CH",
#     "dist_CH_To_BS",
#     "Expaned Energy",
#     "Is_CH"
# ]

# def load_pickle(path):
#     try:
#         with open(path, "rb") as f:
#             return pickle.load(f)
#     except Exception as e:
#         print(f"❌ Failed to load {path}: {e}")
#         return None

# if __name__ == "__main__":
#     print("Dual-Core Decision Agent started (Known + Zero-Day Detection)")

#     # 1. Load all three components
#     rf_model = load_pickle("model.pkl")
#     label_encoder = load_pickle("label_encoder.pkl")
#     iso_model = load_pickle("iso_forest_model.pkl")

#     if any(m is None for m in [rf_model, label_encoder, iso_model]):
#         print(" One or more models are missing. Ensure both training scripts were run.")
#         exit(1)

#     open(ALERTS, "a").close()
#     last_alert = None 
#     # --- EVALUATION BLOCK FOR RESEARCH PAPER ---
# # Add this right before "while True:"
# try:
#     from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
#     import matplotlib.pyplot as plt

#     print("Performance matrix")
    
#     test_df = pd.read_csv("WSN-DS.csv") 
#     X_test = test_df[FEATURE_COLUMNS]
#     y_test = test_df["Attack type"]

#     # 1. Generate Predictions
#     y_pred = rf_model.predict(X_test)
    
#     # 2. Create the Matrix
#     cm = confusion_matrix(y_test, y_pred)
    
#     # 3. Plot and Save
#     plt.figure(figsize=(10, 8), dpi=300)
#     disp = ConfusionMatrixDisplay(confusion_matrix=cm, 
#                                   display_labels=label_encoder.classes_)
#     disp.plot(cmap='Blues', values_format='d')
#     plt.title("Confusion Matrix: Routing Attack Detection Performance")
    
#     # Save this file to upload to Overleaf
#     plt.savefig("confusion_matrix.png", bbox_inches='tight')
#     print("✅ confusion_matrix.png has been saved successfully!")
# except Exception as e:
#     print(f"⚠️ Performance evaluation skipped: {e}")
# # ---------------------------------------------
#     while True:
#         if not os.path.exists(LIVE):
#             time.sleep(0.5)
#             continue

#         try:
#             with open(LIVE, "r") as f:
#                 raw = f.read().strip()
#                 if not raw:
#                     time.sleep(0.5)
#                     continue
#                 feat = json.loads(raw)
#         except Exception:
#             time.sleep(0.5)
#             continue

#         try:
#             X = pd.DataFrame([[feat[col] for col in FEATURE_COLUMNS]], columns=FEATURE_COLUMNS)

#             # --- LAYER 1: RANDOM FOREST (KNOWN ATTACKS) ---
#             pred_id = rf_model.predict(X)[0]
#             raw_attack_type = label_encoder.inverse_transform([pred_id])[0]
            
#             probs = rf_model.predict_proba(X)[0]
#             confidence = max(probs)

#             # --- LAYER 2: ISOLATION FOREST (ZERO-DAY DETECTION) ---
#             # 1 = Normal, -1 = Anomaly
#             is_anomaly = iso_model.predict(X)[0]

#             importances = rf_model.feature_importances_
#             top_feat_idx = np.argmax(importances)
#             reasoning = f"High influence from {FEATURE_COLUMNS[top_feat_idx]}"

#             # --- THE OVERRIDE LOGIC ---
#             if raw_attack_type == "Normal" and is_anomaly == -1:
#                 raw_attack_type = "Zero-Day Anomaly"
#                 confidence = 0.99  # Forced high confidence for anomaly detection
#                 reasoning = "⚠️ Unseen data pattern detected (Zero-Day Outlier)"

#             print(f"🔍 Scan result: {raw_attack_type} ({confidence:.2f} confidence)")

#             # Check if it is an attack or a Zero-Day
#             if "normal" not in raw_attack_type.lower():
                
#                 alert_key = f"{raw_attack_type}_{round(feat['Expaned Energy'], 1)}"

#                 if alert_key != last_alert:
#                     alert = {
#                         "time": time.time(),
#                         "attack": raw_attack_type.strip(),
#                         "confidence": round(float(confidence), 3),
#                         "reasoning": reasoning,
#                         "features": feat
#                     }

#                     with open(ALERTS, "a") as f:
#                         f.write(json.dumps(alert) + "\n")

#                     print(f"🚨 ALERT: {raw_attack_type} detected! Reasoning: {reasoning}")
#                     last_alert = alert_key

#         except Exception as e:
#             print(f"❌ Decision Logic Error: {e}")

#         time.sleep(1)






















# # decision_agent.py
# import time
# import json
# import os
# import pickle
# import pandas as pd
# import numpy as np

# LIVE = "feature_dataset_live.json"
# ALERTS = "alerts.json"

# FEATURE_COLUMNS = [
#     "DATA_S",
#     "DATA_R",
#     "Data_Sent_To_BS",
#     "Dist_To_CH",
#     "dist_CH_To_BS",
#     "Expaned Energy",
#     "Is_CH"
# ]

# def load_pickle(path):
#     try:
#         with open(path, "rb") as f:
#             return pickle.load(f)
#     except Exception as e:
#         print(f"❌ Failed to load {path}: {e}")
#         return None

# if __name__ == "__main__":
#     print("Decision Maker Agent started (Agentic Reasoning Mode)")

#     open(ALERTS, "a").close()
#     model = load_pickle("model.pkl")
#     label_encoder = load_pickle("label_encoder.pkl")

#     if model is None or label_encoder is None:
#         print("❌ Model or Label Encoder missing. Exiting.")
#         exit(1)

#     last_alert = None 

#     while True:
#         if not os.path.exists(LIVE):
#             time.sleep(0.5)
#             continue

#         try:
#             with open(LIVE, "r") as f:
#                 raw = f.read().strip()
#                 if not raw:
#                     time.sleep(0.5)
#                     continue
#                 feat = json.loads(raw)
#         except Exception:
#             time.sleep(0.5)
#             continue

#         try:
#             # Prepare input
#             X = pd.DataFrame([[feat[col] for col in FEATURE_COLUMNS]], columns=FEATURE_COLUMNS)

#             # Predict attack type
#             pred_id = model.predict(X)[0]
#             raw_attack_type = label_encoder.inverse_transform([pred_id])[0]
            
#             # Prediction confidence
#             probs = model.predict_proba(X)[0]
#             confidence = max(probs)

#             # AGENTIC REASONING: Find the top contributing feature
#             # We approximate this by looking at feature importance * the current feature values
#             importances = model.feature_importances_
#             top_feat_idx = np.argmax(importances)
#             reasoning = f"High influence from {FEATURE_COLUMNS[top_feat_idx]}"

#             print(f"🔍 Scan result: {raw_attack_type} ({confidence:.2f} confidence)")

#             # Check if it is an attack (Case-insensitive check)
#             if "normal" not in raw_attack_type.lower():
                
#                 # Prevent spam: only alert if attack type changes or energy significantly shifts
#                 alert_key = f"{raw_attack_type}_{round(feat['Expaned Energy'], 1)}"

#                 if alert_key != last_alert:
#                     alert = {
#                         "time": time.time(),
#                         "attack": raw_attack_type.strip(),
#                         "confidence": round(float(confidence), 3),
#                         "reasoning": reasoning,
#                         "features": feat
#                     }

#                     with open(ALERTS, "a") as f:
#                         f.write(json.dumps(alert) + "\n")

#                     print(f"🚨 ALERT: {raw_attack_type} detected! Reasoning: {reasoning}")
#                     last_alert = alert_key

#         except Exception as e:
#             print(f"❌ Decision Logic Error: {e}")

#         time.sleep(1)