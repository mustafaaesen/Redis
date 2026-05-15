# Redis Learning Repository

Bu repo, Redis öğrenme sürecinde çalışılan teorik konuları, pratikleri ve mini projeleri bir araya getirmek amacıyla oluşturulmuştur. Amaç, Redis’i sadece komut seviyesinde değil, gerçek bir backend projesi içinde nasıl kullanıldığını görmek ve uygulamaktır.

## İçerik

- Redis temel kavramları (in-memory yapı, key-value mantığı)
- Redis veri tipleri (string, list, set, hash)
- Redis komutları ve temel operasyonlar
- Cache mantığı ve kullanım senaryoları
- Redis bağlantısı ve Python ile kullanım
- Docker ortamında Redis çalıştırma
- Kubernetes içinde Redis servisi oluşturma

## Klasör Yapısı

- `1-redis-fundamentals`  
  Redis’in temel yapısı, veri tipleri ve komutları

- `2-redis-projects`  
  Redis kullanılarak yapılan küçük pratikler ve mini projeler

- `3-redis-fastapi`  
  FastAPI projesine Redis entegrasyonu

## FastAPI Entegrasyonu

- Daha önce geliştirilen User Management API temel alınmıştır
- API:
  - FastAPI ile geliştirilmiştir
  - PostgreSQL ile veri yönetimi sağlar
  - Docker ile containerize edilmiştir
  - Kubernetes üzerinde orkestre edilmiştir

- Redis bu yapıya sonradan eklenmiştir
- Redis ayrı bir servis olarak Kubernetes içinde çalıştırılmıştır
- Uygulama içinde `redis_service` katmanı oluşturulmuştur
- Kullanıcı listeleme endpoint’ine cache mekanizması eklenmiştir

## Cache Mantığı

- İlk istek:
  - Veri PostgreSQL’den çekilir
  - Redis’e yazılır → CACHE MISS

- Sonraki istekler:
  - Veri Redis’ten okunur → CACHE HIT

## Öğrenilenler

- Redis’in cache olarak kullanım mantığı
- Kubernetes ortamında servisler arası iletişim (service name kullanımı)
- Redis bağlantısında `localhost` yerine service adı kullanımı
- SQLAlchemy verisinin doğrudan cache’e yazılamayacağı
- JSON serialize/deserialization ihtiyacı
- Cache kontrolü yapılmadan veri okunamayacağı

## Kullanılan Teknolojiler

- FastAPI
- PostgreSQL
- Redis
- Docker
- Kubernetes (Minikube)
- SQLAlchemy

## Amaç

- Redis’i teorik olarak öğrenmek
- Pratiklerle pekiştirmek
- Gerçek bir API projesine entegre etmek
- Docker ve Kubernetes ile birlikte kullanımı görmek
