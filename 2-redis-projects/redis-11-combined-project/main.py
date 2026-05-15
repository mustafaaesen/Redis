#bu zamana kadar yapılan mini projler ve teorik bilgilerde yer alan özelliklerin bir arada
#kullanıldığı mini proje
#senaryo kullanıcı bir işlem yaptığında oluşabilecek redis davranışlarının simüle edilmesidir

#kullanıcı register olduğunda
#-->rate limit kontrol
#-->DB'ye eklenme
#-->Cache temizleme
#-->Queue'ya job atama(email gibi)
#--> worker arkaplanda çalışır



from fastapi import FastAPI
from redis import Redis
import json 
import time 

app=FastAPI() #fastapi uygulaması başlatma

redis=Redis(host="localhost",port=6379, decode_responses=True)
#localhostun 6379 portunda çalışacak redis bağlantısı 
#gelen veriyi string yerine byte alabilmek için decode açıldı

fake_db={}  #db simüle etmek için dict tanımı

RATE_LIMIT=3 #max istek 3
WINDOW=60    #60 saniye içinde 

@app.post("/register")
def register(username: str):
    
    #Rate Limit
    #kullanıcıya özel oluşturma
    
    rate_key=f"rate:{username}"
    
    #redisten mevcut istek sayısını  rate key ile  alma
    count= redis.get(rate_key)
    
    #limit aşımı kontrolü
    
    if count and int(count) >=RATE_LIMIT:
        
        return{"error":"too many requests"}
    
    #rate limit içidneyse count arttırma
    
    redis.incr(rate_key) #incr ile otomatik sağlanır aynı anda gelen diğer isteklerde bozulma olmaz
    
    redis.expire(rate_key,WINDOW) #countun süresini 60 saniye sonra sıfırlama 
    
    #fake db ye kaydetme
    
    user_id=str(len(fake_db)+1)
    
    user= {
        "id":user_id,
        "username":username
    }#kullanıcı nesnesi oluştruma
    
    fake_db[user_id]=user   #db ye kayıt
    
    #cache invalidate
    
    #user listesi yeni user  geldiği için cache ten silinir
    
    redis.delete("users:all")
    
    #queue job ekleme
    
    job ={
        "task":"send_email",
        "user":username
    }#job nesnesi oluşturma
    
    
    #redis list e push edilir queue mantığı ile liste başına ekleme
    
    redis.lpush("jobs",json.dumps(job))
    
    
    #kullanıcı kaydı başarılı bildirimi
    
    return{
        "message":"user regsitered",
        "user":user
    }    
    

@app.get("/users")

def get_users():
    
    #cache control
    
    cached= redis.get("users:all")
    
    if cached: #cache te varsa db ye gitmeden direkt dönecek
        
        print("CACHE HIT")
        
        return json.loads(cached) 
    
    
    print("CACHE MISS") #yoksa cache miss tir db den döner
    
    time.sleep(2) #d gecikemsi simüle etme
    
    users=list(fake_db.values())
    
    #redise cache olarak kaydedip dönme
    #ex=30 TTL 30
    
    redis.set("users:all", json.dumps(users), ex=30) 
    
    return users

   