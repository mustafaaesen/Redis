# Redis Session API (FastAPI)

Bu proje, redis-fundamentals/redis-6-session klasöründe anlatılan session management teorisinin pratik mini proje olarak uygulanmış halidir.

## Amaç

Bu projenin amacı, stateless çalışan HTTP yapısında kullanıcıyı tanıyabilmek için session mantığını Redis kullanarak kurmaktır. Kullanıcının login olduktan sonra sistem tarafından tanınması ve belirli bir süre boyunca yetkili işlemler yapabilmesi hedeflenmiştir.

## Senaryo

- Kullanıcı sisteme giriş yapar  
- Sunucu kullanıcıya özel bir session_id üretir  
- Bu session Redis üzerinde saklanır  
- Kullanıcı sonraki isteklerde bu session_id ile kendini tanıtır  
- Sistem, session geçerliyse isteği kabul eder  
- Session süresi dolmuşsa veya yoksa erişimi engeller  

## Mantık

- Her kullanıcı için benzersiz bir session_id üretilir  
- Redis üzerinde bu session_id bir key olarak tutulur  
- Value kısmında kullanıcı bilgisi saklanır  
- Session oluşturulduğunda belirli bir süre (TTL) atanır  
- Bu süre dolduğunda session otomatik olarak silinir  
- Kullanıcı her istekte session_id gönderir  
- Backend Redis üzerinden bu session’ı kontrol eder  
- Session varsa kullanıcı geçerli kabul edilir  
- Session yoksa kullanıcı sistem dışı kabul edilir  

## Neden Redis Kullanıldı

- In-memory çalıştığı için çok hızlıdır  
- TTL desteği sayesinde session süresi otomatik yönetilir  
- Basit key-value yapısı session yönetimi için uygundur  
- Veritabanına yük bindirmeden kullanıcı kontrolü yapılabilir  

## Uygulama Akışı

- Login isteği alındığında kullanıcıya session_id atanır  
- Bu session Redis’e yazılır ve süre verilir  
- Kullanıcı protected endpoint’e erişmek istediğinde session_id gönderir  
- Backend bu session’ı Redis’te kontrol eder  
- Geçerliyse erişime izin verilir  
- Geçersizse veya süresi dolmuşsa erişim reddedilir  

## Sonuç

Bu proje ile session yönetiminin Redis kullanılarak nasıl gerçekleştirildiği, login sonrası kullanıcı takibinin nasıl yapıldığı ve TTL ile otomatik oturum sonlandırma mantığı gerçek bir backend senaryosu üzerinden uygulanmıştır.

## Ekran Görüntüsü

![Redis Session Project](screenshots/redis-6-session-project.png)
