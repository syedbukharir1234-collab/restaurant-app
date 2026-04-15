import streamlit as st
import pandas as pd
from datetime import datetime

# -------------------------------
# MENU
# -------------------------------
menu = {
    "Burger": 500,
    "Pizza": 1200,
    "Fries": 300,
    "Biryani": 250,
    "Drink": 150
}

# -------------------------------
# SESSION STATE
# -------------------------------
if "new_orders" not in st.session_state:
    st.session_state.new_orders = pd.DataFrame()

# -------------------------------
# TITLE
# -------------------------------
st.title("🍽️ Restaurant Order System")

# -------------------------------
# PLACE ORDER
# -------------------------------
st.header("🛒 Place Order")

selected_items = {}
total_bill = 0

for item, price in menu.items():

    col1, col2 = st.columns([2,1])

    with col1:
        selected = st.checkbox(
            f"{item} - Rs {price}",
            key=f"check_{item}"   # 🔥 UNIQUE KEY
        )

    with col2:
        qty = st.number_input(
            "Qty",
            min_value=0,
            step=1,
            key=f"qty_{item}"   # 🔥 UNIQUE KEY
        )

    if selected and qty > 0:
        selected_items[item] = qty
        total_bill += price * qty

# -------------------------------
# TOTAL BILL
# -------------------------------
if selected_items:
    st.write(f"### 💰 Total Bill: Rs {total_bill}")

# -------------------------------
# PLACE ORDER BUTTON
# -------------------------------
if st.button("✅ Place Order"):

    if not selected_items:
        st.warning("⚠️ Please select at least one item")
    else:
        order_list = []

        for item, qty in selected_items.items():
            order_list.append({
                "Item": item,
                "Quantity": qty,
                "Price": menu[item] * qty,
                "Time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })

        order_df = pd.DataFrame(order_list)

        # Save session
        st.session_state.new_orders = pd.concat(
            [st.session_state.new_orders, order_df],
            ignore_index=True
        )

        # Save CSV
        try:
            old_data = pd.read_csv("orders.csv")
            final_df = pd.concat([old_data, order_df], ignore_index=True)
        except:
            final_df = order_df

        final_df.to_csv("orders.csv", index=False)

        st.success("✅ Order Placed Successfully!")

# -------------------------------
# DASHBOARD
# -------------------------------
st.header("📊 Owner Dashboard")

st.subheader("🆕 New Orders")
if not st.session_state.new_orders.empty:
    st.dataframe(st.session_state.new_orders)
else:
    st.info("No new orders yet")

st.subheader("📁 All Orders")
try:
    data = pd.read_csv("orders.csv")
    st.dataframe(data)

    st.write("### 💰 Total Sales")
    st.success(f"Rs {data['Price'].sum()}")

    st.write("### 🔥 Most Sold Item")
    st.write(data['Item'].value_counts())

except:
    st.warning("No orders yet")
    