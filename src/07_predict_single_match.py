import pandas as pd
import pickle

# Kullanıcıdan takım isimleri
home_team = input("Ev sahibi takım ismi: ").strip()
away_team = input("Deplasman takım ismi: ").strip()

# Dataset
df = pd.read_csv("data/processed/step4_features.csv")

# Son 5 maç ortalamalarını alan fonksiyon
def get_last_5_avg(team_name):
    # Ev veya deplasman fark etmez, son maçları al
    team_data = pd.concat([
        df[df["home_team"]==team_name][["home_form","home_gf_avg","home_ga_avg","date"]],
        df[df["away_team"]==team_name][["away_form","away_gf_avg","away_ga_avg","date"]].rename(
            columns={"away_form":"home_form","away_gf_avg":"home_gf_avg","away_ga_avg":"home_ga_avg"}
        )
    ]).sort_values("date").tail(5)
    home_form = team_data["home_form"].mean()
    gf_avg = team_data["home_gf_avg"].mean()
    ga_avg = team_data["home_ga_avg"].mean()
    return home_form, gf_avg, ga_avg

home_form, home_gf_avg, home_ga_avg = get_last_5_avg(home_team)
away_form, away_gf_avg, away_ga_avg = get_last_5_avg(away_team)

# 🔹 Scaler ve feature_columns yükle
with open("data/processed/scaler.pkl", "rb") as f:
    scaler = pickle.load(f)
with open("data/processed/feature_columns.pkl", "rb") as f:
    feature_columns = pickle.load(f)

# 🔹 Model yükle (Random Forest)
with open("data/processed/Random_Forest_model.pkl", "rb") as f:
    model = pickle.load(f)

# 🔹 Feature dataframe oluştur
raw_match = {
    "home_form": home_form,
    "away_form": away_form,
    "home_gf_avg": home_gf_avg,
    "away_gf_avg": away_gf_avg,
    "home_ga_avg": home_ga_avg,
    "away_ga_avg": away_ga_avg,
    "season": df["season"].max()  # sezonu otomatik al
}

match_df = pd.DataFrame(columns=feature_columns)
match_df.loc[0] = 0
for col in raw_match:
    match_df[col] = raw_match[col]

# Türetilmiş feature
match_df["form_diff"] = match_df["home_form"] - match_df["away_form"]
match_df["gf_diff"] = match_df["home_gf_avg"] - match_df["away_gf_avg"]
match_df["ga_diff"] = match_df["away_ga_avg"] - match_df["home_ga_avg"]
match_df["goal_balance_diff"] = match_df["gf_diff"] + match_df["ga_diff"]

# Feature sırası
match_df = match_df[feature_columns]

# Scaling uygula
match_scaled = scaler.transform(match_df)

# Tahmin
probabilities = model.predict_proba(match_scaled)[0]
classes = model.classes_

# Tahmin sonuçlarını daha anlaşılır yazdır
print(f"\n⚽ MAÇ TAHMİNİ: {home_team} vs {away_team}\n")
print("🔹 Olasılıklar (yüzde olarak):")
print("-"*35)

for cls, prob in zip(classes, probabilities):
    if cls == 2:
        label = "🏠 Ev Sahibi Kazanır"
    elif cls == 1:
        label = "🤝 Beraberlik"
    else:
        label = "🛫 Deplasman Kazanır"
    
    

    print(f"{label:20s} : {prob*100:6.2f}%")

print("-"*35)
