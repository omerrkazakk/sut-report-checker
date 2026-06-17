# SUT Rapor Analizi (SUT Report Checker)

Bu proje, tıbbi raporların fotoğraflarını veya taranmış görüntülerini OCR (Optik Karakter Tanıma) teknolojisi ile okuyarak, Sağlık Uygulama Tebliği (SUT) kurallarına göre ilaçların ödenip ödenemeyeceğini otomatik olarak analiz eden bir Python uygulamasıdır.

Uygulama, rapordaki metni analiz eder; hasta adını, rapor tarihini, rapor branşını ve yazılan ilaçları tespit ederek SUT kuralları JSON dosyasıyla eşleştirir ve geri ödeme kararını ekrana yazdırır.

## Proje Yapısı

Projeye ait dosya ve klasör hiyerarşisi aşağıdaki gibidir:


sut-report-checker/
├── images/                   # Analiz edilecek rapor görüntülerinin konulduğu klasör
│   ├── Image 1.jpeg
│   ├── Image 2.jpeg
│   └── Image 3.jpeg
├── kurallar/                 # SUT kural setlerini barındıran veri klasörü
│   └── sut_kurallari.json
├── services/                 # Ana işlemleri yapan servis modülleri
│   ├── goruntu_okuma.py      # EasyOCR ile metin çıkarma işlemleri
│   ├── parser.py             # OCR metnini temizleme ve veri çekme işlemleri
│   ├── resimleri_duzenle.py  # OpenCV ile okuma öncesi resmi siyah-beyaz yapma
│   └── sut_servis.py         # Çıkan veriyi SUT kuralları ile karşılaştırma
├── main.py                   # Uygulamayı başlatan ve menüyü yöneten ana dosya
└── README.md                 # Proje dokümantasyonu

Gerekli kütüphaneleri kurmak için terminalinizde aşağıdaki komutu çalıştırın:

## pip install easyocr opencv-python

## python main.py