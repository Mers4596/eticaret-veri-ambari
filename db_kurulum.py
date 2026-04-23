import sqlite3

def veritabani_kur():
    # Veritabanına bağlan dosya yoksa veri klasörü içerisinde direkt oluştur
    baglanti = sqlite3.connect("veri/eticaret_ambari.db")
    cursor = baglanti.cursor()
    
    # SQLite'da Foreign Key (İlişki) özelliğini aktif ediyoruz
    cursor.execute("PRAGMA foreign_keys = ON;")

    # ==========================================
    # 1. TABLO: ÜRÜNLER (Ana Tablo)
    # ==========================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS urunler(
            urun_id INTEGER PRIMARY KEY,
            baslik TEXT NOT NULL,
            kategori TEXT,
            marka TEXT,
            ham_fiyat REAL,
            indirim_yuzdesi REAL,
            net_fiyat REAL,
            stok INTEGER
        )
    """
    )

    # ==========================================
    # 2. TABLO: YORUMLAR (Bağlı Alt Tablo)
    # ==========================================
    # ON DELETE CASCADE: Eğer bir ürünü silersek, ona ait yorumlar da otomatik silinsin.
    cursor.execute("""
             
            CREATE TABLE IF NOT EXISTS yorumlar(
                yorum_id INTEGER PRIMARY KEY AUTOINCREMENT,
                urun_id INTEGER NOT NULL,
                kullanici TEXT,
                puan INTEGER,
                yorum_metni TEXT,
                FOREIGN KEY(urun_id) REFERENCES urunler(urun_id) ON DELETE CASCADE
            )
    """
    )

    baglanti.commit()
    baglanti.close()

    print("✅ SİSTEM MİMARİSİ HAZIR: 'urunler' ve 'yorumlar' tabloları başarıyla oluşturuldu ve birbirine bağlandı!")
    
# Bu dosya pyton da çalıştırıldığında veritabanı kurulur.
if __name__ == "__main__":
    veritabani_kur()
    
    

    