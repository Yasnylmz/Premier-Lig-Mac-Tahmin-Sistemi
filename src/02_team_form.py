import pandas as pd

df = pd.read_csv("data/processed/step1_base.csv")
df = df.sort_values("date")

# Maç sonucu → puan dönüşümü Kazanma = 3, Beraberlik = 1, Mağlubiyet = 0
df["points"] = df["result_encoded"].map({2:3, 1:1, 0:0})

# 🔒 Leakage önlemi 
df["points_prev"] = df.groupby("team")["points"].shift(1)
df["gf_prev"] = df.groupby("team")["gf"].shift(1)
df["ga_prev"] = df.groupby("team")["ga"].shift(1)

# 🔥 SON 5 MAÇ ORTALAMALARI
df["form_last_5"] = df.groupby("team")["points_prev"].rolling(5, min_periods=1).mean().reset_index(level=0, drop=True)
df["gf_avg_last_5"] = df.groupby("team")["gf_prev"].rolling(5, min_periods=1).mean().reset_index(level=0, drop=True)
df["ga_avg_last_5"] = df.groupby("team")["ga_prev"].rolling(5, min_periods=1).mean().reset_index(level=0, drop=True)

# NaN doldur
df = df.fillna(0)

# Temizlik
df = df.drop(columns=["points", "points_prev", "gf_prev", "ga_prev"])

df.to_csv("data/processed/step2_team_form.csv", index=False)
print("✅ ADIM 2 TAMAMLANDI")
