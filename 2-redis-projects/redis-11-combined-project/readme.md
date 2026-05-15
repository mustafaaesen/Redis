# Redis Combined — Tüm Redis Özelliklerinin Kullanıldığı Mini Proje

## Proje Tanımı

Bu mini proje, Redis’in farklı kullanım alanlarının tek bir sistem içerisinde birleştirilerek gerçek bir backend senaryosunda nasıl kullanıldığını göstermek amacıyla geliştirilmiştir. Amaç, Redis’in yalnızca tek bir amaç için değil; cache, rate limiting ve queue gibi farklı ihtiyaçlar için aynı anda nasıl kullanılabildiğini pratik olarak deneyimlemektir.

Bu çalışma ile Redis’in bir veri yapısı deposu olmanın ötesinde sistem tasarımında aktif rol oynayan bir bileşen olduğu görülmektedir.

---

## Senaryo

Proje basit bir kullanıcı kayıt sistemi üzerinden ilerler.

Kullanıcı register isteği attığında sistem arka planda şu işlemleri gerçekleştirir:

- Aynı kullanıcıdan gelen istekler rate limit ile kontrol edilir  
- Kullanıcı bilgisi geçici bir veritabanına kaydedilir  
- Kullanıcı listesi cache’lenmişse geçersiz hale getirilir  
- Arka planda işlenmek üzere queue sistemine bir job eklenir  

Bu sayede tek bir endpoint üzerinden birden fazla Redis kullanım senaryosu aynı anda çalıştırılmış olur.

---

## Kullanılan Redis Yapıları ve Amaçları

### Rate Limiting

Her kullanıcı için belirli bir zaman aralığında maksimum istek sayısı belirlenmiştir. Redis üzerinde tutulan sayaç ile bu kontrol sağlanır. Limit aşımı durumunda istek reddedilir.

### Cache Sistemi

Kullanıcı listesi endpoint’inde cache mekanizması kullanılmıştır. İlk istekte veri oluşturulur ve Redis’e yazılır. Sonraki isteklerde doğrudan Redis üzerinden hızlı şekilde döndürülür.

Yeni kullanıcı eklendiğinde cache temizlenerek veri tutarlılığı sağlanır.

### Queue Sistemi

Kullanıcı kayıt işlemi sonrası yapılacak işlemler (örneğin email gönderimi) doğrudan yapılmak yerine Redis list yapısına job olarak eklenir.

Worker süreci bu job’ları sırayla alarak işler. Bu yapı sistemin asenkron çalışmasını sağlar.

---

## Sistem Akışı

İstek alındığında:

- Rate limit kontrol edilir  
- Kullanıcı oluşturulur  
- Cache temizlenir  
- Queue’ya job eklenir  

Arka planda çalışan worker:

- Queue’dan job çeker  
- İşlemi gerçekleştirir  
- Sonucu terminalde gösterir  

---

## Deneme Adımları

### Worker Başlatma

python worker.py

### API Başlatma

uvicorn main:app --reload

### Register İsteği

curl -X POST "http://127.0.0.1:8000/register?username=esen"

### Rate Limit Testi

Aynı isteği kısa sürede tekrar gönderildiğinde limit aşılarak hata alınır.

### Cache Testi

curl http://127.0.0.1:8000/users  
curl http://127.0.0.1:8000/users  

İlk istek cache miss (yavaş), ikinci istek cache hit (hızlı) olarak gözlemlenir.

---

## Kullanılan Komutlar

python worker.py  
uvicorn main:app --reload  
curl -X POST "http://127.0.0.1:8000/register?username=esen"  
curl http://127.0.0.1:8000/users  

---

## Çıktılar

### Curl İstekleri

![Curl Output](screenshots/redis-11-curl.png)

### Worker Çıktısı

![Worker Output](screenshots/redis-11-worker.png)

### Main (API) Çıktısı

![Main Output](screenshots/redis-11-main.png)

---

