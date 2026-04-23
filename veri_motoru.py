import requests

def verileri_cek_ve_temizle():
    print("🚀 Veri Çekme Motoru Başlatıldı. API sömürülüyor...\n")

    limit = 30 #Her sayfadan kaç ürün gelecek
    skip = 0

    tum_urunler = []
    tum_yorumlar = []

    # API'de ürün bitene kadar dönecek olan sonsuz döngü
    while True:
        # Dinamik URL: 'skip' değeri her seferinde artacak
        url = f"https://dummyjson.com/products?limit={limit}&skip={skip}"
        cevap = requests.get(url)
        ham_veri = cevap.json()

        # Siteden gelen ürünler listesini alıyoruz
        gelen_urunler = ham_veri.get('products', [])

        # EĞER GELEN LİSTE BOŞSA: Demek ki tüm sayfaları bitirdik, döngüyü kır! (Kritik Nokta)
        if len(gelen_urunler) == 0:
            print("\n ✅ Bütün sayfalar başarıyla tarandı. Veri kalmadı!")
            break # Döngüyü Kır ve Çık
        print(f"📦 {skip} ile {skip + limit} arasındaki ürünler çekiliyor...")

        # Gelen 30 ürünün içinde tek tek dönüyoruz (TRANSFORM AŞAMASI)
        for urun in gelen_urunler:
            urun_id = urun.get('id')
            ham_fiyat = urun.get('price', 0.0)
            indirim_orani = urun.get('discountPercentage', 0.0)
            stok = urun.get('stock', 0)
            # 1. ZENGİNLEŞTİRME (Derived Column): Net Fiyatı Biz Hesaplıyoruz
            indirim_miktari = ham_fiyat * (indirim_orani / 100)
            net_fiyat = round(ham_fiyat - indirim_miktari, 2) # Round ondalıklı sayıları virgülden sonra 2. basamağa  göre yuvarlar

            # Ürünü temizleyip sepete atıyoruz
            tum_urunler.append({
                  'urun_id' : urun.get('id'),
                  'baslik' : urun.get('title'),
                  'kategori' : urun.get('category'),
                  'marka' : urun.get('brand', 'bilinmiyor'), #Marka verisi yoksa "bilinmiyor" yaz
                  'ham_fiyat' : ham_fiyat,
                  'indirim_yuzdesi' : indirim_orani,
                  'net_fiyat' : net_fiyat,
                  'stok' : stok,  
            })
            # 2. VERİ DÜZLEŞTİRME (Flattening): İç İçe Geçmiş Yorumları Koparma
            gelen_yorumlar = urun.get('reviews', [])

            for yorum in gelen_yorumlar:
                tum_yorumlar.append({
                     'urun_id' : urun_id,
                     'kullanici' : yorum.get('reviewerName'),
                     'puan' : yorum.get('rating'),
                     'yorum_metni' : yorum.get('comment')   
                })
        skip += limit
    print(f"\n📊 OPERASYON ÖZETİ:")
    print(f"Toplam Çekilen Ürün: {len(tum_urunler)}")
    print(f"Toplam Cımbızlanan Yorum: {len(tum_yorumlar)}")
    
    # Topladığımız bu iki devasa sepeti fonksiyonun dışına yolluyoruz
    return tum_urunler, tum_yorumlar

# Test etmek için dosyayı çalıştıralım
if __name__ == "__main__":
    verileri_cek_ve_temizle()

