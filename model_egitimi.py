import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier


def model_egit():
    print("🚀 CIC-2025 Çoklu Format Yapay Zeka Eğitimi Başlıyor...\n")

    # --------- 1. WORD MODELİ EĞİTİMİ ---------
    try:
        df_word = pd.read_csv('Word_Top10_Features.csv')
        X_word = df_word.drop(columns=['file_name', 'label'], errors='ignore')
        y_word = df_word['label']
        X_train, X_test, y_train, y_test = train_test_split(X_word, y_word, test_size=0.2, random_state=42)
        model_word = RandomForestClassifier(n_estimators=100, random_state=42)
        model_word.fit(X_train, y_train)
        joblib.dump(model_word, 'phishing_word_model.pkl')
        print("📝 Word (Docx) Modeli Eğitildi.")
    except Exception as e:
        print(f"⚠️ Word hatası: {e}")

    # --------- 2. EXCEL MODELİ EĞİTİMİ ---------
    try:
        df_excel = pd.read_csv('Excel_Top10_Features.csv')
        X_excel = df_excel.drop(columns=['file_name', 'label'], errors='ignore')
        y_excel = df_excel['label']
        X_train, X_test, y_train, y_test = train_test_split(X_excel, y_excel, test_size=0.2, random_state=42)
        model_excel = RandomForestClassifier(n_estimators=100, random_state=42)
        model_excel.fit(X_train, y_train)
        joblib.dump(model_excel, 'phishing_excel_model.pkl')
        print("📊 Excel (Xlsx) Modeli Eğitildi.")
    except Exception as e:
        print(f"⚠️ Excel hatası: {e}")

    # --------- 3. PDF MODELİ EĞİTİMİ ---------
    try:
        df_pdf = pd.read_csv('PDF_Top10_features (1).csv')
        X_pdf = df_pdf.drop(columns=['label'], errors='ignore')
        y_pdf = df_pdf['label']
        X_train, X_test, y_train, y_test = train_test_split(X_pdf, y_pdf, test_size=0.2, random_state=42)
        model_pdf = RandomForestClassifier(n_estimators=100, random_state=42)
        model_pdf.fit(X_train, y_train)
        joblib.dump(model_pdf, 'phishing_pdf_model.pkl')
        print("📄 PDF Modeli Eğitildi.")
    except Exception as e:
        print(f"⚠️ PDF hatası: {e}")

    # --------- 4. HTML MODELİ EĞİTİMİ (BURASI SENİN KLASÖRÜNE GÖRE DÜZELTİLDİ) ---------
    try:
        # Klasöründeki parantezli tam ismi buraya yazdık knk!
        df_html = pd.read_csv('HTML_Top13_Features (1).csv')
        X_html = df_html.drop(columns=['file_name', 'url', 'label'], errors='ignore')
        y_html = df_html['label']
        X_train, X_test, y_train, y_test = train_test_split(X_html, y_html, test_size=0.2, random_state=42)
        model_html = RandomForestClassifier(n_estimators=100, random_state=42)
        model_html.fit(X_train, y_train)
        joblib.dump(model_html, 'phishing_html_model.pkl')
        print("🌐 HTML (Web Phishing) Modeli Başarıyla Eğitildi!")
    except Exception as e:
        print(f"⚠️ HTML tablosu eğitilirken hata: {e}")

    print("\n✅ İŞLEM TAMAM! Beyin dosyaları güncellendi.")


if __name__ == "__main__":
    model_egit()