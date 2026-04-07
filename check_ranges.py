import pandas as pd
import pickle

# Load datasets
real_df = pd.read_csv("WSN-DS.csv")
sim_df = pd.read_csv("feature_dataset.csv")

# Clean column names
real_df.columns = real_df.columns.str.strip()

features = [
    "DATA_S", "DATA_R", "Data_Sent_To_BS", 
    "Dist_To_CH", "dist_CH_To_BS", "Expaned Energy", "Is_CH"
]

print(f"{'Feature':<20} | {'Real (WSN-DS) Range':<25} | {'Simulated Range':<25}")
print("-" * 75)

for f in features:
    real_min, real_max = real_df[f].min(), real_df[f].max()
    sim_min, sim_max = sim_df[f].min(), sim_df[f].max()
    print(f"{f:<20} | {real_min:>8.2f} to {real_max:>8.2f} | {sim_min:>8.2f} to {sim_max:>8.2f}")

# Check Label Case Sensitivity
try:
    le = pickle.load(open("label_encoder.pkl", "rb"))
    print("\nLabels the AI knows (learned):", le.classes_)
except:
    print("\nCould not find label_encoder.pkl")