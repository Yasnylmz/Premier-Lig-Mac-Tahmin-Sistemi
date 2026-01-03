import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.metrics import accuracy_score, classification_report
import pickle

# Train/Test ve feature_columns yükle
with open("data/processed/train_test.pkl", "rb") as f:
    X_train_scaled, X_test_scaled, y_train, y_test = pickle.load(f)

with open("data/processed/feature_columns.pkl", "rb") as f:
    feature_columns = pickle.load(f)

models = {
    "Logistic Regression": LogisticRegression(max_iter=2000),
    "Random Forest": RandomForestClassifier(n_estimators=300, random_state=42),
    "Gradient Boosting": GradientBoostingClassifier(random_state=42)
}

results = []

for name, model in models.items():
    print("\n" + "="*40)
    print(f"MODEL: {name}")
    model.fit(X_train_scaled, y_train)
    y_pred = model.predict(X_test_scaled)

    acc = accuracy_score(y_test, y_pred)
    print(f"Doğruluk: {acc:.4f}")
    print(classification_report(y_test, y_pred))

    # Modeli kaydet
    with open(f"data/processed/{name.replace(' ','_')}_model.pkl", "wb") as f:
        pickle.dump(model, f)

    results.append({"Model": name, "Accuracy": acc})

# Karşılaştırma
results_df = pd.DataFrame(results)
print("\n📊 MODEL KARŞILAŞTIRMA")
print(results_df.sort_values(by="Accuracy", ascending=False))
