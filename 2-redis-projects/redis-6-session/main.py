#Kullanıcı logini session kontrolü
#Kullanıcnın giriş yaptığında atanan session ve bununla protected endpointe erişimi
#session başarılıyken veya başarısızken erişimlerde sonuçları gözlemlemek için pratik yapılmıştır

from fastapi import FastAPI, Request
from redis import Redis
import uuid

app=FastAPI() #fastapi oluşlturma

redis=Redis(host="localhost",port=6379,decode_responses=True)

SESSION_TTL=90 #session süresi

#login endpoint

@app.post("/login")
def login():
    #user deneyimi için atama gerçekte db ile giriş kontrolleri vs yapılmalı
    
    user_id=1
    
    session_id=str(uuid.uuid4())
    #session id üretimi 
    
    key=f"session:{session_id}"#redis key üretimi 
    
    redis.set(key,f"user:{user_id}")
    #redi kaydı tamamlanması
    
    redis.expire(key,SESSION_TTL)
    #otomatik çıkış süresi ataması
    
    return {
        "message":"login successful",
        "session_id":session_id
    }
    
#protected enpoint
#kullanıcnın geçrke dünyada giri yapmadan erişemeyeceği endpointlerdir

@app.get("/profile")
def profile(request:Request):
    
    #client'tan session id alınması
    
    session_id= request.headers.get("session_id")
    
    if not session_id:
        
        return {"error":"no session"}
    
    key= f"session:{session_id}"
    
    user= redis.get(key)#redite kontrol
    
    if not user:
        
        return{"error":"invalid or expired session"}
    #hatalı veya giriş yapılmamış durumlarda esnpoint erişimi geri dönüş
    
    return {
        "message":"welcome",
        "user":user
    }
    
    