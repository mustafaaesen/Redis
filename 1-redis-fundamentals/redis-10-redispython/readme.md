# Redis Pratik 10 — Redis + Python Kullanımı

## Redis + Python (redis-py) Nedir

Redis + Python kullanımı, Python uygulamalarının Redis ile doğrudan iletişim kurmasını sağlayan bir yaklaşımdır. Bu işlem `redis-py` kütüphanesi üzerinden gerçekleştirilir. Böylece CLI yerine uygulama kodu içinden Redis’e veri yazma, okuma ve yönetme işlemleri yapılır.

---

## Temel Kavramlar

### Redis bağlantısı

- Python uygulaması Redis server’a bağlanır  
- Bu bağlantı üzerinden tüm işlemler yapılır  
- `host` ve `port` bilgileri ile erişim sağlanır  

---

### Key-Value mantığı

- Redis verileri key-value şeklinde saklar  
- Her veri bir key ile tutulur  
- Python tarafında da aynı yapı kullanılır  

---

### Veri yazma (SET)

- Python’dan Redis’e veri gönderilir  
- Veri string formatında saklanır  
- Key üzerinden erişilir  

---

### Veri okuma (GET)

- Redis’ten veri çekilir  
- Gelen veri string formatındadır  
- Python tarafında işlenir  

---

### JSON Serialize / Deserialize (Çok Önemli)

Redis yalnızca string veri saklar. Ancak Python’da genellikle:

- dict  
- list  
- object  

kullanılır.

Bu yüzden:

- Python object → JSON string’e çevrilir (serialize)  
- Redis’ten gelen JSON → tekrar Python object’e çevrilir (deserialize)  

Bu dönüşüm yapılmazsa:

- veri hatalı kaydedilir  
- veri doğru okunamaz  

---

## Neden JSON Kullanılır

- Redis string tabanlıdır  
- Python ise object tabanlıdır  
- Bu farkı kapatmak için JSON kullanılır  

Bu sayede:

- kompleks veri yapıları saklanabilir  
- backend sistemlerinde veri yönetimi kolaylaşır  

---

## Yapılan Pratik

Bu pratikte Python ile Redis entegrasyonu gerçekleştirilmiştir.

---

### 1. Redis bağlantısı kuruldu

- Python üzerinden Redis server’a bağlantı sağlandı  
- Local Redis instance kullanıldı  

---

### 2. Python dict oluşturuldu

- Kullanıcı verisi temsil eden bir yapı hazırlandı  
- Bu yapı JSON’a çevrilmeye hazır hale getirildi  

---

### 3. JSON dönüşümü yapıldı

- Python dict → JSON string’e çevrildi  
- Redis’e uygun hale getirildi  

---

### 4. Veri Redis’e kaydedildi

- Key oluşturularak veri Redis’e yazıldı  
- Veri artık memory üzerinde tutuluyor  

---

### 5. Veri Redis’ten geri alındı

- Aynı key üzerinden veri çekildi  
- JSON string olarak alındı  

---

### 6. JSON tekrar Python object’e çevrildi

- JSON → dict dönüşümü yapıldı  
- Veri tekrar kullanılabilir hale geldi  

---

### 7. Veri terminale yazdırıldı

- Kullanıcı bilgileri başarıyla gösterildi  
- Redis ile Python entegrasyonu doğrulandı  

---

## Çıktı

Aşağıdaki ekran görüntüsünde:

- Verinin Redis’e yazıldığı  
- Redis’ten okunarak terminalde gösterildiği  

görülmektedir:

![Redis Python Pratik](screenshots/redis-10-redispython.png)

---

## Mini Proje

Bu aşamada öğrenilen Redis + Python entegrasyonu, gerçek kullanım senaryosu olarak mini proje içerisinde uygulanmıştır.

Mini proje:

```text
redis-project/redis-10-redispython
