# 1. Hafta — Araştırma Başlangıcı

**Tarih:** 2 Aralık 2026

## Tamamlanan Çalışmalar

- Araştırmanın amacı, kapsamı ve haftalık çalışma takvimi değerlendirildi.
- Kodların, araştırma notlarının ve deney sonuçlarının takibi için GitHub deposu oluşturuldu.
- Araştırma problemi, başlangıç kapsamı ve planlanan değerlendirme yaklaşımı README dosyasında açıklandı.
- Python sanal ortamı oluşturuldu; RDFLib, pySHACL ve OWL-RL
  kütüphaneleri kuruldu. Paket sürümleri requirements.txt dosyasına kaydedildi.
- Küçük bir üniversite örneği için RDF verisi, ontoloji ve SHACL şekli hazırlandı.
- OWL RL kapanışı üzerinde SHACL doğrulaması çalıştırıldı ve maksimum
  kayıt sayısı ihlali tespit edildi.
- İki farklı tek-silme onarımı uygulandı ve sorgu cevaplarına etkileri karşılaştırıldı.
- Çalışan örnek ve kurulum bağımlılıkları GitHub deposuna aktarıldı.

## Problem Üzerine İlk Değerlendirme

Minimum değişiklikle yapılan bir onarım, güvenilir çıkarımların ve öncelikli sorgu cevaplarının korunmasını garanti etmeyebilir.

Bu durum, bir öğrencinin iki ders kaydından birinin silinmesini gerektiren örnek üzerinden ele alındı. Her iki seçenek de aynı sayıda değişiklikle kısıt ihlalini giderirken, korunan sorgu cevapları bakımından farklı sonuçlar oluşturabilmektedir.

Bu örnek, onarım seçeneklerinin değişiklik sayısının yanında anlamsal etkileri açısından da değerlendirilmesi gerektiğini göstermektedir. Ancak yöntemin genel başarısı için karşılaştırmalı deneyler gereklidir.

## Açık Araştırma Noktaları

- Mevcut yöntemlerin onarım tercihlerini ve çıkarımların korunmasını nasıl ele aldığının incelenmesi.
- Önerilecek yöntemin literatürdeki çalışmalardan farkının belirlenmesi.
- Güvenilir bilgi kümesinin ve öncelikli sorgu cevaplarının hangi ölçütlerle tanımlanacağının netleştirilmesi.

## Sonraki Çalışmalar

- Başlangıç kaynaklarının tam metin üzerinden incelenmesi ve literatür matrisinin hazırlanması.
- Geliştirme ortamının kurulması ve araçların desteklediği kapsamın kontrol edilmesi.
- Küçük bir RDF grafı üzerinde SHACL doğrulamasının gerçekleştirilmesi.
- Alternatif onarımların çıkarımlar ve sorgu cevapları üzerindeki etkilerinin karşılaştırılması.

## Küçük Örnekten Elde Edilen Bulgular

Başlangıç grafında Ali'nin iki ders kaydı bulunmaktadır. SHACL şekli,
Ali'nin tam olarak bir ders kaydına sahip olmasını gerektirmektedir.
Doğrulama sonucunda sh:maxCount ihlali tespit edilmiştir.

Ders 1 kaydının silinmesiyle SHACL uyumu sağlanmış, ancak Ali'nin
araştırma dersine kayıtlı olduğunu döndüren sorgu cevabı kaybolmuştur.
Ders 2 kaydının silinmesi de SHACL uyumunu sağlamıştır.Bu onarımda Ali'nin araştırma dersi sorgusundaki cevabı korunmuştur.

Bu örnek, onarım seçeneklerinin değişiklik sayısına ek olarak sorgu
cevapları üzerindeki etkileri bakımından değerlendirilmesine temel
oluşturmaktadır. Henüz otomatik onarım seçimi, güvenilir çıkarım koruma
ölçümü veya genel başarı değerlendirmesi yapılmamıştır.
## 3 Aralık 2026 — ASP Aracı Kurulum Çalışmaları

- Java 21 ve Maven kuruldu; sürüm kontrolleri yapıldı.
- SHACL onarım aracının kaynak kodu ve ihtiyaç duyduğu özel RDF4J dalı indirildi.
- Windows ortamında karşılaşılan test hataları incelendi. Açık kalan
  kaynakların kapatılması ve test kaynak yollarının düzeltilmesi için
  yerel değişiklikler yapıldı.
- Türkçe yerel ayarından kaynaklanan test hatası için Java,
  İngilizce yerel ayarıyla çalıştırıldı.
- RDF4J'nin SHACL modülü ve bağımlılıkları başarıyla derlendi.

SHACL onarım aracının derlenmesi, clingo kurulumu ve araçla küçük
örneğin çalıştırılması sonraki çalışmaya bırakıldı.

### Kullanılan Kaynak Kod Sürümleri

- shacl-repairs: e5b1cfa497a6d216fd5240d4c201b30776d2ecae
- RDF4J, shacl-repairs dalı: e4586affece3388cc047b6a7cb033b0b59746d79

RDF4J üzerinde yapılan yerel değişiklikler henüz yama dosyası olarak
araştırma deposuna eklenmemiştir.