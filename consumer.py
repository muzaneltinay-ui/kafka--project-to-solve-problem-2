import json
import psycopg2
from kafka import KafkaConsumer

consumer = KafkaConsumer(
    'factory_sensors',
    bootstrap_servers='localhost:9092',
    auto_offset_reset='earliest',
    enable_auto_commit=True,
    group_id='smart-monitoring',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

# --- المنطق 1: التحقق من صحة البيانات (Validation) ---
def is_valid(data):
    temp = data.get('temperature')
    if temp is None: return False
    if temp < -50 or temp > 150: # رفض أي شيء خارج نطاق -50 إلى 150
        return False
    return True

# --- المنطق 2: الإنذار (Alerts) ---
def check_alerts(data):
    temp = data['temperature']
    if temp > 90:
        print("🚨🚨 CRITICAL ALERT! 🚨🚨")
    elif temp > 80:
        print("⚠️ WARNING: High Temp")

def save_to_db(data):
    try:
        conn = psycopg2.connect(
            host="localhost", database="factory_db", user="admin", password="password"
        )
        cursor = conn.cursor()
        query = "INSERT INTO sensor_data (sensor_id, temperature, pressure) VALUES (%s, %s, %s)"
        cursor.execute(query, (data['sensor_id'], data['temperature'], data['pressure']))
        conn.commit()
        print("💾 Saved to DB")
        conn.close()
    except Exception as e:
        print(f"❌ DB Error: {e}")

def listen():
    print("⚡ Smart Consumer Started...")
    for message in consumer:
        data = message.value
        
        if is_valid(data):
            check_alerts(data)
            save_to_db(data)
        else:
            print(f"❌ REJECTED: Invalid Data -> {data}")

if __name__ == "__main__":
    listen()