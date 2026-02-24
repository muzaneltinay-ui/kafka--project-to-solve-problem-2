import time
import json
import random
from kafka import KafkaProducer

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

TOPIC_NAME = 'factory_sensors'

def send_data():
    print("🚀 Producer Started...")
    while True:
        # إرسال بيانات عادية 99% من الوقت
        temp = round(random.uniform(20.0, 85.0), 2)
        pressure = round(random.uniform(100.0, 400.0), 2)
        
        # محاكاة خطأ أو خطر بنسبة 1% (عشان نجرب المنطق)
        if random.random() < 0.01:
            # محاكاة بيانات خاطئة جداً (Validation Error)
            temp = 9999
            print("⚠️ Generating Corrupted Data...")
        elif random.random() < 0.02:
            # محاكاة حالة حرجة (Alert)
            temp = 92.0
            print("🔥 Simulating Fire Hazard...")

        data = {
            "sensor_id": "MCH-01",
            "temperature": temp,
            "pressure": pressure
        }
        
        producer.send(TOPIC_NAME, value=data)
        time.sleep(1)

if __name__ == "__main__":
    send_data()