from redis import Redis
import json
import time 

redis=Redis(host="localhost",port=6379,decode_responses=True)
#redi bağlantısı

print("Worker başlatıldı...")

while True:
    
    #srekli dinleyebilmesi için sonsuz döngü başlatımı
    
    job=redis.rpop("jobs")
    #queue den iş çekme
    
    if job:
        #job varsa işleme alınır
        
        job_data=json.loads(job)
        #gelen json veriyi list veriye çevirir
        
        print(f"Job Alındı: {job_data}")
        
        print("İşleniyor...")
        time.sleep(2) # gelen iş yükünü işlenmesi simüle edilemesi
        
        print(f"Tamamlandı: {job_data['task']}")
        
        
    else:
        #queue boşşa bekleme durumu
        
        print("Queue boş, bekleniyor...")
        time.sleep(2)
        
#worker sürekli çalışır ve queue yi dinler iş varsa alır işler yoksa bekler 
        