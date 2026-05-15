# Redis Pratik 1 — GET & SET İşlemleri

## 1. Giriş

Bu pratikte Redis’in en temel çalışma mantığı olan veri yazma (SET) ve veri okuma (GET) işlemleri ele alınmıştır. Amaç, Redis’in nasıl veri tuttuğunu, nasıl erişim sağladığını ve neden bu kadar hızlı olduğunu anlamaktır.



---

## 2. Teorik Bilgi

### Redis Nedir?

Redis, RAM üzerinde çalışan, key-value (anahtar-değer) mantığında veri saklayan bir veri yapısı sunucusudur. Disk tabanlı veritabanlarının aksine veriyi bellekte tuttuğu için çok hızlıdır.

Redis genellikle:
- Cache katmanı
- Session yönetimi
- Rate limiting
- Queue sistemi

gibi amaçlarla kullanılır.

---

### Key-Value Mantığı

Redis’te veri şu şekilde tutulur:

key → value

Örnek:

user:1 → ahmet

Burada:
- key: veriye erişim noktasıdır
- value: saklanan veridir

---

### Redis vs SQL Veritabanı

SQL veritabanlarında veri çekmek için sorgu yazılır:

SELECT * FROM users WHERE id = 1;

Redis’te ise doğrudan key ile erişilir:

GET user:1

Bu yaklaşım:
- Sorgu maliyetini ortadan kaldırır
- Performansı artırır

---

### Key İsimlendirme Mantığı

Redis’te tablo ve şema olmadığı için veri organizasyonu geliştiriciye aittir. Bu yüzden key isimlendirme kritik öneme sahiptir.

Yaygın kullanım:

entity:id

Örnekler:
- user:1
- product:5
- order:10

---

## 3. Uygulama Adımları

### 3.1 Redis Container Başlatma

Terminal üzerinden Redis container başlatılır:

docker run -d --name redis-server -p 6379:6379 redis

---

### 3.2 Redis CLI’ye Bağlanma

Çalışan container içine girilir:

docker exec -it redis-server redis-cli

Başarılı bağlantı sonrası şu prompt görülür:

127.0.0.1:6379>

---

### 3.3 Bağlantı Testi

PING komutu ile Redis’in çalıştığı doğrulanır:

PING

Çıktı:

PONG

---

### 3.4 Veri Yazma (SET)

Redis’e veri eklenir:

SET user:1 ahmet

Bu işlem:
- key: user:1
- value: ahmet

şeklinde veri oluşturur.

---

### 3.5 Veri Okuma (GET)

Yazılan veri okunur:

GET user:1

Çıktı:

"ahmet"

---

### 3.6 Birden Fazla Veri Ekleme

SET user:2 mehmet  
SET user:3 ayse  

Veriler test edilir:

GET user:2  
GET user:3  

---

### 3.7 Veri Kontrolü (EXISTS)

Bir key’in var olup olmadığı kontrol edilir:

EXISTS user:1

Çıktı:
1 → veri var

EXISTS user:999

Çıktı:
0 → veri yok

---

## 4. Kullanılan Komutlar

- docker run -d --name redis-server -p 6379:6379 redis
- docker exec -it redis-server redis-cli
- PING
- SET user:1 ahmet
- GET user:1
- EXISTS user:1

---

## 5. Ekran Görüntüsü

Aşağıdaki ekran görüntüsünde Redis CLI üzerinden gerçekleştirilen işlemler yer almaktadır:

![Redis GET SET](screenshots/redis-1-get-set.png)

---


