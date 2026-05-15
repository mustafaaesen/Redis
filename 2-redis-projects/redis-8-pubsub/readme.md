# Redis Pub/Sub Mini Proje

Bu proje, redis-fundamentals/redis-8-pubsub klasöründe bahsedilen teorinin uygulama mini projesidir.

## Senaryo

Bu projede amaç, bir sistemde gerçekleşen olayların (event) anlık olarak diğer bileşenlere iletilmesini sağlamaktır. Kullanıcı bir mesaj gönderdiğinde bu mesaj doğrudan işlenmez, bir kanal üzerinden yayınlanır ve bu kanalı dinleyen sistemler tarafından anlık olarak alınır.

Bu yapı özellikle gerçek zamanlı sistemlerde kullanılır. Örneğin bir kullanıcı mesaj gönderdiğinde diğer kullanıcıların bunu anında görmesi gerekir. Bu senaryoda publisher mesajı yayınlar, subscriber ise bu mesajı dinleyerek anında alır.

## Mantık

Pub/Sub sistemi üç ana parçadan oluşur:

- Publisher: Mesajı gönderen taraf
- Channel: Mesajın iletildiği kanal
- Subscriber: Mesajı dinleyen taraf

Publisher, mesajı belirli bir channel’a gönderir. Subscriber bu channel’ı dinliyorsa mesajı anında alır. Bu sistemde mesajlar saklanmaz, sadece o anda bağlı olan subscriber’lara iletilir. Bu yüzden gerçek zamanlı (real-time) çalışır.

Queue sisteminden farkı burada ortaya çıkar. Queue’da mesajlar saklanır ve sırayla işlenir. Pub/Sub’ta ise mesajlar anlık olarak yayınlanır ve kaybolur.

## Uygulama Akışı

Bu projede iki ayrı bileşen oluşturulmuştur:

- FastAPI ile çalışan publisher (API)
- Redis üzerinden dinleme yapan subscriber (listener)

### 1. Subscriber Başlatma

Öncelikle subscriber çalıştırılmıştır. Bu bileşen Redis’te belirli bir channel’ı dinler ve gelen mesajları anında yakalar.

Subscriber başlatıldığında sistem sürekli dinleme moduna geçer ve mesaj bekler.

### 2. Publisher (API) Başlatma

FastAPI uygulaması başlatılmıştır. Bu API dış dünyadan mesaj alır ve Redis üzerinden belirli bir channel’a yayınlar.

### 3. Mesaj Gönderme

API’ye curl isteği ile mesaj gönderilmiştir. Bu mesaj publisher tarafından alınmış ve Redis channel’a publish edilmiştir.

![Message Send](screenshots/redis-8-pubsub-message.png)

### 4. Publisher Tarafı

Mesajın Redis’e başarıyla gönderildiği publisher terminalinde gözlemlenmiştir.

![Publisher](screenshots/redis-8-pubsub-publisher.png)

### 5. Subscriber Tarafı

Subscriber tarafında, gönderilen mesajın anlık olarak alındığı görülmüştür. Bu durum sistemin real-time çalıştığını göstermektedir.

![Subscriber](screenshots/redis-8-pubsub-subscribe.png)

## Yapılan İşlemler

- Redis bağlantısı kuruldu
- Pub/Sub sistemi için channel oluşturuldu
- FastAPI ile mesaj gönderen endpoint yazıldı
- Subscriber ile channel dinleme işlemi kuruldu
- curl ile API’ye istek atılarak mesaj gönderildi
- Mesajın Redis üzerinden publish edildiği gözlemlendi
- Subscriber tarafında mesajın anlık olarak alındığı doğrulandı


