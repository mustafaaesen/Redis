# Redis Pratik 8 — Pub/Sub (Publish / Subscribe) Sistemi

## Publish / Subscribe Nedir
Publish / Subscribe (Pub/Sub), mesajların belirli bir kanal (channel) üzerinden gönderildiği ve bu kanalı dinleyen tüm subscriber’ların bu mesajı anlık olarak aldığı bir iletişim modelidir. Bu yapı, producer-consumer gibi sıra mantığına bağlı değildir, mesajlar anında tüm dinleyicilere iletilir.

## Channel Kavramı
Channel, mesajların gönderildiği ve dinlendiği iletişim hattıdır. Publisher mesajı bu kanala gönderir, subscriber ise bu kanalı dinleyerek gelen mesajları alır. Aynı channel’a birden fazla subscriber bağlanabilir.

## Publisher (Yayınlayan)
Publisher, bir mesajı belirli bir channel’a gönderen taraftır. Publisher herhangi bir subscriber olup olmadığını bilmez. Sadece mesajı yayınlar.

## Subscriber (Dinleyen)
Subscriber, belirli bir channel’ı dinleyen taraftır. Bu channel’a mesaj geldiği anda anlık olarak bu mesajı alır. Subscriber sürekli açık kalır ve mesaj bekler.

## Event Mantığı
Pub/Sub sistemi event-driven (olay tabanlı) bir yapıdır. Bir olay gerçekleştiğinde (örneğin kullanıcı kayıt oldu), bu olay bir mesaj olarak publish edilir ve ilgili servisler bu olayı dinleyerek gerekli işlemleri gerçekleştirir.

## Real-Time Mantık
Pub/Sub sistemlerinde mesajlar saklanmaz. Subscriber o anda bağlıysa mesajı alır, bağlı değilse mesaj kaybolur. Bu yüzden bu sistem gerçek zamanlı (real-time) iletişim için kullanılır.

## Queue ile Farkı
Queue sisteminde işler sıraya alınır ve saklanır. Worker bu işleri sırayla tüketir. Pub/Sub sisteminde ise mesajlar saklanmaz, anlık olarak yayınlanır ve tüm dinleyicilere iletilir.

## Pratik Uygulama (CLI)

Bu pratikte Redis CLI kullanılarak Pub/Sub sistemi test edilmiştir.

Öncelikle iki ayrı terminal açılmıştır.

Birinci terminal subscriber olarak kullanılmıştır:

redis-cli  
SUBSCRIBE chat  

Bu komut ile chat isimli channel dinlenmeye başlanmıştır. Terminal bu noktadan sonra bekleme moduna geçmiştir.

İkinci terminal publisher olarak kullanılmıştır:

redis-cli  
PUBLISH chat "merhaba"  

Bu komut ile chat channel’ına bir mesaj gönderilmiştir.

Mesaj gönderildiği anda subscriber tarafında bu mesajın anlık olarak geldiği görülmüştür. Bu durum Pub/Sub sisteminin real-time çalıştığını göstermektedir.

## Terminal Çalışma Akışı

- Terminal 1 → SUBSCRIBE ile dinleme başlatıldı  
- Terminal 2 → PUBLISH ile mesaj gönderildi  
- Terminal 1 → Mesaj anında görüntülendi  

## Ekran Görüntüleri

Publisher tarafında mesaj gönderimi:

![Publisher](screenshots/redis--8-pubsub-publisher.png)

Subscriber tarafında mesajın anlık alınması:

![Subscriber](screenshots/redis-8-pubsub-subscribe.png)

Bu teorik yapı redis-project/redis-8-pubsub klasörü altında geliştirilecek mini projede uygulamalı olarak deneyimlenmiştir.
