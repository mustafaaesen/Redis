# Redis Pratik 7 — Queue (List) Mantığı

## Queue Nedir
Queue (kuyruk), verilerin ilk giren ilk çıkar (FIFO) mantığı ile işlendiği bir veri yapısıdır. Sisteme gelen işler sıraya alınır ve bu işler belirli bir düzen içerisinde işlenir. Bu yapı, işlemlerin anlık yapılmak yerine sıraya konularak daha kontrollü şekilde gerçekleştirilmesini sağlar.

## Redis’te Queue Mantığı
Redis içerisinde queue yapısı, List veri tipi ile sağlanır. List, sıralı veri tutabilen bir yapıdır ve başına veya sonuna veri eklenebilir. Queue mantığını kurmak için Redis’te genellikle LPUSH ve RPOP komutları birlikte kullanılır.

## LPUSH ve RPOP Mantığı
LPUSH komutu veriyi listenin başına ekler. RPOP komutu ise listenin sonundan veri çıkarır. Bu iki komut birlikte kullanıldığında FIFO mantığı elde edilir. Yani ilk eklenen veri, ilk çıkarılan veri olur. Bu sayede klasik queue davranışı sağlanmış olur.

## Producer / Consumer Mantığı
Producer, kuyruğa iş ekleyen taraftır. Consumer ise kuyruğa eklenen işleri alıp işleyen taraftır. Bu iki yapı birbirinden bağımsız çalışır. Producer sadece iş üretir, Consumer ise bu işleri sırayla tüketir. Bu ayrım, sistemin ölçeklenebilir ve performanslı olmasını sağlar.

## Gerçek Kullanım Senaryosu
Queue yapısı genellikle uzun süren veya anlık yapılması gerekmeyen işlemler için kullanılır. Örneğin e-posta gönderimi, bildirim sistemleri, video işleme veya rapor üretimi gibi işlemler doğrudan kullanıcı isteği sırasında yapılmaz, kuyruğa eklenir ve arka planda işlenir. Bu sayede ana sistem hızlı kalır.

## Pratik Uygulama

Bu pratikte Redis CLI kullanılarak basit bir queue sistemi kurulmuştur.

Öncelikle temiz başlangıç yapılmıştır:

FLUSHALL

Daha sonra kuyruğa işler eklenmiştir:

LPUSH jobs "job1"  
LPUSH jobs "job2"  
LPUSH jobs "job3"

Bu işlemler ile jobs isimli bir queue oluşturulmuş ve içerisine işler eklenmiştir.

Kuyruğun durumu kontrol edilmiştir:

LRANGE jobs 0 -1

Bu komut ile listenin tamamı görüntülenmiş ve eklenen verilerin sıralı hali gözlemlenmiştir.

Daha sonra consumer mantığı test edilmiştir:

RPOP jobs  
RPOP jobs  
RPOP jobs  

Bu işlemler sonucunda işler sırayla kuyruktan çekilmiş ve FIFO mantığı doğrulanmıştır. Son olarak tekrar kontrol edildiğinde kuyruğun boş olduğu görülmüştür.

## Ekran Görüntüsü

![Redis Queue](screenshots/redis-7-queue.png)

Bu yapı redis-project/redis-7queue klasörü altında geliştirilecek mini projede uygulanacaktır. Bu projede producer ve consumer mantığı gerçek bir backend senaryosu üzerinden test edilerek queue kullanımının pratik karşılığı deneyimlenecektir.
