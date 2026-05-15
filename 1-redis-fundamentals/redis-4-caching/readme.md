# Redis Pratik 4 — Cache Mantığı

## Cache Kavramı

- Cache, sık kullanılan verinin hızlı erişim için geçici olarak saklanmasıdır.
- Amaç, her istekte veritabanına gitmek yerine daha hızlı bir katmandan veri sağlamaktır.
- Sistem akışı şu şekilde çalışır:
  Client → API → Cache → (yoksa) Database

---

## Cache Hit / Cache Miss

- Cache hit, istenen verinin cache’te bulunması durumudur ve veri doğrudan hızlı şekilde döner.
- Cache miss, verinin cache’te bulunmaması durumudur ve sistem veritabanına gitmek zorundadır.
- Cache miss durumunda veri veritabanından alınır ve cache’e yazılır.

---

## TTL (Time To Live)

- TTL, cache’te tutulan verinin ne kadar süre yaşayacağını belirler.
- Süresi dolan veri Redis tarafından otomatik olarak silinir.
- Amaç, eski verinin sistemde kalmasını engellemektir.

---

## Cache Invalidation

- Cache invalidation, veri güncellendiğinde cache’in temizlenmesi işlemidir.
- Veritabanı değiştiği halde cache temizlenmezse sistem yanlış veri döner.
- Bu yüzden veri güncelleme sonrası cache silinmelidir.

---

## Cache Aside Pattern

- Uygulama cache’i doğrudan kontrol eder.
- Akış şu şekildedir:
  1. Cache kontrol edilir
  2. Veri varsa direkt döndürülür
  3. Veri yoksa veritabanına gidilir
  4. Veri cache’e yazılır
  5. Kullanıcıya döndürülür

---

## Pratik Uygulamalar

Redis CLI ortamına girilmiştir:

docker exec -it redis-server redis-cli

---

### Cache Miss Durumu

GET user:1

- Veri bulunmadığı için nil sonucu alınır.
- Bu durum cache miss olarak adlandırılır.

---

### Veriyi Cache’e Yazma ve TTL Atama

SET user:1 "ahmet"  
EXPIRE user:1 30  

- Veri cache’e yazılmıştır.
- 30 saniyelik yaşam süresi verilmiştir.

---

### Cache Hit Durumu

GET user:1

- Veri cache’te bulunduğu için hızlı şekilde döner.
- Bu durum cache hit olarak adlandırılır.

---

### TTL Sonrası Veri Silinmesi

GET user:1

- Süre dolduktan sonra veri silinir.
- GET işlemi sonucunda nil döner.

---

### Veri Güncelleme Senaryosu

SET user:1 "mehmet"  
EXPIRE user:1 30  

- Veri güncellenmiş ve tekrar cache’e yazılmıştır.

---

### Cache Invalidation (Manuel Temizleme)

DEL user:1  

GET user:1  

- Veri manuel olarak silinmiştir.
- Cache boş olduğu için nil sonucu dönmüştür.

---

## Ekran Görüntüsü

![Redis Cache](screenshots/redis-4-caching.png)
