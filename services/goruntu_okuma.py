#Güçlü ve Türkçe dil desteği olan EasyOCR kütüphanesini kullanıyorum.
import easyocr

#Resmin daha hızlı okunması için GPU'da çalıştırıyorum.

def ocr_calistirma():
    return easyocr.Reader(['tr', 'en'], gpu=False)

#Resmi okuyoruz ve düz veri olarak tutuyorum.

def metin_okuma(reader, kisa_süreli_resim):
    sonuc = reader.readtext(kisa_süreli_resim, detail=0)
    return " ".join(sonuc)