import os  # Bilgisayardaki dosya ve klasör yollarını yönetmek için kullanılır.
import pandas as pd  # Verileri tablo yapısında düzenlemek ve CSV dosyası oluşturmak için kullanılır.
import zipfile  # .zip uzantılı sıkıştırılmış dosyaların içeriğini açmak için kullanılır.
from bs4 import BeautifulSoup  # HTML kodlarını parçalara ayırıp içindeki etiketleri (link, form vb.) saymak için kullanılır.

# Analiz edilecek ham verilerin bulunduğu klasör yolu
input_path = r"C:\Users\msi\Desktop\PythonProject\veriler"

def extract_features_from_content(content):
    """HTML içeriğini analiz eder ve sayısal özellik listesi döndürür."""
    try:
        soup = BeautifulSoup(content, 'html.parser')  # HTML içeriğini işlenebilir bir yapıya dönüştürür.
        features = [
            len(content),                          # 1. HTML kodunun toplam karakter uzunluğunu ölçer.
            len(soup.find_all('script')),          # 2. Sayfadaki JavaScript (script) etiketi sayısını bulur.
            len(soup.find_all('form')),            # 3. Kullanıcıdan bilgi alan form yapılarının sayısını bulur.
            len(soup.find_all('input')),           # 4. Şifre veya metin girilen giriş kutularının sayısını bulur.
            len(soup.find_all('a')),               # 5. Sayfadaki toplam tıklanabilir bağlantı (link) sayısını bulur.
            content.lower().count('password'),     # 6. Kod içinde 'password' (şifre) kelimesinin kaç kez geçtiğini sayar.
            content.lower().count('login'),        # 7. Kod içinde 'login' (giriş) kelimesinin kaç kez geçtiğini sayar.
            content.lower().count('update'),       # 8. Kod içinde 'update' (güncelle) kelimesinin kaç kez geçtiğini sayar.
            content.lower().count('verify'),       # 9. Kod içinde 'verify' (doğrula) kelimesinin kaç kez geçtiğini sayar.
            content.lower().count('account')       # 10. Kod içinde 'account' (hesap) kelimesinin kaç kez geçtiğini sayar.
        ]
        # Yapay zeka modelimiz 40 giriş beklediği için kalan 30 özelliği 0 ile dolduruyoruz.
        while len(features) < 40:
            features.append(0)
        return features
    except:
        return None  # Dosya okunamıyorsa boş döner.

data_list = []  # Tüm dosyalardan çıkarılan özellikleri bu listede toplayacağız.
categories = {'iyi': 0, 'phishing': 1}  # Güvenli sitelere 0, zararlı sitelere 1 etiketi veriyoruz.

# ... (üstteki fonksiyonlar aynı kalsın)

print("🚀 Veri işleme fabrikası çalışıyor...")
sayac = 0  # Kaç dosya işlendiğini saymak için sayaç ekliyoruz

for category, label in categories.items():
    folder_path = os.path.join(input_path, category)
    if not os.path.exists(folder_path): continue

    for fname in os.listdir(folder_path):
        fpath = os.path.join(folder_path, fname)
        if fname.endswith('.zip'):
            with zipfile.ZipFile(fpath, 'r') as z:
                for zname in z.namelist():
                    if zname.endswith(('.html', '.htm')):
                        with z.open(zname) as f:
                            content = f.read().decode('utf-8', errors='ignore')
                            features = extract_features_from_content(content)
                            if features:
                                features.append(label)
                                data_list.append(features)

                                sayac += 1  # Her dosyada sayacı artır
                                if sayac % 100 == 0:  # Her 100 dosyada bir ekrana bilgi bas
                                    print(f"✅ {sayac} adet HTML dosyası başarıyla işlendi...")

# Toplanan tüm verileri CSV dosyasına başlık olmadan kaydeder.
df = pd.DataFrame(data_list)
df.to_csv('HTML_Ozellik_Tablosu_Final_V2.csv', index=False, header=False)
print(f"🎯 İşlem Tamam! {len(data_list)} adet veri CSV'ye dönüştürüldü.")