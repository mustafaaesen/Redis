# Redis Pratik 9 — Persistence (Kalıcılık)

## Persistence Nedir

Redis normalde veriyi RAM üzerinde tutan bir sistemdir. RAM geçici olduğu için Redis kapandığında veya restart olduğunda veri kaybolur. Persistence, Redis’teki verinin disk üzerine yazılarak kalıcı hale getirilmesini sağlar.

Amaç:
- Veri kaybını önlemek
- Sistem restart olsa bile veriyi geri yükleyebilmek

---

## Persistence Türleri

### RDB (Redis Database Snapshot)

Tanım:
Belirli aralıklarla Redis’teki verinin anlık görüntüsünün (snapshot) alınarak tek bir dosya halinde diske yazılmasıdır.

Mantık:
- Belirli zaman aralıklarında çalışır
- RAM’deki verinin kopyasını alır
- dump.rdb dosyasına yazar

Özellikler:
- Hızlıdır
- Disk kullanımı düşüktür
- Son snapshot’tan sonra oluşan veri kaybolabilir

---

### AOF (Append Only File)

Tanım:
Redis’e gelen her write komutunun (SET, INCR vb.) bir log dosyasına yazılmasıdır.

Mantık:
- Her işlem sırayla dosyaya eklenir
- Redis restart olduğunda bu komutlar tekrar çalıştırılarak veri geri oluşturulur

Özellikler:
- Veri kaybı çok azdır
- Daha güvenlidir
- Disk kullanımı fazladır

---

## RDB vs AOF

- RDB → veri snapshot alır
- AOF → yapılan işlemleri kaydeder

Bu çalışmada:
- AOF kapalı (appendonly no)
- RDB aktif durumda

---

## Yapılan Pratik (CLI)

Bu pratikte Redis’in restart sonrası veri tutup tutmadığı test edilmiştir.

---

### 1. Veri yazma

Redis CLI açıldı ve veri yazıldı:

SET test "esen"

Ardından veri kontrol edildi:

GET test

Beklenen çıktı:
"esen"

![Veri yazma](screenshots/redis-9-persistence-1.png)

---

### 2. Redis servisini durdurma ve başlatma

Terminal üzerinden Redis servisi kapatıldı ve tekrar başlatıldı:

sudo systemctl stop redis  
sudo systemctl start redis  

Bu işlem Redis’in restart edilmesini simüle eder.

![Redis restart](screenshots/redis-9-persistence-2.png)

---

### 3. Veriyi tekrar kontrol etme

Redis tekrar açıldıktan sonra:

GET test

çıktısı tekrar kontrol edildi.

Beklenen çıktı:
"esen"

![Veri kontrol](screenshots/redis-9-persistence-3.png)

---


## Not

Bu aşamada persistence mekanizması teorik olarak öğrenilmiş ve CLI üzerinden test edilmiştir. Daha ileri kullanım senaryolarında (queue, session, production sistemler) persistence seçimi kritik hale gelir.
