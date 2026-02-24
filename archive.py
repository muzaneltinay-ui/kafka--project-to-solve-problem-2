import psycopg2
from datetime import datetime

conn = psycopg2.connect(
    host="localhost", database="factory_db", user="admin", password="password"
)
cursor = conn.cursor()

today = datetime.now().date()
query = f"""
SELECT AVG(temperature), MAX(temperature), MIN(temperature), COUNT(*) 
FROM sensor_data 
WHERE DATE(timestamp) = '{today}';
"""
cursor.execute(query)
row = cursor.fetchone()

if row and row[0]:
    avg, mx, mn, cnt = row
    cursor.execute(f"""
    INSERT INTO daily_summary (date, avg_temp, max_temp, min_temp, readings_count)
    VALUES ('{today}', {avg}, {mx}, {mn}, {cnt})
    ON CONFLICT (date) DO UPDATE SET avg_temp = EXCLUDED.avg_temp;
    """)
    conn.commit()
    print(f"📅 Archived data for today: Avg {avg:.2f}")
else:
    print("No data to archive yet.")

cursor.close()
conn.close()