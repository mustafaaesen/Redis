# FastAPI + PostgreSQL + Redis + Kubernetes

Bu proje, daha önce FastAPI ile geliştirilen, Docker ile containerize edilen ve Kubernetes üzerinde orkestre edilen User Management API üzerine Redis teknolojisinin eklenmiş halidir.

## Kapsam

- FastAPI ile geliştirilen kullanıcı yönetimi API’si
- PostgreSQL ile veri yönetimi
- Docker ile containerize edilmiş yapı
- Kubernetes üzerinde Deployment ve StatefulSet kullanılarak orkestrasyon
- Redis ile cache katmanının eklenmesi

## Yapılanlar

- Mevcut FastAPI User Management API üzerine Redis entegrasyonu yapıldı
- Redis Kubernetes içerisinde ayrı bir servis olarak konumlandırıldı
- Uygulama içerisinde `redis_service` katmanı oluşturuldu
- Kullanıcı listeleme endpoint’ine cache mekanizması eklendi
- Cache kontrolü (hit / miss) service katmanında yönetildi
- Veriler Redis’e JSON formatında yazılacak şekilde düzenlendi

## Süreçte Karşılaşılan Problemler

- Kubernetes ortamında Redis’e `localhost` ile bağlanılamadı  
  → çözüm: service adı (`redis-service`) kullanıldı

- SQLAlchemy objeleri doğrudan Redis’e yazılamadı  
  → çözüm: JSON serialize işlemi eklendi

- Cache kontrolünde None durumunda hata alındı  
  → çözüm: kontrol mekanizması eklendi

- PostgreSQL tablolarının eksik olması nedeniyle API hatası alındı  
  → çözüm: gerekli tablolar oluşturuldu (`users`, `user_activities`)

## Sonuç

- FastAPI ile geliştirilen API, Docker ve Kubernetes üzerinde çalışır hale getirildi
- Redis cache katmanı başarıyla entegre edildi
- Kullanıcı listeleme endpoint’inde cache mekanizması aktif olarak çalışmaktadır

## Screenshots

![Browser Output](screenshots/redis-fastapi-1.png)  
![Terminal Output](screenshots/redis-fastapi-2.png)  
![Logs](screenshots/redis-fastapi-3.png)
