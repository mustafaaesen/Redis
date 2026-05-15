from redis import Redis

redis=Redis(host="localhost", port=6379, decode_responses=True)
#redis bağlantısı 

pubsub=redis.pubsub()
#pubsub nesnesi oluşturma

pubsub.subscribe("chat")
#chat adlı channel'a subscribe olma yani kanalı dinlemeye başlama

print("Subscriber başlatıldı, mesaj bekleniyor...")

for message in pubsub.listen():
    #sürekli mesajı dinleyebilmek için sonsuz döngü
    
    #listen() iletişim veya sisstem gelen her mesajı dinler
    
    #bu yüzden mesajların gerçek olarak filtrelenmesi gereklidir
    
    if message["type"]== "message":
        #gelen veri
        
        data=message["data"]
        
        print(f"Mesaj Alındı: {data}")
        
        
        