# Redis Pratik 11 — Docker ile Redis

## Docker ile Redis Nedir

Docker ile Redis kullanımı, Redis’i işletim sistemine kurmak yerine bir container içinde çalıştırma yöntemidir. Container, uygulamanın izole bir ortamda çalışmasını sağlar ve bu sayede Redis sistemden bağımsız hale gelir.

Bu yaklaşım sayesinde:

* Kurulum ve bağımlılık problemleri ortadan kalkar
* Aynı yapı farklı ortamlarda birebir çalıştırılabilir
* Taşınabilirlik sağlanır
* Development ve production ortamları benzer hale gelir

---

## Container Mantığı

Docker container, uygulamayı izole bir ortamda çalıştırır. Redis bu yapıda doğrudan sistem üzerinde değil, container içinde çalışır.

Mimari yapı:

host makine → docker engine → container → redis

Bu yapı sayesinde:

* Redis sistemden bağımsızdır
* Kolayca başlatılıp durdurulabilir
* Silinip yeniden oluşturulabilir
* Aynı yapı farklı makinelerde tekrar kurulabilir

---

## Port Mapping Mantığı

Container içindeki Redis’e dışarıdan erişebilmek için port mapping yapılır.

Bu pratikte kullanılan yapı:

localhost:6379 → container:6379

Bu sayede:

* Python uygulamaları
* Redis CLI
* Diğer servisler

container içindeki Redis’e erişebilir.

---

## Redis CLI Kullanımı (Container İçinden)

Redis CLI, Redis ile etkileşim kurmak için kullanılan komut satırı aracıdır.

Docker kullanıldığında:

* Container içine girilir
* redis-cli çalıştırılır
* Veri yazma / okuma işlemleri yapılır

---

## Pratik Aşamaları

### 1. Local Redis’i Durdurma

sudo systemctl stop redis

Amaç:

* Port çakışmasını önlemek
* Redis’i tamamen Docker üzerinden çalıştırmak

---

### 2. Redis Container Başlatma

docker start redis-server

Bu adımda Redis artık container içinde çalışmaya başlamıştır.

---

### 3. Container Kontrolü

docker ps

Bu komut ile Redis container’ın aktif olduğu görülmüştür.

---

### 4. Container İçine Girme

docker exec -it redis-server redis-cli

Bu komut ile Redis CLI başlatılmıştır.

---

### 5. Veri Yazma / Okuma Testi

SET test "docker"
GET test

Bu işlem ile:

* Veri Redis’e yazılmış
* Aynı veri tekrar okunmuştur

---

## Tüm Komutlar

sudo systemctl stop redis
docker start redis-server
docker ps
docker exec -it redis-server redis-cli
SET test "docker"
GET test

---

## Çıktı

Aşağıdaki görselde Redis container’ın çalıştığı, container içine girildiği ve veri yazma / okuma işlemlerinin başarılı olduğu görülmektedir:

![Docker Redis](screenshots/redis-11-docker-redis.png)

---



