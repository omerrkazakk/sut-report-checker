import os
import json

def sut_kurallarini_oku():
    # Projenin ana klasörünü bul
    proje_klasoru = os.path.dirname(os.path.dirname(__file__))

    # JSON dosyasının yolu
    sut_yolu = os.path.join(proje_klasoru, "kurallar", "sut_kurallari.json")

    with open(sut_yolu, "r", encoding="utf-8") as f:
        return json.load(f)

def sut_sonucu(analiz_sonucu, sut_kurallari):
    # Raporda ilaç kısmı okunmazsa
    if not analiz_sonucu["ilaclar"]:
        return "ÖDENEMEZ (Gerekçe: İlaç Bulunamadı)"

    # Raporda branş kısmı okunmazsa
    if analiz_sonucu["brans"] == "Bilinmeyen Branş":
        return "ÖDENEMEZ (Gerekçe: Rapor Branşı Bulunamadı)"

    # SUT kontrolü
    for ilac in analiz_sonucu["ilaclar"]:
        gerekli_brans = sut_kurallari.get(ilac)
        if gerekli_brans == analiz_sonucu["brans"]:
            return "ÖDENEBİLİR"

    return "ÖDENEMEZ (Gerekçe: Branş Yetkisi Yetersiz)"