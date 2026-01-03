# 🏟️ Premier Lig Maç Tahmin Sistemi 🏟️

Bu proje, İngiltere Premier Lig maçlarını tahmin etmek için makine öğrenmesi modelleri kullanır.
Kullanıcı sadece ev sahibi ve deplasman takım isimlerini girer, sistem otomatik olarak son 5 maç ortalamalarını veri setinden çeker ve tahmin yapar.
Tahminler, Ev Sahibi Kazanır / Berabere / Deplasman Kazanır olasılıkları olarak yüzdelik biçimde gösterilir.



---

## 📝 Adım Adım Açıklama

### 1️⃣ 01_clean_base.py – Ham Veriyi Temizleme

- `matches.csv` dosyasını okur.
- Gereksiz sütunları atar.
- Tarihleri `datetime` formatına çevirir.
- Home/Away ve maç sonucunu (`W/D/L`) numerik olarak encode eder.
- İşlenmiş veri: `step1_base.csv`.

---

### 2️⃣ 02_team_form.py – Takım Form Analizi

- Her takımın son maçlarından puan ve gol istatistiklerini hesaplar.
- Son 5 maçın ortalamaları alınır (`form_last_5`, `gf_avg_last_5`, `ga_avg_last_5`).
- İlk maçlarda oluşan NaN değerleri 0 ile doldurulur.
- İşlenmiş veri: `step2_team_form.csv`.

---

### 3️⃣ 03_build_match_table.py – Maç Eşleştirme

- Ev ve deplasman maçları ayrılır.
- Aynı maçlar merge edilerek tek satırda birleştirilir.
- Model için gerekli feature’lar çıkarılır (`home_form`, `away_form`, `home_gf_avg`, vb.).
- İşlenmiş veri: `step3_match_features.csv`.

---

### 4️⃣ 04_feature_engineering.py – Feature Engineering

- Güç farkı feature’ları türetilir:
  - `form_diff` = Ev formu - Deplasman formu
  - `gf_diff` = Ev gol ort. - Deplasman gol ort.
  - `ga_diff` = Deplasman gol yeme ort. - Ev gol yeme ort.
  - `goal_balance_diff` = `gf_diff + ga_diff`
- İşlenmiş veri: `step4_features.csv`.

---

### 5️⃣ 05_train_test_split.py – Train/Test Split ve Scaling

- Features ve target (`result`) ayrılır.
- %75 train, %25 test split.
- Standartlaştırma (`StandardScaler`) uygulanır.
- Önemli veriler pickle ile kaydedilir:
  - `scaler.pkl`
  - `feature_columns.pkl`
  - `train_test.pkl` (X_train, X_test, y_train, y_test)

---

### 6️⃣ 06_train_models.py – Model Eğitimi

- Logistic Regression, Random Forest ve Gradient Boosting modelleri eğitilir.
- Test seti ile doğruluk (`accuracy`) ve sınıflandırma raporu alınır.
- Eğitim tamamlandıktan sonra modeller pickle ile kaydedilir (`Random_Forest_model.pkl` vb.).

---

### 7️⃣ 07_predict_single_match.py – Tek Maç Tahmini

- Kullanıcı tek maç için ev ve deplasman takım istatistiklerini girer (veya otomatik çekilebilir).
- Daha önce kaydedilmiş scaler ve feature columns ile veri ölçeklendirilir.
- Kaydedilmiş model ile **multi-class olasılık tahmini** yapılır.
- Örnek çıktı:


---

# 💻 Kullanım Örneği
### Kullanıcıdan takım isimlerini al
home_team = "Arsenal"
away_team = "Liverpool"

Çıktı:

⚽ MAÇ TAHMİNİ: Arsenal vs Liverpool

🏠 Ev Sahibi Kazanır  : 53.00%

🤝 Beraberlik        : 16.30%

🛫 Deplasman Kazanır  : 30.70%

---

Olasılıklar son 5 maç ortalamalarına dayalıdır.

Kullanıcı veri girişi ile sistem tam otomatik çalışır.




---

# 🔧 Kurulum ve Çalıştırma

## Gereksinimler:

- Python 3.10+
- Pandas
- Scikit-learn


> ⚡ Öneri: Sadece 06 (Modeller Karşılaştırması) ve 07’yi (Maç Yüzdelik Tahminler) tekrar çalıştırarak yeni tahminler elde edebilirsiniz.

---

## 🏅 Proje Özeti

- **Amacı:** Premier Lig maç sonuçlarını geçmiş maç verilerine dayanarak tahmin etmek.
- **Yöntem:** Feature Engineering + Machine Learning (Random Forest öncelikli).
- **Kullanıcı Girişi:** Ev ve deplasman takımları.
- **Çıktı:** Maçın olası sonuç yüzdeleri (Home Win / Draw / Away Win).

---

## 📌 Notlar

- Kullanıcı, istenirse son 5 maç ortalamalarını otomatik çekerek sadece takım isimlerini girebilir.
- Daha fazla takım ve sezon verisi ile tahmin doğruluğu artırılabilir.



