import os
import warnings
warnings.filterwarnings("ignore", category=UserWarning)

# DÜZELTME: Ters bağlanan import yolları senin dosya isimlerine göre düzeltildi
from services.parser import sut_analizi
from services.goruntu_okuma import ocr_calistirma, metin_okuma
from services.resimleri_duzenle import resim_ekle
from services.sut_servis import sut_kurallarini_oku, sut_sonucu

def tekli_rapor_sureci(resim_yolu, reader, sut_kurallari):

    if not os.path.exists(resim_yolu):
        print(f"Belirtilen dosya bulunamadı: {resim_yolu}")
        return

    gecici_dosya = None
    try:
         #Siyah-beyaz işlenmiş görüntüyü oluşturulur
        gecici_dosya = resim_ekle(resim_yolu)
        
        #EasyOCR bu dosya üzerinden okuma yapar
        ham_metin = metin_okuma(reader, gecici_dosya)
        
    
        analiz = sut_analizi(ham_metin, sut_kurallari)
        karar = sut_sonucu(analiz, sut_kurallari)
        
        #Rapor arayüzü 

        print("="*50)
        print(f"Rapor Dosyası : {os.path.basename(resim_yolu)}")
        print(f"Rapor Tarihi  : {analiz['tarih']}")
        print(f"Tespit Edilen : {', '.join(analiz['ilaclar']) if analiz['ilaclar'] else 'Bulunamadı'}")
        print(f"Rapor Branşı  : {analiz['brans']}")
        print(f"SUT KARARI    : {karar}")
        print("="*50)

        
    except Exception as e:
        print(f"Rapor işlenirken bir sorun çıktı: {e}")
    #Oluşturulan geçici dosyayı silen kısım
    finally:
       
        if gecici_dosya and os.path.exists(gecici_dosya):
            try:
                os.remove(gecici_dosya)
            except Exception:
                pass

def main():
    reader = ocr_calistirma()
    sut_kurallari = sut_kurallarini_oku()
    
    while True:
        print("="*50)
        print("---- SUT RAPOR ANALİZİ ----")
        print("1- Tek rapor analiz et")
        print("2- Tüm raporları analiz et")
        print("3- Çıkış")
        secim = input("Lütfen yapmak istediğiniz işlemi seçin (1-3): ")
        print("="*50)

        if secim == "1":
            print("\n--- TEKLİ RAPOR ANALİZİ ---")
            dosya_yolu = input("Lütfen analiz edilecek dosya yolunu girin (Örn: images/image1.jpeg): ")
            print("Okunuyor...")
            
           
            tekli_rapor_sureci(dosya_yolu, reader, sut_kurallari)
            print("\n Tekli analiz tamamlandı.\n")
            
        elif secim == "2":
            resim_klasoru = "images"
            if not os.path.exists(resim_klasoru):
                print(f" '{resim_klasoru}' klasörü bulunamadı!\n")
                continue
                
            resimler = [f for f in os.listdir(resim_klasoru) if f.lower().endswith(('.png', '.jpg', '.jpeg')) and not f.startswith("ocr_resim")]
            if not resimler:
                print(" Klasörde analiz edilecek döküman bulunamadı!\n")
                continue
                
            print(f"\n {len(resimler)} adet döküman toplu olarak analiz ediliyor...")
            
            for resim in resimler:
                print("\nOkunuyor...")
                tam_yol = os.path.join(resim_klasoru, resim)
            
                tekli_rapor_sureci(tam_yol, reader, sut_kurallari)
                
            print("\n Tüm klasör analizi başarıyla tamamlandı.\n")
            
        elif secim == "3":
            print("Çıkış yapılıyor....")
            break
        else:
            print("Geçersiz seçim yaptınız! Lütfen 1,2 veya 3 yazın.\n")

if __name__ == "__main__":
    main()