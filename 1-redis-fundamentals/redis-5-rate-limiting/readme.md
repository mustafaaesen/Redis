# Redis Pratik 5 — Rate Limiting

## Rate Limiting Nedir

Rate limiting, bir kullanıcının veya istemcinin belirli bir zaman aralığında kaç istek gönderebileceğini sınırlandıran bir mekanizmadır. Amaç, sistemi aşırı yükten korumak, kötü niyetli kullanımın önüne geçmek ve servislerin stabil çalışmasını sağlamaktır.

Gerçek sistemlerde bir kullanıcı çok kısa sürede çok fazla istek gönderirse bu durum:
- Sunucu yükünü artırır
- Veritabanını zorlar
- Diğer kullanıcıların performansını düşürür

Bu yüzden her kullanıcıya belirli bir limit tanımlanır.

---

## Mantık ve Çalışma Prensibi

Rate limiting temel olarak iki bileşene dayanır:

- Sayaç (counter)
- Zaman penceresi (time window)

Her istek geldiğinde:
- Kullanıcıya ait sayaç artırılır
- Sayaç belirlenen limit ile karşılaştırılır
- Limit aşılmışsa istek engellenir

Redis bu sistemde:
- Sayacı tutar (INCR)
- Süreyi yönetir (EXPIRE)

Karar mekanizması (allow / block) ise backend tarafında çalışır.

---

## IP Bazlı Limitleme

Her kullanıcı veya istemci için ayrı bir sayaç tutulur. Bu genellikle IP adresi ile yapılır.

Örnek key yapısı:

rate:127.0.0.1

Bu sayede:
- Her kullanıcı kendi limitine göre değerlendirilir
- Bir kullanıcının yoğunluğu diğerini etkilemez

---

## Zaman Penceresi (Time Window)

Sayaç sonsuza kadar artmaz. Belirli bir süre içinde geçerlidir.

EXPIRE komutu ile bu süre belirlenir:

EXPIRE rate:127.0.0.1 10

Bu, 10 saniyelik bir pencere anlamına gelir. Süre dolduğunda sayaç sıfırlanır.

---

## Basic Rate Limit Algoritması

Temel algoritma şu şekildedir:

count = INCR(key)

if count == 1:
    EXPIRE(key, window)

if count > limit:
    BLOCK
else:
    ALLOW

Bu yapı:
- İlk istekte sayacı başlatır
- Süreyi ayarlar
- Limit aşımını kontrol eder

---

## Pratik Uygulama

Redis CLI kullanılarak rate limiting mantığı simüle edilmiştir.

Öncelikle temiz başlangıç yapılmıştır:

FLUSHALL

Daha sonra aynı IP için birden fazla istek simüle edilmiştir:

INCR rate:127.0.0.1  
INCR rate:127.0.0.1  
INCR rate:127.0.0.1  

Her komut sayacı artırır ve kaç istek atıldığı Redis tarafından tutulur.

Ardından zaman penceresi eklenmiştir:

EXPIRE rate:127.0.0.1 10

Bu işlem ile sayaç 10 saniyelik bir süre için geçerli hale getirilmiştir.

Son olarak sayaç değeri kontrol edilmiştir:

GET rate:127.0.0.1

Elde edilen değer backend tarafında limit ile karşılaştırılarak karar verilir. Örneğin limit 3 ise ve sayaç 4 olmuşsa istek engellenmelidir.

---

## Ekran Görüntüsü

![Redis Rate Limiting](screenshots/redis-5-ratelimiting.png)

---

## Mini Proje ile Deneyimleme

Bu aşamada öğrenilen yapı basit bir API üzerinde uygulanmıştır.

- Bir endpoint oluşturulmuştur
- Her istek geldiğinde Redis üzerinde sayaç artırılmıştır
- İlk istekte süre atanmıştır
- Belirlenen limit aşıldığında kullanıcıya hata döndürülmüştür
- Limit aşılmadığında normal cevap verilmiştir

Bu yapı redis-projects/redis-5-rate-limiter-api klasörü altında yer alan projede uygulamalı olarak deneyimlenmiştir.
