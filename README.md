# deprem-analiz
# Turkiye Deprem Analizi ve Risk Haritasi

Turkiye'de 1999-2023 yillari arasinda yasanan buyuk depremleri analiz eden,
interaktif risk haritasi olusturan ve veri gorsellestirmesi yapan Python projesi.

## Motivasyon

2011 Van depremi 644 can aldi. 2023 Kahramanmaras depremi 50000 can aldi.
Turkiye dunyanin en aktif deprem kusaginda yer aliyor.
Bu proje deprem verilerini analiz ederek risk farkindaligi yaratmayi amacliyor.

## Ozellikler

- 10 buyuk depremin veri analizi (1999-2023)
- Sehirlere gore buyukluk ve can kaybi grafikleri
- Interaktif Turkiye deprem risk haritasi
- Renk kodlu risk sistemi (kirmizi/turuncu/mavi)
- Toplam 68.469 can kaybi analizi

## Sonuclar

En buyuk deprem: 7.8 Kahramanmaras (2023)
En fazla can kaybi: 50.000 Kahramanmaras (2023)
Toplam can kaybi: 68.469 (1999-2023)

Risk seviyeleri:
- KRITIK (7.5+): Kocaeli, Kahramanmaras
- YUKSEK (7.0+): Van, Aegean
- NORMAL (6.0-6.9): Afyon, Bingol, Bodrum, Izmir, Duzce

## Kullanilan Teknolojiler

- Python
- Pandas (veri analizi)
- Matplotlib + Seaborn (gorsellestirme)
- Folium (interaktif harita)

## Nasil Calistirilir

pip install pandas matplotlib seaborn folium
python deprem.py

Ciktilar:
- deprem_grafik.png: Buyukluk ve can kaybi grafikleri
- deprem_haritasi.html: Interaktif risk haritasi (tarayicida ac)

## Gelistirici

Van dogumlu bir yazilim gelistirici olarak bu projeyi hem teknik hem de
kisisel bir sorumluluk hissederek gelistirdim. Van 2011'de 7.2 buyuklugunde
deprem yasadi ve bu veri o gercekligin bir yansimasi.

MIT hedefli proje portfolyosu icin gelistirilmistir.
