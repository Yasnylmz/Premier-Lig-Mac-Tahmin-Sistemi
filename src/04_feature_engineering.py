import pandas as pd

df = pd.read_csv("data/processed/step3_match_features.csv")

# Güç farkı feature'ları
df["form_diff"] = df["home_form"] - df["away_form"]
df["gf_diff"] = df["home_gf_avg"] - df["away_gf_avg"]
df["ga_diff"] = df["away_ga_avg"] - df["home_ga_avg"]  # az gol yiyen avantajlı
df["goal_balance_diff"] = df["gf_diff"] + df["ga_diff"]

# Modelde kullanılacak kolonlar
features = [
    "home_form", "away_form",
    "home_gf_avg", "away_gf_avg",
    "home_ga_avg", "away_ga_avg",
    "form_diff", "gf_diff", "ga_diff",
    "goal_balance_diff",
    "season",
    "result",
    "home_team", "away_team", "date"
]

df = df[features]
df.to_csv("data/processed/step4_features.csv", index=False)
print("✅ ADIM 4 TAMAMLANDI")
