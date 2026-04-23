import sqlite3
#Modüler mimari: Az önce yazdığımız veri_motoru bu dosyaya "KÜTÜPHANE" gibi dahil ediyoruz.
from veri_motoru import verileri_cek_ve_temizle

def veritabanina_yukle():
    # 1. Motoru çalıştır ve sepetleri teslim al
    urunler_listesi, yorumlar_listesi = verileri_cek_ve_temizle()

    # 2. Veritabanına bağlan ve ilişkileri (Foreign Key) aç

    baglanti = sqlite3.connect("veri/eticaret_ambari.db")
    cursor = baglanti.cursor() # cursor ile komutlarımızı database e ileteceğiz.

    cursor.execute("PRAGMA foreign_keys = ON;")
    
    print("\n💾 Veritabanına yazma işlemi başlıyor...")

    # ==========================================
    # ÜRÜNLERİ YÜKLEME AŞAMASI
    # ==========================================
    # INSERT OR REPLACE: Eğer bu ID'ye sahip bir ürün daha önce kaydedilmişse, 
    # hata verme, üstüne yeni güncel halini yaz (Buna Upsert denir)
    urun_sorgusu = """
                    INSERT OR REPLACE INTO urunler (urun_id, baslik, kategori, marka, ham_fiyat, indirim_yuzdesi, net_fiyat, stok)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """

    for u in urunler_listesi:
        # Soru işaretleri (?) yerine sırasıyla verileri yerleştiriyoruz.
        # Bu yöntem SQL Injection (Hack) saldırılarını ve tırnak işareti hatalarını engeller!
        cursor.execute(urun_sorgusu,(
            u['urun_id'],
            u['baslik'],
            u['kategori'],
            u['marka'],
            u['ham_fiyat'],
            u['indirim_yuzdesi'],
            u['net_fiyat'],
            u['stok'], 
        ))
    # ==========================================
    # YORUMLARI YÜKLEME AŞAMASI
    # ==========================================
    # Eski yorumları temizleyip taze bir başlangıç yapıyoruz ki aynı yorumlar çiftlenmesin
    cursor.execute("DELETE FROM yorumlar")

    yorum_sorgusu = """
      INSERT INTO yorumlar(urun_id, kullanici, puan, yorum_metni)
      VALUES(?,?,?,?)
    """
    
    for y in yorumlar_listesi:
        cursor.execute(yorum_sorgusu, (
            y['urun_id'],
            y['kullanici'],
            y['puan'],
            y['yorum_metni']    
        ))
    
    # 3. Değişiklikleri onayla (Commit) ve köprüyü kapat
    baglanti.commit()
    baglanti.close()

    print(f"✅ İŞLEM TAMAMLANDI: {len(urunler_listesi)} ürün ve {len(yorumlar_listesi)} yorum veritabanına başarıyla yüklendi!")

# Bu dosya pyhton da çalıştırıldığında veri tabanına verileri yükler
if __name__ == "__main__":
    veritabanina_yukle()