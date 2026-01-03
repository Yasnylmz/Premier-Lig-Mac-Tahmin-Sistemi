import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import pickle

df = pd.read_csv("data/processed/step4_features.csv")

# Sadece sayısal feature'lar model için
numerical_features = [
    "home_form", "away_form",
    "home_gf_avg", "away_gf_avg",
    "home_ga_avg", "away_ga_avg",
    "form_diff", "gf_diff", "ga_diff",
    "goal_balance_diff",
    "season"
]

X = df[numerical_features]
y = df["result"]

# Train/Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

# Scaling
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled  = scaler.transform(X_test)

# Feature columns sırasını kaydet
feature_columns = X.columns.tolist()

# Kaydet
with open("data/processed/scaler.pkl", "wb") as f:
    pickle.dump(scaler, f)
with open("data/processed/feature_columns.pkl", "wb") as f:
    pickle.dump(feature_columns, f)
with open("data/processed/train_test.pkl", "wb") as f:
    pickle.dump((X_train_scaled, X_test_scaled, y_train, y_test), f)

print("✅ ADIM 5 TAMAMLANDI")
