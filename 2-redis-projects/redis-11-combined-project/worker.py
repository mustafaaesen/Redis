#main py yi dinleyecek ve duruma göre aksiyon alacak worker 

from redis import Redis 
import json 
import time 

redis=Redis(host="localhost",port=6379,decode_responses=True)

print("Worker Başalatıldı...")

#sürekli çalışıp dinleyebilmesi için sonsuz döngü

while True:
    
    #queue dan job alma rpop en sondan çeker ilk giren ilk çıkar
    
    job=redis.rpop("jobs")
    
    #queue boşsa
    
    if not job:
        print("Queue Boş,Bekeleniyor...")
        
        time.sleep(2)
        
        continue
    
    #json string-> pyhton dict dönüşümü
    
    job_data=json.loads(job)
    
    print("Job Alındı",job_data)
    
    
    #job işleme
    
    print("Email Gönderiliyor:",job_data["user"])
    #productionda job yapılır eposta gönderme
    
    time.sleep(2)
    
    print("Tamamlandı\n")