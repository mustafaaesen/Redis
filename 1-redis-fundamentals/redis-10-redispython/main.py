
#redis verleri string olarak tutar ancak pythonda dict ve object çalışılır
#karışıklık olmaması için json dönüşümü yapılarak çalışılması gerkelidir okuma yazma atama gibi işlemlerde




from redis import Redis

import json

redis=Redis(host="localhost",port=6379,decode_responses=True)

user= {
    "name":"esen",
    "age":25
}#python dict

user_json=json.dumps(user)
#dict->json dönüşümü

redis.set("user:1",user_json)
#redise kaydetme json ile

print("Redis'e kaydedldi")

data=redis.get("user:1")
#redisten veri çekimi

user_obj=json.loads(data)
#json stringi tekrar dict formuna çevirme

print("Kullanıcı ad: ",user_obj["name"])
print("Kullanıcı yaşı:",user_obj["age"])
