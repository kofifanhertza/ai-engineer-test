import streamlit as st
from database import save_to_db
from utils import process_file

st.title('Food Receipt Reader')
st.set_page_config(layout="wide")

items_data = []

uploaded_file = st.file_uploader("Choose a file")
if uploaded_file is not None:


    col = st.columns(2)
    with col[0] :
        st.image(uploaded_file, caption="Uploaded Receipt Preview", use_container_width=False)
        receipt = process_file(uploaded_file)
        
        store = receipt.store
        date = receipt.date
        items_data = receipt.items
        sub = receipt.sub
        tax = receipt.tax
        total = receipt.total
        

    with col[1]:
        st.write("File uploaded successfully!")
        num_items = st.number_input("Number of Items", min_value=0, step=1, value=len(items_data))
        with st.form("receipt_form"):
            st.header("Receipt")
            store_input = st.text_input("Company", value=store)
            date_input = st.text_input("Receipt Date", value=date)

            current_form_items = []
            
            for i in range(num_items):
                cols = st.columns([3, 1, 1, 1]) 
                with cols[0]:
                    name = st.text_input(f"Item {i+1}", key=f"n_{i}", value=items_data[i].name)
                with cols[1]:
                    price = st.text_input("Price", key=f"p_{i}", value=items_data[i].price)
                with cols[2]:
                    qty = st.text_input("Qty", key=f"q_{i}", value=items_data[i].qty)
                with cols[3]:
                    amt = st.text_input("Amount", key=f"a_{i}", value=items_data[i].amount)
                
                current_form_items.append({"name": name, "price": price, "qty": qty, "amount": amt})

            st.write("---")
            sub_input = st.text_input("Subtotal", value=receipt.sub)
            tax_input = st.text_input("Tax", value=receipt.tax)
            total_input = st.text_input("Total", value=receipt.total)

            submitted = st.form_submit_button("Submit Receipt")

        if submitted:
            save_to_db(store_input, date_input, sub_input, tax_input, total_input, current_form_items)
            st.success(f"Receipt processed!")
