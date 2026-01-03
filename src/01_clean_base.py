import pandas as pd

# Ham veriyi oku
df = pd.read_csv("data/raw/matches.csv")

# Otomatik gelen index kolonu
df = df.drop(columns=["Unnamed: 0"], errors="ignore")

# Tarihi parse et
df["date"] = pd.to_datetime(df["date"])

# 🎯 SADECE GEREKLİ KOLONLAR
df = df[
    [
        "date",
        "team",
        "opponent",
        "venue",
        "gf",
        "ga",
        "season",
        "result"
    ]
]

# Home / Away encode
df["home"] = df["venue"].map({
    "Home": 1,
    "Away": 0
})

# Target encode
df["result_encoded"] = df["result"].map({
    "W": 2,
    "D": 1,
    "L": 0
})

# Gereksiz string kolonları kaldır
df = df.drop(columns=["venue", "result"])

# Kaydet
df.to_csv("data/processed/step1_base.csv", index=False)
print("✅ ADIM 1 TAMAMLANDI")
