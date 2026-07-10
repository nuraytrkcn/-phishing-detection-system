# Makine Öğrenmesi Destekli Oltalama (Phishing) Tespit Sistemi

Bu proje, Karabük Üniversitesi Yapay Zeka Operatörlüğü bölümü kapsamında geliştirilen uçtan uca bir makine öğrenmesi projesidir. Sistem; PDF, Excel ve QR kod tabanlı oltalama (phishing) saldırılarını tespit etmek amacıyla tasarlanmıştır.

## 🚀 Özellikler
- **Veri Analizi & Ön İşleme:** Pandas ve NumPy kullanılarak veri temizleme ve özellik mühendisliği (Feature Engineering) süreçleri yürütülmüştür.
- **Model Geliştirme:** CIC Trap4Phish 2025 veri seti üzerinde Scikit-Learn kütüphanesi kullanılarak **Random Forest** modeli eğitilmiştir.
- **Model Değerlendirme:** Model başarısı Accuracy, Precision, Recall ve F1-Score metrikleriyle test edilmiştir.
- **Kullanıcı Arayüzü:** Kullanıcıların dosyalarını yükleyerek oltalama analizi yapabileceği **Streamlit** ve **Tkinter** tabanlı arayüzler entegre edilmiştir.
- **Model Dağıtımı:** Eğitilen model `joblib` ile kaydedilerek uygulama içerisine entegre edilmiştir.

## 🛠️ Kullanılan Teknolojiler
- **Dil:** Python
- **Kütüphaneler:** Pandas, NumPy, Scikit-Learn, TensorFlow, Joblib, Matplotlib
- **Arayüz:** Streamlit, Tkinter
- **Geliştirme Ortamı:** Google Colab, VS Code
