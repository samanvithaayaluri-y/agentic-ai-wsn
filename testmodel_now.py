import pickle
import pandas as pd

# Load your 99% accurate model
model = pickle.load(open("model.pkl", "rb"))
le = pickle.load(open("label_encoder.pkl", "rb"))

# WE FORCE A MASSIVE DATA SPIKE HERE
test_data = {
    "DATA_S": 5000.0,   # Massive traffic
    "DATA_R": 100.0, 
    "Data_Sent_To_BS": 50.0, 
    "Dist_To_CH": 80.0, 
    "dist_CH_To_BS": 90.0, 
    "Expaned Energy": 150.0, # Massive energy
    "Is_CH": 1
}

X = pd.DataFrame([test_data])
pred_id = model.predict(X)[0]
label = le.inverse_transform([pred_id])[0]

print(f"🔬 MODEL DIAGNOSTIC RESULT: {label}")