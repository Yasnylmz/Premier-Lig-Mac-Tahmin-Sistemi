import pandas as pd

df = pd.read_csv("data/processed/step2_team_form.csv")

# Ev ve deplasman maçlarını ayır
home_df = df[df["home"] == 1]
away_df = df[df["home"] == 0]

# Aynı maçları eşleştir
matches = home_df.merge(
    away_df,
    left_on=["date", "team"],
    right_on=["date", "opponent"],
    suffixes=("_home", "_away")
)

# 🎯 MODEL TABLOSU
final_df = pd.DataFrame({
    "home_form": matches["form_last_5_home"],
    "away_form": matches["form_last_5_away"],
    "home_gf_avg": matches["gf_avg_last_5_home"],
    "away_gf_avg": matches["gf_avg_last_5_away"],
    "home_ga_avg": matches["ga_avg_last_5_home"],
    "away_ga_avg": matches["ga_avg_last_5_away"],
    "season": matches["season_home"],
    "result": matches["result_encoded_home"],
    "home_team": matches["team_home"],
    "away_team": matches["team_away"],
    "date": matches["date"]
})

final_df.to_csv("data/processed/step3_match_features.csv", index=False)
print("✅ ADIM 3 TAMAMLANDI")
