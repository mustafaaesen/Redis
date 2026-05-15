# Redis Pratik 2 — Data Types (List, Set, Hash) ve TTL

Bu pratikte Redis’in farklı veri tipleri ile nasıl çalıştığı ve verinin sistemde ne kadar süre tutulacağını belirleyen TTL mekanizması uygulamalı olarak incelenmiştir. Amaç, Redis’in sadece basit bir key-value sistemi olmadığını, farklı veri yapıları ile farklı problemleri nasıl çözdüğünü anlamaktır.

## 1. Teorik Temel

Redis, veriyi key-value mantığında saklayan bir sistemdir. Ancak sadece string veri saklamakla sınırlı değildir. List, Set ve Hash gibi veri tipleri sayesinde farklı kullanım senaryolarına uygun çözümler üretir.

List veri tipi sıralı veri tutar ve genellikle işlerin sıraya alınması (queue) gibi durumlarda kullanılır.  
Set veri tipi benzersiz veri tutar ve aynı verinin tekrar eklenmesini engeller.  
Hash veri tipi bir key altında birden fazla alan saklar ve nesne (object) mantığında çalışır.  
TTL ise bir verinin ne kadar süre sistemde kalacağını belirler. Süresi dolan veri otomatik olarak silinir.

## 2. Pratik Uygulamalar

Redis CLI ortamına girilerek tüm işlemler doğrudan Redis üzerinde gerçekleştirilmiştir:

docker exec -it redis-server redis-cli

---

### List ile Sıralı Veri Tutma

tasks isimli bir liste oluşturulmuş ve içerisine veriler eklenmiştir:

LPUSH tasks job1  
LPUSH tasks job2  
LPUSH tasks job3  

Daha sonra listenin tamamı görüntülenmiştir:

LRANGE tasks 0 -1  

Bu işlem sonucunda verilerin belirli bir sıraya göre tutulduğu görülür. LPUSH komutu veriyi listenin başına eklediği için son eklenen veri en başta yer alır. Bu yapı özellikle kuyruk mantığında çalışan sistemler için kullanılır.

---

### Set ile Benzersiz Veri Tutma

users isimli bir set oluşturulmuş ve içerisine veri eklenmiştir:

SADD users 1  
SADD users 2  
SADD users 2  

Daha sonra set içeriği görüntülenmiştir:

SMEMBERS users  

Aynı veri ikinci kez eklenmeye çalışıldığında Redis bunu kabul etmez. Bu davranış set veri tipinin benzersiz veri tutma özelliğini gösterir. Bu yapı genellikle kullanıcı listeleri veya tekrar etmemesi gereken veriler için kullanılır.

---

List ve Set işlemlerine ait ekran görüntüsü:

screenshots/redis-2-list&set.png

---

### Hash ile Nesne Benzeri Veri Tutma

user:1 key’i altında alanlar oluşturulmuştur:

HSET user:1 name ahmet  
HSET user:1 age 25  

Daha sonra bu veriler okunmuştur:

HGETALL user:1  

Bu kullanım sayesinde tek bir key altında birden fazla bilgi tutulabilir. Bu yapı kullanıcı veya ürün gibi nesneleri saklamak için kullanılır.

---

### TTL ile Veri Süresi Belirleme

Geçici bir veri oluşturulmuştur:

SET temp "data"  

Bu veriye yaşam süresi atanmıştır:

EXPIRE temp 10  

Kalan süre kontrol edilmiştir:

TTL temp  

Süre dolduktan sonra veri tekrar kontrol edilmiştir:

GET temp  

Süre dolduğunda veri sistemden silinir ve GET işlemi sonucunda nil döner. Bu davranış cache sistemlerinin temelini oluşturur.

---

Hash ve TTL işlemlerine ait ekran görüntüsü:

screenshots/redis-2.1-hash&ttl.png

---

## 3. Kullanılan Komutlar

docker exec -it redis-server redis-cli  
LPUSH  
LRANGE  
SADD  
SMEMBERS  
HSET  
HGETALL  
SET  
EXPIRE  
TTL  
GET  
