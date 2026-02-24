import psycopg2

def create_tables():
    print("🔄 Connecting to database...")
    conn = psycopg2.connect(
        host="localhost",
        database="factory_db",
        user="admin",
        password="password"
    )
    cursor = conn.cursor()
    
    # 1. جدول البيانات الرئيسية
    create_sensor_table = """
    CREATE TABLE IF NOT EXISTS sensor_data (
        id SERIAL PRIMARY KEY,
        sensor_id VARCHAR(50),
        temperature FLOAT,
        pressure FLOAT,
        timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """

    # 2. جدول الأرشيف (Daily Summary)
    create_archive_table = """
    CREATE TABLE IF NOT EXISTS daily_summary (
        date DATE PRIMARY KEY,
        avg_temp FLOAT,
        max_temp FLOAT,
        min_temp FLOAT,
        readings_count INT
    );
    """
    
    cursor.execute(create_sensor_table)
    cursor.execute(create_archive_table)
    conn.commit()
    
    print("✅ Main Table & Archive Table Created Successfully!")
    
    cursor.close()
    conn.close()

if __name__ == "__main__":
    create_tables()