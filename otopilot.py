import schedule # Kodun içerisine bir adet saat yerleştirir
import time # 
import subprocess # Terminal komutlarını çalıştırmak için 
from datetime import datetime

def isi_baslat():
    su_an = datetime.now().strftime("%Y-%M-%D%H:%M:%S")
    print(f"⏰ Saat {su_an} - Otomatik Pilot devreye girdi!")

    # Kendi yazdığımız yükleyici dosyasını sistemden çağırıyoruz
    try:
        subprocess.run(["python", "veri_yukleyici.py"], check = True)
        print("✅ Veri ambarı başarıyla güncellendi.")
    except subprocess.CalledProcessError as e:
        print(f"❌ Hata oluştu: {e}")

    # ZAMANLAMA AYARLARI
schedule.every().day.at("03.00").do(isi_baslat)
print("🚀 Otomatik Pilot aktif... Programı kapatmadığın sürece çalışmaya devam edecektir.")

while True:
    schedule.run_pending()
    time.sleep(1)