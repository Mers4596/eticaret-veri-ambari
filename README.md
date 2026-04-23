# E-Ticaret Veri Ambarı ve Canlı Analiz Paneli 🛒📊

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)
![SQLite](https://img.shields.io/badge/SQLite-Database-lightgrey.svg)
![Pandas](https://img.shields.io/badge/Pandas-Data_Analysis-150458.svg)
![Schedule](https://img.shields.io/badge/Schedule-Automation-green.svg)

Bu proje, gerçek dünya senaryolarına uygun olarak tasarlanmış, uçtan uca bir **Veri Mühendisliği ve Veri Analitiği (ETL)** projesidir. Harici bir API'den dinamik olarak veri çeker, bu veriyi temizleyip zenginleştirir (Transform), ilişkisel bir veritabanına yükler (Load), zamanlanmış görevlerle kendini günceller (Otopilot) ve son olarak modern bir web paneli üzerinden görselleştirir.

## ✨ Öne Çıkan Özellikler

- **Otonom Veri Motoru:** `dummyjson.com` API'sine bağlanarak sayfalar arası gezinir ve tüm ürün/yorum verilerini otomatik olarak çeker.
- **Akıllı Veri Temizleme & Zenginleştirme:** Ham veriyi alır, iç içe geçmiş JSON yapılarını düzleştirir ve indirim oranlarına göre *Net Fiyat* gibi yeni metrikler hesaplar.
- **İlişkisel Veritabanı Mimarisi:** Verileri SQLite üzerinde `urunler` ve `yorumlar` olmak üzere `Foreign Key` ve `ON DELETE CASCADE` mantığıyla birbirine bağlı, yapılandırılmış tablolarda saklar.
- **Güvenli ve Modern Veri Yazımı:** `INSERT OR REPLACE` (Upsert) mantığıyla veritabanını günceller. Veri tekrarını önler ve SQL Injection'a karşı parametrik sorgular kullanır.
- **Otopilot (Zamanlanmış Görevler):** Her gece saat `03:00`'da veritabanını API üzerinden aldığı en güncel verilerle otomatik olarak besler.
- **Dinamik Streamlit Dashboard:** SQL gücünü arkasına alarak veritabanından anlık sorgularla KPI'ları, marka sadakatini, fırsat ürünlerini ve stok durumlarını görselleştirir.

---

## 🏗️ Sistem Mimarisi (ETL Pipeline)

Proje 5 temel modülden oluşmaktadır:

1. **`db_kurulum.py`**: Veritabanı tablolarını (`urunler` ve `yorumlar`) ve aralarındaki ilişkileri kurar.
2. **`veri_motoru.py`**: Extract & Transform (Çekme ve Dönüştürme) adımlarını yönetir. API'yi sömürür ve temiz listeler döndürür.
3. **`veri_yukleyici.py`**: Load (Yükleme) adımını gerçekleştirir. Veri motorundan gelen taze veriyi veritabanına güvenli bir şekilde yazar.
4. **`otopilot.py`**: Pipeline'ı otomatikleştirir. Arka planda çalışarak her gün belirli saatte `veri_yukleyici.py` dosyasını tetikler.
5. **`dashboard.py`**: Son kullanıcıya hitap eden, verilerin SQL JOIN sorguları ile analiz edilip Streamlit ile görselleştirildiği paneldir.

---

## 🛠️ Kullanılan Teknolojiler

- **Backend / Veri İşleme:** Python, Requests
- **Otomasyon:** Schedule, Subprocess
- **Veri Manipülasyonu:** Pandas
- **Veritabanı:** SQLite3 (İlişkisel Veritabanı Yönetimi)
- **Frontend / Dashboard:** Streamlit

---

## 🚀 Kurulum ve Çalıştırma Rehberi

Bu kodları kendi sisteminizde sorunsuz bir şekilde çalıştırmak ve kullanmak için aşağıdaki adımları sırasıyla takip edebilirsiniz.

### 1. Projeyi İndirin ve Klasöre Gidin
İlk olarak projeyi bilgisayarınıza indirin (clone) veya ZIP olarak indirip çıkartın. Terminal (veya Komut İstemcisi) üzerinden projenin bulunduğu klasöre gidin:
```bash
git clone https://github.com/Mers4596/eticaret-veri-ambari.git
cd eticaret-veri-ambari
```

### 2. Gerekli Kütüphaneleri Kurun
Projenin çalışması için bazı Python kütüphanelerine ihtiyacınız var. Aşağıdaki komutla tüm bağımlılıkları tek seferde kurun:
```bash
pip install -r requirements.txt
```

### 3. Veritabanını İnşa Edin (İlk Kurulum)
Verileri saklayacağımız yapıyı oluşturmak için ilk olarak veritabanı kurulumunu yapıyoruz:
```bash
python db_kurulum.py
```
*(Bu komut `veri` klasörü içinde boş bir `eticaret_ambari.db` dosyası oluşturacaktır.)*

### 4. Verileri Manuel Olarak Çekin (İsteğe Bağlı)
Panelinizi hemen test etmek isterseniz, API'den ilk verileri manuel olarak çekip veritabanına yükleyin:
```bash
python veri_yukleyici.py
```

### 5. Analiz Panelini Başlatın 📊
Verileriniz hazır! Artık görselleri ve analizleri incelemek için Streamlit arayüzünü çalıştırabilirsiniz:
```bash
streamlit run dashboard.py
```
*(Bu işlem tarayıcınızda otomatik olarak yeni bir sekme açacak ve paneli gösterecektir.)*

### 6. 🤖 Otopilot'u Devreye Alın (Otomasyon)
Sistemin verileri her gün sizin yerinize otomatik olarak güncellemesini istiyorsanız, terminalde ayrı bir sekme açın ve otopilotu çalıştırın:
```bash
python otopilot.py
```
*(Otopilot açık kaldığı sürece her gece belirlenen saatte sistemi yenileyecektir. Bu terminal penceresini arka planda açık bırakabilirsiniz.)*

---

## 📸 Ekran Görüntüleri ve Örnek Kullanımlar

Aşağıdaki ekran görüntüleri projenin nasıl göründüğüne dair referanslardır. Kendi projelerinizi çalıştırdığınızda burada sizin verileriniz görünecektir.

> **1. Global E-Ticaret Canlı Analiz Paneli**
> 
> *Uygulamayı çalıştırdığınızda sizi karşılayacak ana ekran. En üstte özet KPI'lar ve hemen altında grafikler yer alır.*
> ![Dashboard Ekran Görüntüsü](https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/rainbow.png)
> <img src="https://via.placeholder.com/1000x500.png?text=E-Ticaret+Streamlit+Dashboard+Arayuzu" alt="Dashboard Ana Ekranı" width="100%">

> **2. Terminal Üzerinden Otonom Veri Çekimi İşlemi**
> 
> *`veri_yukleyici.py` veya `otopilot.py` çalıştığında arka planda API üzerinden akan veri trafiğinin özeti.*
> ![Log Görüntüsü](https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/rainbow.png)
> <img src="https://via.placeholder.com/800x250.png?text=100+Urun+ve+350+Yorum+Veritabanina+Yuklendi..." alt="Terminal Çıktısı" width="100%">

> **3. Otopilot Aktif Durumu**
>
> *`otopilot.py` çalışırken arkada nasıl beklediğini gösteren terminal ekranı.*
> ![Log Görüntüsü](https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/rainbow.png)
> <img src="https://via.placeholder.com/800x150.png?text=Saat+03:00+-+Otomatik+Pilot+devreye+girdi!" alt="Otopilot Çıktısı" width="100%">

---

## 📂 Klasör Yapısı

```text
E-ticaret_projesi/
│
├── veri/                     # SQLite veritabanı (eticaret_ambari.db) bu klasörde oluşur.
├── db_kurulum.py             # Veritabanı tablolarını oluşturan script
├── veri_motoru.py            # API'den veri çeken ve temizleyen script
├── veri_yukleyici.py         # Temizlenen veriyi SQLite'a kaydeden script
├── otopilot.py               # Her gece verileri güncelleyen otomasyon (Schedule) scripti
├── dashboard.py              # Streamlit arayüz kodları
├── requirements.txt          # Gerekli kütüphaneler listesi (.gitignore, vd.)
└── README.md                 # Proje dokümantasyonu (Kullanım Rehberi)
```

---

## 🤝 Katkıda Bulunma

Bu proje geliştirmeye açıktır! Pull request'ler (PR) memnuniyetle kabul edilir. Büyük değişiklikler için lütfen önce neyi değiştirmek istediğinizi tartışmak üzere bir issue (sorun) açın.

1. Bu depoyu Fork'layın
2. Kendi feature dalınızı oluşturun (`git checkout -b feature/YeniOzellik`)
3. Değişikliklerinizi commit'leyin (`git commit -m 'Harika bir özellik eklendi'`)
4. Dalınızı push'layın (`git push origin feature/YeniOzellik`)
5. Bir Pull Request açın

---

## 📜 Lisans

Bu proje [MIT Lisansı](https://opensource.org/licenses/MIT) altında lisanslanmıştır. Dilediğiniz gibi kullanabilir, değiştirebilir ve dağıtabilirsiniz.

---
⭐ *Eğer bu projeyi faydalı bulduysanız, yukarıdan bir yıldız (Star) bırakmayı unutmayın!* ⭐
