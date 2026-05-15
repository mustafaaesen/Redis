#fastapi ve redis ile basit bir rate limiter api tasarımı praitk edilmiştir
#sanryo->kullanıcnın 10 saniyedde en fazla 3 i,stek atabileceği bir limiter tanımlamak

from fastapi import FastAPI, Request
from redis import Redis  
#gerekli kütüphaneler

app=FastAPI()#fastapi uygulaaması oluşturma 

#redis bağlantısı local

redis=Redis(host="localhost",port=6379)

#RATE LIMIT ayarları

LIMIT=3  #max istek sayısı
WINDOW=10  #istek sayısının kontrol edileceğiş saniye

@app.get("/test")
def rate_limited_endpoint(request:Request):
    #kullanıcın ip adresini alma
    
    client_ip=request.client.host
    
    #her kullanıcı için uniqe key atama
    
    key= f"rate:{client_ip}"
    
    #rediste sayaç arttırma istek sayısını tutmak için
    
    current_count=redis.incr(key)
    #kullanıcnın key i ile sayacı arasında ilişki de kuruldu
    
    #eğer ilk istek ise TTL başlatılması
    
    if current_count==1:
        redis.expire(key,WINDOW)
        #kullanıcnın keyi ve tnaımlanan window süresi ile ttl başlatma
        
    
    #limit kontrolü
    
    if current_count > LIMIT:
        
        return {
            
            "status":"error",
            "message":"too many requests"
        }
        #limit aşıldıysa dönecek mesaj
        
    return{
        "status":"ok",
        "request_count":current_count
    }