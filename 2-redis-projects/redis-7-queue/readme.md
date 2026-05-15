# Redis Queue API (Producer / Consumer)

Bu proje, redis-fundamentals/redis-7-queue klasöründe anlatılan queue (kuyruk) mantığının pratik olarak uygulandığı mini projedir.

## Senaryo

Bu projede amaç, kullanıcıdan gelen bir işin (job) doğrudan işlenmesi yerine bir kuyruğa atılması ve bu işin ayrı bir worker tarafından arka planda işlenmesidir.

- Kullanıcı bir işlem talep eder (örneğin: mail gönderme)
- API bu işi doğrudan yapmak yerine Redis queue’ya ekler
- Ayrı çalışan worker bu işi kuyruğundan alır
- İş arka planda işlenir
- Ana sistem beklemez, hızlı kalır

Bu yapı sayesinde sistem senkron (blocking) olmaktan çıkar ve asenkron (non-blocking) hale gelir.

## Queue Mantığı

Redis’te queue yapısı List veri tipi ile kurulur.

- Queue, FIFO (First In First Out) mantığı ile çalışır
- İlk eklenen iş, ilk işlenen iş olur
- Bu yapı Redis’te LPUSH ve RPOP komutları ile sağlanır

LPUSH:
- Kuyruğun başına yeni iş ekler
- Producer tarafından kullanılır

RPOP:
- Kuyruğun sonundan iş çeker
- Consumer tarafından kullanılır

Bu kombinasyon sayesinde sistem klasik queue davranışı gösterir.

## Producer / Consumer Yapısı

Bu projede iki ayrı bileşen bulunmaktadır:

Producer (API):
- Dış dünyadan gelen işleri alır
- Bu işleri Redis queue’ya ekler
- Kendisi işleme yapmaz

Consumer (Worker):
- Sürekli queue’yu dinler
- Kuyrukta iş varsa alır
- İşler ve tamamlar
- Kuyruk boşsa bekler

Bu ayrım, sistemin ölçeklenebilir ve performanslı olmasını sağlar.

## Sistem Mantığı

- Kullanıcı API’ye istek gönderir
- API bu isteği bir job olarak oluşturur
- Job Redis queue’ya eklenir
- Worker sürekli queue’yu kontrol eder
- Job bulunduğunda alır ve işler
- İş tamamlandığında sistem log verir

Bu yapı ile işler kullanıcıdan bağımsız olarak arka planda yürütülür.

## Uygulanan Pratik

Bu projede:

- FastAPI ile bir endpoint oluşturulmuştur
- Bu endpoint üzerinden job kabul edilmiştir
- Gelen job verisi JSON formatına çevrilmiştir
- Redis queue’ya eklenmiştir
- Ayrı bir worker scripti yazılmıştır
- Worker sürekli çalışarak queue’yu dinlemiştir
- Job geldiğinde alıp işleyip sonuç vermiştir

## Test ve Gözlem

API tarafı ayrı bir terminalde çalıştırılmıştır. Bu terminal üzerinden curl komutu ile job gönderilmiştir.

![Queue Work](screenshots/redis-7-queue-work.png)

Worker tarafı ise ayrı bir terminalde çalıştırılmıştır. Bu terminalde job’un kuyruğa alındığı, işlendiği ve tamamlandığı gözlemlenmiştir.

![Worker Consumer](screenshots/redis-7-queue-worker(consumer).png)
