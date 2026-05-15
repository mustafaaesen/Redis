# Redis Rate Limiter API (FastAPI)

Bu proje, redis-fundamentals/redis-5-rate-limiting klasöründe CLI üzerinde yapılan işlemlerin backend tarafına uygulanmış halidir.

## Projenin Mantığı

- Her kullanıcı için Redis’te ayrı bir key oluşturulur  
- Kullanıcı IP’si ile key belirlenir (örnek: rate:127.0.0.1)  
- Her istek geldiğinde sayaç artırılır (INCR mantığı)  
- İlk istekte sayaç için süre atanır (TTL / EXPIRE)  
- Sayaç değeri her istekte backend tarafından kontrol edilir  
- Sayaç belirlenen limitten büyükse istek engellenir  
- Limit aşılmamışsa istek kabul edilir  
- Süre dolduğunda sayaç otomatik silinir  
- Sayaç sıfırlandığı için kullanıcı tekrar istek atabilir  
- Redis sadece sayacı ve süreyi tutar, karar backend tarafından verilir  

## Uygulama Akışı

- Client → API’ye istek gönderir  
- Backend → Redis’te ilgili key’i artırır  
- İlk istek → süre atanır  
- Sayaç değeri alınır  
- Limit kontrol edilir  
- Limit aşılırsa hata döner  
- Limit aşılmazsa normal response döner  

## Ekran Görüntüleri

Başarılı istek:

![Normal Request](screenshots/normal-request.png)

Limit aşımı:

![Too Many Request](screenshots/too-many-request.png)
