import sqlite3
import pandas as pd
import streamlit as st

# ==========================================
# SAYFA AYARLARI
# ==========================================
st.set_page_config(page_title="E-Ticaret Veri Ambarı", layout="wide")
st.title("🛒 Global E-Ticaret Canlı Analiz Paneli")
st.markdown("Bu panel, arka planda çalışan Veri Boru Hattı (Pipeline) tarafından beslenmektedir.")

# Veritabanına Bağlanma Fonksiyonu
def veri_getir(sorgu):
    baglanti = sqlite3.connect("veri/eticaret_ambari.db")
    df = pd.read_sql(sorgu, baglanti)
    baglanti.close()
    return df

# ==========================================
# KPI (ÖZET GÖSTERGELER) BÖLÜMÜ
# ==========================================
# Temel istatistikleri çekiyoruz
kpi_sorgusu = "SELECT COUNT(*) as toplam_urun, AVG(net_fiyat) as ort_fiyat, SUM(stok) as toplam_stok FROM urunler"
kpi_verisi = veri_getir(kpi_sorgusu)

col1, col2, col3 = st.columns(3)
col1.metric("📦 Toplam Ürün Çeşidi", kpi_verisi['toplam_urun'][0])
col2.metric("💰 Ortalama Sepet Tutarı", f"${kpi_verisi['ort_fiyat'][0]:.2f}")
col3.metric("🏭 Depodaki Toplam Ürün", kpi_verisi['toplam_stok'][0])

st.divider() # Araya şık bir çizgi çekelim

# ==========================================
# GÖRSELLEŞTİRME 1: KATEGORİLERE GÖRE STOK
# ==========================================
st.subheader("📊 Kategorilere Göre Stok Dağılımı")
kategori_sorgusu = "SELECT kategori, SUM(stok) as toplam_stok FROM urunler GROUP BY kategori ORDER BY toplam_stok DESC"
df_kategori = veri_getir(kategori_sorgusu)

# Streamlit'in kendi bar grafiğini kullanıyoruz
st.bar_chart(df_kategori.set_index('kategori'))


# ==========================================
# GÖRSELLEŞTİRME 2: SQL İLE İKİ TABLOYU BİRLEŞTİRME (JOIN)
# ==========================================
# İşte İlişkisel Veritabanının (Foreign Key) Gücü! 
# Ürünler ve Yorumlar tablosunu 'urun_id' üzerinden birleştirip EN YÜKSEK PUANLI ürünleri buluyoruz.
st.subheader("⭐ Müşterilerden En Yüksek Puanı Alan Top 10 Ürün")
yildiz_sorgusu = """
    SELECT u.baslik, u.kategori, AVG(y.puan) as ortalama_puan, COUNT(y.yorum_id) as yorum_sayisi
    FROM urunler u
    JOIN yorumlar y ON u.urun_id = y.urun_id
    GROUP BY u.urun_id
    ORDER BY ortalama_puan DESC, yorum_sayisi DESC
    LIMIT 10
"""
df_yildiz = veri_getir(yildiz_sorgusu)
st.dataframe(df_yildiz, width='stretch')

# ==========================================
# GÖRSELLEŞTİRME 3: En Fazla Yorum Alan Markalar
# ==========================================

st.subheader("💬 En Fazla Yorum Alan 10 Marka (Marka Sadakati)")
yorum_marka_sorgusu = """
        SELECT marka, COUNT(*) AS yorum_sayisi
        FROM urunler
        GROUP BY marka
        ORDER BY yorum_sayisi DESC
        LIMIT 10
"""

df_yorum_marka = veri_getir(yorum_marka_sorgusu)
st.bar_chart(df_yorum_marka.set_index('marka'))


# ==========================================
# GÖRSELLEŞTİRME 4: Fırsat Ürünleri
# ==========================================

st.subheader("🎉 Kaçırılmayacak Fırsatlar: Yüksek İndirimli ve Yüksek Puanlı Ürünler")
firsat_urunler_sorgusu = """
    SELECT 
        u.baslik,
        u.net_fiyat,
        u.indirim_yuzdesi, 
        AVG(y.puan) AS ortalama_puan
    FROM urunler u
    JOIN yorumlar y ON u.urun_id = y.urun_id
    WHERE u.indirim_yuzdesi > 15
    GROUP BY u.urun_id, u.baslik, u.net_fiyat, u.indirim_yuzdesi
    HAVING ortalama_puan >= 4.0
    ORDER BY u.indirim_yuzdesi DESC
    LIMIT 5
"""

df_firsat = veri_getir(firsat_urunler_sorgusu)
st.dataframe(df_firsat, width='stretch')
