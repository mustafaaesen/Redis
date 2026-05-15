# Redis Mini Proje — Cache API (Redis + Python)

## Giriş

Bu proje, `redis-fundamentals/redis-10-redispython` klasöründe işlenen Redis + Python teorisinin **cache hit / cache miss mantığı ile gerçek bir senaryo üzerinden deneyimlenmesi** amacıyla geliştirilmiştir.

Bu çalışmada Redis, bir backend uygulamasında performans artırmak için **cache katmanı** olarak kullanılmıştır.

---

## Senaryo

Bir kullanıcı API üzerinden `/user/{id}` endpointine istek gönderir.

- Eğer veri Redis’te varsa → hızlı şekilde cache’den döner (**cache hit**)  
- Eğer veri Redis’te yoksa → veritabanından alınır (**cache miss**) ve Redis’e yazılır  

Bu sayede:

- İlk istek yavaş  
- Sonraki istekler hızlı olur  

---

## Yapılan Adımlar

- Redis ile Python arasında bağlantı kuruldu  
- FastAPI ile basit bir API endpoint oluşturuldu  
- Kullanıcı verisini temsil eden fake bir veritabanı tanımlandı  
- Her kullanıcı için Redis key yapısı oluşturuldu (`user:{id}`)  

---

### Cache Kontrol Mekanizması

- API isteği geldiğinde önce Redis kontrol edildi  
- Eğer veri varsa:
  - Cache hit olarak değerlendirildi  
  - Veri Redis’ten alındı  
- Eğer veri yoksa:
  - Cache miss olarak değerlendirildi  
  - Veri fake database’den alındı  

---

### Veri Yönetimi

- Python dict yapısı JSON formatına çevrildi  
- Redis’e string olarak kaydedildi  
- Redis’ten alınan veri tekrar Python object’e dönüştürüldü  

---

### Performans Simülasyonu

- Veritabanı işlemini simüle etmek için gecikme eklendi  
- Böylece cache’in performans farkı net şekilde gözlemlendi  

---

### TTL Kullanımı

- Redis’e yazılan verilere süre (TTL) verildi  
- Bu sayede cache belirli süre sonra otomatik temizlenir hale getirildi  

---

## Test Süreci

- API endpointine `curl` ile istek atıldı  
- İlk istekte veri database’den geldi → gecikmeli cevap  
- İkinci istekte veri Redis’ten geldi → hızlı cevap  

Bu sayede cache mekanizması başarıyla gözlemlendi  

---

## Çıktı

Aşağıdaki görselde:

- İlk isteğin yavaş (database)  
- İkinci isteğin hızlı (redis) olduğu  

gözlemlenmektedir:

![Cache Test](screenshots/redis-10-redispython.png)

---

## Cache Hit / Cache Miss Logları

Backend tarafında:

- Cache hit  
- Cache miss  

durumlarının loglandığı görülmektedir:

![Cache Logs](screenshots/redis-10-redispython-1png)

---

## Sonuç

Bu proje ile:

- Redis’in backend sistemlerde nasıl kullanıldığı  
- Cache mekanizmasının nasıl çalıştığı  
- Performans farkının nasıl oluştuğu  

gerçek bir API senaryosu üzerinden deneyimlenmiştir.
