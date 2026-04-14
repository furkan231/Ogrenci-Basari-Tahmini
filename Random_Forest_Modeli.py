import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# 1. VERİYİ YÜKLEME (Güncellendi: student-por.csv)
try:
    # Dosya adı student-por.csv, ayırıcı ise noktalı virgüldür.
    df = pd.read_csv('student-por.csv', sep=';')
    print("✅ Veri başarıyla yüklendi! Öğrenci sayısı:", len(df))
except FileNotFoundError:
    print("❌ HATA: 'student-por.csv' dosyası klasörde bulunamadı! İsmi kontrol et.")
    exit()

# 2. ÖZELLİK MÜHENDİSLİĞİ (Feature Engineering)
# Hedef: 10 ve üzeri not alan geçer (1), altı kalır (0)
df['Basari_Durumu'] = np.where(df['G3'] >= 10, 1, 0)

# Alkol ve Aile Skoru
df['Total_Alcohol'] = df['Dalc'] + df['Walc']
df['Family_Edu'] = df['Medu'] + df['Fedu']

# 3. VERİ ÖN İŞLEME
# Kategorik verileri sayıya çevirme
df_encoded = pd.get_dummies(df, drop_first=True)

# Girdiler (X) ve Hedef (y)
# G1 ve G2 notlarını şimdilik modelde TUTUYORUZ (Yüksek doğruluk için).
X = df_encoded.drop(['Basari_Durumu', 'G3'], axis=1) 
y = df_encoded['Basari_Durumu']

# 4. EĞİTİM VE TEST
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 5. MODEL KURMA (Random Forest)
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 6. SONUÇLAR
y_pred = model.predict(X_test)
dogruluk = accuracy_score(y_test, y_pred)

print("-" * 40)
print(f"🏆 MODEL DOĞRULUK ORANI (Accuracy): %{dogruluk * 100:.2f}")
print("-" * 40)
print("\n--- Detaylı Rapor ---")
print(classification_report(y_test, y_pred))

# 7. GRAFİK ÇİZİMİ
plt.figure(figsize=(10, 6))
feat_importances = pd.Series(model.feature_importances_, index=X.columns)
feat_importances.nlargest(10).plot(kind='barh', color='purple')
plt.title('Öğrenci Başarısını Etkileyen En Önemli 10 Faktör (Portekizce Dersi)')
plt.xlabel('Önem Derecesi')
plt.tight_layout()
plt.show()