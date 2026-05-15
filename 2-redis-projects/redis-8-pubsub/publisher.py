from fastapi import FastAPI
from redis import Redis 


app=FastAPI()

redis=Redis(host="localhost",port=6379, decode_responses=True)
#redis bağlantısı



@app.post("/send")
def send_message(message: str):
    
    #dış dünyadan mesaj alan endpoint
    #bunu yayınlayan endpoint 
    
    redis.publish("chat",message)
    #rediste chat isimli chanenel a mesaj gönderilir
    #publish ile bu channelı dinleyen herkes bu mesaja erişeblir
    
    return {
        "status":"message published",
        "message":message
    }
    #api mesajı şlemez sadece yayınlar
    
    #publisher-> mesajı alır alıcıyı bilmeden sadece redise gönderir broadcast yapar
    
    