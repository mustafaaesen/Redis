# Redis Pratik 6 — Session Management

## Session Nedir

Session, bir kullanıcının sistemdeki durumunu (state) tutmak için kullanılan bir mekanizmadır. HTTP protokolü stateless olduğu için her istek birbirinden bağımsızdır ve sunucu kullanıcıyı otomatik olarak hatırlamaz. Session yapısı bu problemi çözer.

Kullanıcı sisteme giriş yaptığında, sunucu o kullanıcıya özel bir kimlik oluşturur ve bu kimlik üzerinden kullanıcıyı tanımaya devam eder.

---

## Session ID Nedir

Session ID, kullanıcıyı temsil eden benzersiz bir anahtardır.

- Kullanıcı login olur
- Sunucu bir session_id üretir
- Bu session_id kullanıcıya verilir
- Kullanıcı sonraki isteklerde bu ID’yi gönderir

Bu sayede sunucu, gelen isteğin hangi kullanıcıya ait olduğunu anlar.

---

## Redis’te Session Saklama

Session verisi Redis’te key-value mantığı ile tutulur.

Örnek yapı:

session:abc123 → user:1

Burada:
- session:abc123 → session ID
- user:1 → kullanıcı bilgisi

Bu yapı sayesinde:
- Kullanıcı hızlı şekilde tanınır
- Veritabanına gitmeden bilgi alınır

Redis’in in-memory çalışması bu işlemi çok hızlı hale getirir.

---

## TTL ile Session Expire

Session’lar sonsuza kadar tutulmaz. Güvenlik ve performans için belirli bir süre sonra silinmeleri gerekir.

Redis’te bu işlem TTL (Time To Live) ile yapılır.

- Session oluşturulur
- EXPIRE ile süre atanır
- Süre dolunca session otomatik silinir

Bu durum gerçek sistemlerde “kullanıcı oturumunun sona ermesi” anlamına gelir.

---

## Mantık ve Çalışma Prensibi

- Kullanıcı login olur
- Sunucu session_id üretir
- Redis’e session kaydı yazılır
- Session’a süre atanır
- Kullanıcı her istekte session_id gönderir
- Backend Redis’ten kontrol eder
- Session varsa kullanıcı geçerli kabul edilir
- Session yoksa kullanıcı sistemden düşmüş kabul edilir

---

## Pratik Uygulama

Redis CLI kullanılarak session mantığı simüle edilmiştir.

Öncelikle temiz başlangıç yapılmıştır:

FLUSHALL

Session oluşturulmuştur:

SET session:abc123 user:1

Bu işlem ile bir kullanıcıya ait session kaydı oluşturulmuştur.

Session için süre atanmıştır:

EXPIRE session:abc123 20

Bu işlem ile session’ın 20 saniye boyunca geçerli olması sağlanmıştır.

Session kontrol edilmiştir:

GET session:abc123

Başlangıçta kullanıcı bilgisi döner. Belirli bir süre beklendikten sonra tekrar kontrol edildiğinde:

GET session:abc123

Session’ın silindiği ve değer dönmediği görülür. Bu durum TTL mekanizmasının çalıştığını gösterir.

---

## Ekran Görüntüsü

![Redis Session](screenshots/redis-6-session.png)

---

## Mini Proje ile Deneyimleme

Bu yapının gerçek kullanım senaryosu redis-project/redis-6-session klasörü altında geliştirilmiştir.

Bu projede:
- Kullanıcı login işlemi yapılmıştır
- Session ID oluşturulmuştur
- Session Redis’te saklanmıştır
- Session kontrolü ile korumalı endpoint oluşturulmuştur

Bu sayede session yönetimi backend ile birlikte gerçek bir senaryo üzerinden uygulanmıştır.
