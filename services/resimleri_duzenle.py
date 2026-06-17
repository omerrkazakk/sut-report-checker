# OpenCV ile resmi OCR'ın daha doğru okuyabilmesi için fotoğrafı düzenleyecek kısım.
import os
import cv2

def resim_ekle(resim):
    img = cv2.imread(resim)
    if img is None:
        raise FileNotFoundError(f"Resim bulunamadı: {resim}")

    # Renk karmaşasını azaltmak için resmi griye çeviriyorum.
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # OCR'ın okuyacağı geçici bir resim oluşturuyorum.
    gecici_resim = os.path.join("images", "ocr_resim.jpg")
    cv2.imwrite(gecici_resim, gray)

    return gecici_resim