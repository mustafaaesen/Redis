from fastapi import FastAPI
from redis import Redis
import json 
import time 

app=FastAPI()

redis=Redis(host="localhost",port=6379,decode_responses=True)

#fake db 

fake_db={
    
    "1":{"name":"esen","age":25},
    "2":{"name":"ali","age":30}
}

@app.get("/user/{user_id}")
def get_user(user_id : str):
    
    #redi key oluşturma
    
    key=f"user{user_id}"
    
    #cache kontrolü
    
    cached_user=redis.get(key)
    
    if cached_user:
        #rediste key varsa
        
        print("CACHE HIT")
        
        return {
            "source":"redis",
            "data":json.loads(cached_user)
            
        }
        
    #cache miss olma durumu db den alınmalıdır
    
    print("CACHE MISS")
    
    user=fake_db.get(user_id)
    
    if not user:
        
        return {"error":"user not found"}
    
    
    #db hissi için 2 s bekleme
    
    time.sleep(2)
    
    #redise ttl ile kaydetme
    
    redis.set(key,json.dumps(user), ex=30)
    
    return {
        
        "source":"database",
        "data":user
    }
    
    