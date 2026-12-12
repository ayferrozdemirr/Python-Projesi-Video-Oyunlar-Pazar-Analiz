
# Video Oyunları Pazar Analizi

## Projenin Amacı

Bu projede video oyunlarının satış verileri incelenerek oyun
sektöründeki başarı durumları, popüler oyun türleri, platformlar
ve bölgesel satış farklılıkları analiz edilmiştir.

Ayrıca bir oyun şirketinin hangi oyun türüne yatırım yapabileceğini
belirlemek amacıyla bir yatırım karar sistemi geliştirilmiştir.

## Kullanılan Teknolojiler

- Python
- Pandas
- NumPy

## Proje Bölümleri

### A. Veri İnceleme ve Temizleme

- Veri setinin okunması
- Eksik verilerin incelenmesi
- Tekrarlanan kayıtların temizlenmesi
- Veri tiplerinin düzenlenmesi

### B. Pandas ile Sektör Analizi

- En çok satan oyunlar
- En çok oyun yayınlayan şirketler
- Oyun türlerine göre satışlar
- Bölgesel satış analizleri
- Platform analizleri
- Kullanıcı ve eleştirmen puanları

### C. NumPy ile İstatistiksel Analiz

- Ortalama
- Medyan
- Standart sapma
- Yüzdelik dilim
- Korelasyon
- Satış kategorileri

### D. Yatırım Karar Sistemi

Oyun türleri aşağıdaki ölçütlere göre değerlendirilmiştir:

| Ölçüt | Ağırlık |
|---|---|
| Ortalama satış | %30 |
| Eleştirmen puanı | %20 |
| Başarı yüzdesi | %30 |
| Satış istikrarı | %10 |
| Oyun sayısı | %10 |

Her oyun türüne 0 ile 100 arasında bir yatırım potansiyeli
puanı verilmiştir.


## Projenin Çalıştırılması

Gerekli kütüphaneler:

pip install pandas numpy

Programı çalıştırmak için:

python main.py

## Sonuç

Bu proje ile Python kullanarak veri temizleme, veri analizi,
istatistiksel hesaplama ve karar sistemi geliştirme işlemleri
uygulanmıştır. Geçmiş satış verileri değerlendirilerek oyun
türlerinin yatırım potansiyelleri karşılaştırılmıştır.
