import streamlit as st
import pandas as pd
import psycopg2
import time

st.set_page_config(page_title="Smart Factory", layout="wide")

st.title("🏭 Smart Factory Dashboard")
st.markdown("---")

placeholder = st.empty()

while True:
    # --- هنا كان الخطأ، تأكد من صحة هذا السطر ---
    conn = psycopg2.connect(
        host="localhost",
        database="factory_db",
        user="admin",
        password="password"
    )
    # ------------------------------------
    
    query = "SELECT * FROM sensor_data ORDER BY id DESC LIMIT 50;"
    df = pd.read_sql_query(query, conn)
    df_plot = df.sort_values(by='id')

    with placeholder.container():
        c1, c2 = st.columns(2)
        
        # التأكد إن فيه بيانات قبل عرضها عشان ما يطلع خطأ
        if not df_plot.empty:
            c1.metric("Current Temp", f"{df_plot.iloc[-1]['temperature']} °C")
            c2.metric("Current Pressure", f"{df_plot.iloc[-1]['pressure']} Bar")
            
            st.line_chart(df_plot[['id', 'temperature']].set_index('id'))
        else:
            st.info("Waiting for data...")
    
    conn.close()
    time.sleep(1)