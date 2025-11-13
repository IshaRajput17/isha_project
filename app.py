import streamlit as st
from pymongo import MongoClient
import pandas as pd

# Connect to MongoDB using Streamlit secrets
MONGO_URI = st.secrets["mongo"]["uri"]
client = MongoClient(MONGO_URI)
db = client["skincare_db"]
collection = db["products"]

st.set_page_config(page_title="Skincare Product Database", page_icon="💆‍♀️", layout="wide")

st.title("💆‍♀️ Skincare Product Database")
st.write("Browse, search, and add skincare products.")

# Sidebar for navigation
menu = st.sidebar.radio("Menu", ["View Products", "Add New Product"])

if menu == "View Products":
    st.subheader("🧴 All Skincare Products")

    data = list(collection.find({}, {"_id": 0}))
    if data:
        df = pd.DataFrame(data)
        search = st.text_input("Search by product name or skin type:")
        if search:
            df = df[df.apply(lambda row: search.lower() in row.astype(str).str.lower().to_string(), axis=1)]
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No products found. Try adding some!")

elif menu == "Add New Product":
    st.subheader("➕ Add a New Skincare Product")

    with st.form("product_form"):
        name = st.text_input("Product Name")
        product_type = st.selectbox("Product Type", ["Cleanser", "Moisturizer", "Serum", "Sunscreen", "Toner", "Other"])
        skin_type = st.selectbox("Best For Skin Type", ["All", "Dry", "Oily", "Combination", "Sensitive"])
        ingredients = st.text_area("Key Ingredients")
        use = st.text_area("Usage / Benefits")
        submit = st.form_submit_button("Add Product")

        if submit:
            if name and product_type and skin_type:
                collection.insert_one({
                    "Name": name,
                    "Type": product_type,
                    "Skin Type": skin_type,
                    "Ingredients": ingredients,
                    "Uses": use
                })
                st.success(f"✅ '{name}' added successfully!")
            else:
                st.warning("Please fill in all required fields.")
