import streamlit as st
import sqlite3
import pandas as pd

st.set_page_config(page_title="View All Data", layout="wide")
st.title("Complete Database Export")

def get_all_data_combined():
    conn = sqlite3.connect('receipts.db')
    query = '''
        SELECT 
            r.id AS Receipt_ID,
            r.store_name,
            r.date,
            i.item_name,
            i.price,
            i.quantity,
            i.amount,
            r.total AS Receipt_Total
        FROM receipts r
        JOIN items i ON r.id = i.receipt_id
        ORDER BY r.id DESC
    '''
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df

df = get_all_data_combined()

if df.empty:
    st.warning("The database is currently empty.")
else:
    st.subheader("Every Item in the Database")
    st.dataframe(df, use_container_width=True, hide_index=True)