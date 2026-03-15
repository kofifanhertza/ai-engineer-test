import streamlit as st
from database import init_db

init_db()

pages = {
    "Receipt": [
        st.Page("pages/uploader.py", title="Uploader"),
        st.Page("pages/chat.py", title="Assistant"),
        st.Page("pages/view_data.py", title="Database"),
    ],
}

pg = st.navigation(pages)
pg.run()