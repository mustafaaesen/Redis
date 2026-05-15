#kullanıcı iş gönderirir apı redise gönderir worker queue den alır ve işler
#örneğin kullanıcı kayıt olur arkaplanda worker mail gönderiri aseync şekilde işler süreç

from fastapi import FastAPI
from redis import Redis
import json 

app=FastAPI() #fastapi uygulaması başlatma 

redis=Redis(host="localhost",port=6379,decode_responses=True)

#job ekleme için endpoint tanımı

@app.post ("/job")
def add_job(task: str):
    #dış dünyadan job alcak endpointtir 
    #örnek olarak mail gönderir
    
    #job veri taşıyacağı için json formatına çevirlimeli
    
    job_data={
        "task":task,
        "status":"pending"
    }
    
    #redis queue ya ekleme LPUSH ile başa eklenir
    
    redis.lpush("jobs", json.dumps(job_data))
    
    return {
        
        "messsage":"job added queue",
        "job":job_data
    }
    
#producer dışarıdan iş alır ve json formatına çevirip redise atar kendisi iş yapmaz

