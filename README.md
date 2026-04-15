# 📊 Veri Madenciliği ile Öğrenci Başarı Tahmini

Bu proje, lise öğrencilerinin demografik ve sosyal verilerini kullanarak akademik başarılarını (geçti/kaldı) tahmin eden bir makine öğrenmesi çalışmasıdır.

## 🎯 Projenin Amacı
Öğrencilerin sınav notları henüz oluşmadan; aile yapısı, sosyal alışkanlıklar ve geçmiş başarısızlıklar gibi verilerle "riskli" öğrencileri erkenden tespit etmek.

## 🧠 Kullanılan Modeller ve Başarı Oranları
* **Destek Vektör Makineleri (SVM):** %77.5 Doğruluk (Accuracy)
* **Random Forest:** %75+ Doğruluk
* **Veri Dengeleme:** Dengesiz veri seti için "Undersampling" yöntemi uygulanmıştır.

## 📈 Öne Çıkan Bulgular
Analiz sonucunda başarıyı etkileyen en kritik 3 faktör:
1. **Geçmiş Başarısızlıklar (Failures)**
2. **Devamsızlık Sayısı (Absences)**
3. **Ebeveyn Eğitim Düzeyi (Medu & Fedu)**
