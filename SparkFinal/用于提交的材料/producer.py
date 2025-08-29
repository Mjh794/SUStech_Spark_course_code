import time
import csv
import json
from kafka import KafkaProducer

broker = 'localhost:9092'
json_dir = "/data/lab/Project2/validation_set.json"

producer = KafkaProducer(bootstrap_servers=broker,value_serializer=lambda m: json.dumps(m).encode('utf-8'))
print("start")
with open(json_dir,'r') as file:
    reader = json.load(file)
    for row in reader:
        message = {'input':row['input']} #form a message to pass
        print(message)
        producer.send('project2',message) #q3 is our topic
        time.sleep(0.5)

producer.flush()
print("All messages are sent to topic project2")