import re

def karakter_duzenleyici(metin):
# Metinde oluşabilecek Türkçe karakter sorunları ve sık yapılan OCR harf hatalarını temizledim
    if not metin:
        return ""
    metin = metin.upper()
    metin = metin.replace('1', 'I').replace('İ', 'I').replace('ı', 'I').replace('0', 'O')
    metin = metin.replace('Ş', 'S').replace('Ç', 'C').replace('Ğ', 'G').replace('Ü', 'U').replace('Ö', 'O')
    return metin

def sut_analizi(rapor_metni, sut_kurallari):
    
    yeni_metin = karakter_duzenleyici(rapor_metni)
    duz_metin = yeni_metin.replace(" ", "")
    

    #İlaç Tespiti
    bulunan_ilaclar = []
    
  #Bu döngüde ilaçları uzunluğuna göre sıraladım 
  #Aynı ilaç adının uzun hali veya kısa hali varsa karışıp yanlış veri çıkarmasın

    ilac_karakter_uzunlugu = sorted(sut_kurallari.keys(), key=len, reverse=True)
    
    for ilac_kurali in ilac_karakter_uzunlugu:
        temiz_kural_ilaci = karakter_duzenleyici(ilac_kurali)
        duz_kural_ilaci = temiz_kural_ilaci.replace(" ", "")
        
        # DÜZELTME: Unuttuğun ilaç ekleme kontrolünü senin o en sade tarzınla buraya ekledim
        if duz_kural_ilaci in duz_metin:
            bulunan_ilaclar.append(ilac_kurali)
       

    #Tarih Tespiti
    tarihler = re.findall(r"\b\d{2}[/\.]\d{2}[/\.]\d{4}\b", rapor_metni)
    rapor_tarihi = "Bulunamadı"
    
    if tarihler:
        #Mantıklı tarih filtrelemesi yapan kısım 
        gecerli_tarihler = [t for t in tarihler if any(f"202{x}" in t or f"201{x}" in t for x in range(10)) and not t.startswith("00")]
        
        if "RAPOR TAR" in yeni_metin:
            parcalar = rapor_metni.upper().split("RAPOR TAR")
            if len(parcalar) > 1:
                sonraki_kisim = parcalar[1]
                kesilen_tarihler = re.findall(r"\b\d{2}[/\.]\d{2}[/\.]\d{4}\b", sonraki_kisim)
                if kesilen_tarihler and kesilen_tarihler[0] in gecerli_tarihler:
                    rapor_tarihi = kesilen_tarihler[0]
                    
        if rapor_tarihi == "Bulunamadı" and gecerli_tarihler:
            rapor_tarihi = gecerli_tarihler[0]


    #Branş Tespiti Yapan Kısım
    rapor_bransi = "Bilinmeyen Branş"
    if "ENFEK" in duz_metin or "MIKROB" in duz_metin:
        rapor_bransi = "ENFEKSIYON HASTALIKLARI VE KLINIK MIKROBIYOLOJI"
    elif "KALP" in duz_metin or "DAMAR" in duz_metin or "CERRAH" in duz_metin:
        rapor_bransi = "KALP VE DAMAR CERRAHISI"
    elif "REHAB" in duz_metin or "FIZIKSEL" in duz_metin:
        rapor_bransi = "FIZIKSEL TIP VE REHABILITASYON"
    elif "ICHAST" in duz_metin or "HASTALIKLARI" in duz_metin or "DIAB" in duz_metin:
        rapor_bransi = "IC HASTALIKLARI"
    
    if rapor_bransi == "Bilinmeyen Branş":
        for ilac in bulunan_ilaclar:
            gerekli_grup = sut_kurallari.get(ilac)
            if gerekli_grup:
                rapor_bransi = gerekli_grup
                break

    
    # Hasta Adı Tespiti
    # Ocr'ın rapordaki gereksiz kısımları isim olarak algılamaması için filtreleme yaptım
    hasta_adi = "Bulunamadı"
    kara_liste = [
        "SOSYAL", "GUVENLIK", "KURUMU", "BAKANLIGI", "SAGLIK", "HASTANESI", 
        "RAPORU", "TEBLIGI", "MUDURLUGU", "UZMANI", "BAŞKANLIĞI", "DOKTOR", 
        "ADI", "SOYADI", "HASTA", "KIMLIK", "BILGILERI", "BILGTLERI", "TC", "NO", "TAR", 
        "KURULU", "KURUL", "ELES", "YASAL", "KARAR", "ONAY", "T.C.", "SAĞLIK",
        "CINSIYETI", "CINSIYET"
    ]
    
  
    temiz_metin = yeni_metin.replace('|', ' ').replace('/', ' ').replace('-', ' ').replace('_', ' ').replace(':', ' ')
    duzgun_kelimeler = temiz_metin.split()
    
    for i in range(len(duzgun_kelimeler)):
        kelime = duzgun_kelimeler[i]
        
        # Hasta isimlerini kelime filtreleyerek alan kısım
        if kelime in ["ADI", "SOYADI", "HASTA", "SOYAD", "AD"]:
            hasta_bilgi = duzgun_kelimeler[i+1 : i+6] 
            temiz_isim_kelimeleri = []
            
            for rapor_bilgi in hasta_bilgi:
                if rapor_bilgi in kara_liste or any(k in rapor_bilgi for k in ["BRAN", "RAPOR", "TAR", "HASTA", "BILGI"]):
                    continue
                
                if 1 < len(rapor_bilgi) <= 12:
                    temiz_isim_kelimeleri.append(rapor_bilgi)
                    
            if temiz_isim_kelimeleri:
                hasta_adi = " ".join(temiz_isim_kelimeleri[:2])
                break
                
    return {
        "hasta_adi": hasta_adi,
        "ilaclar": bulunan_ilaclar,
        "tarih": rapor_tarihi,
        "brans": rapor_bransi
    }