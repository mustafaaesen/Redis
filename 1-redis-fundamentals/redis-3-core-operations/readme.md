# Redis Pratik 3 — Core Operations

Bu pratikte Redis üzerinde veri yönetimi için kullanılan temel komutlar incelenmiştir. Amaç, Redis’te verinin sadece saklanmadığını, aynı zamanda toplu işlemler, sayaç mantığı ve veri yönetimi gibi işlemlerle aktif olarak kullanılabildiğini anlamaktır.

## 1. Teorik Bilgi

Redis, key-value mantığında çalışan bir veri yapısı sunucusudur. Ancak gerçek kullanım senaryolarında yalnızca veri saklamak yeterli değildir. Veriyi toplu olarak yazmak, okumak, güncellemek ve silmek gerekir.

Bu aşamada kullanılan komutlar Redis’in çekirdek operasyonlarını oluşturur:

MSET ve MGET komutları birden fazla veriyi tek seferde yazmayı ve okumayı sağlar. Bu sayede performans artar ve tek tek işlem yapma ihtiyacı ortadan kalkar.

INCR ve DECR komutları sayısal değerler üzerinde işlem yapmayı sağlar. Bu yapı özellikle sayaç mantığında çalışır ve bir olayın kaç kez gerçekleştiğini takip etmek için kullanılır.

DEL komutu belirli bir key’i tamamen siler. Redis’te veri otomatik olarak silinmez (TTL verilmemişse), bu yüzden manuel silme işlemi önemlidir.

KEYS komutu tüm key’leri listeler ancak büyük veri setlerinde performans problemi oluşturur. SCAN komutu ise key’leri parça parça getirerek sistemi yormadan veri taraması yapar.

## 2. Uygulama Adımları

Redis CLI ortamına girilmiştir:

docker exec -it redis-server redis-cli

### MSET ve MGET ile toplu veri işlemleri

Birden fazla veri tek komutla eklenmiştir:

MSET user:10 ali user:11 veli user:12 ayse

Bu veriler tek komutla okunmuştur:

MGET user:10 user:11 user:12

Bu kullanım, tek tek veri yazmak yerine toplu işlem yapmayı sağlar ve performans açısından avantajlıdır.

---

### INCR ve DECR ile sayaç mantığı

Bir sayaç oluşturulmuştur:

SET counter 0

Sayaç artırılmıştır:

INCR counter  
INCR counter  

Sonuç kontrol edilmiştir:

GET counter  

Sayaç azaltılmıştır:

DECR counter  

Bu yapı, bir işlemin kaç kez gerçekleştiğini takip etmek için kullanılır. Özellikle rate limiting ve analiz sistemlerinde temel mantıktır.

---

### DEL ile veri silme

Belirli bir veri silinmiştir:

DEL user:10  

Silme işlemi kontrol edilmiştir:

GET user:10  

Veri silindiği için sonuç nil olarak dönmüştür. Bu işlem cache temizleme ve veri güncelleme süreçlerinde kullanılır.

---

### KEYS ve SCAN ile veri tarama

Tüm key’ler listelenmiştir:

KEYS *

Bu komut küçük veri setlerinde kullanılabilir ancak büyük sistemlerde performans problemi oluşturur.

Alternatif olarak SCAN kullanılmıştır:

SCAN 0

SCAN komutu key’leri parça parça getirir ve sistemi kilitlemeden veri taraması yapar. Bu yüzden production ortamında tercih edilir.

---

## 3. Kullanılan Komutlar

docker exec -it redis-server redis-cli  
MSET  
MGET  
INCR  
DECR  
SET  
GET  
DEL  
KEYS  
SCAN  

## 4. Ekran Görüntüsü

![Redis Core Operations](screenshots/redis-3-core-operations.png)
