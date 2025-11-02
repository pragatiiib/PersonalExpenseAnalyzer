import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

# Page configuration
st.set_page_config(page_title="Personal Expense Analyzer", layout="wide")
st.title("💰 Personal Expense Analyzer")

# --- Upload or Load CSV ---
uploaded_file = st.file_uploader("Upload your expenses CSV", type=["csv"])
if uploaded_file:
    df = pd.read_csv(uploaded_file)
else:
    st.info("Upload a CSV file or add expenses manually.")
    df = pd.DataFrame(columns=["Date", "Category", "Amount", "Notes"])

# --- Add New Expense ---
st.sidebar.header("Add New Expense")
with st.sidebar.form("expense_form"):
    date = st.date_input("Date", datetime.today())
    category = st.selectbox("Category", ["Food", "Transport", "Shopping", "Bills", "Other"])
    amount = st.number_input("Amount", min_value=0, step=1)
    notes = st.text_input("Notes")
    submitted = st.form_submit_button("Add Expense")
    if submitted:
        new_row = {"Date": date, "Category": category, "Amount": amount, "Notes": notes}
        df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
        st.success("Expense added successfully!")

# --- Data Cleaning ---
if not df.empty:
    df['Date'] = pd.to_datetime(df['Date'])
    df['Month'] = df['Date'].dt.to_period('M')
    
    st.subheader("📊 Expense Data")
    st.dataframe(df)

    # --- Monthly Expense Summary ---
    monthly_summary = df.groupby('Month')['Amount'].sum().reset_index()
    monthly_summary['Month'] = monthly_summary['Month'].astype(str)
    st.subheader("📈 Monthly Expenses")
    fig1 = px.bar(monthly_summary, x='Month', y='Amount', text='Amount', color='Amount', color_continuous_scale='Viridis')
    st.plotly_chart(fig1, use_container_width=True)

    # --- Category-wise Expense Pie Chart ---
    category_summary = df.groupby('Category')['Amount'].sum().reset_index()
    st.subheader("🍕 Expenses by Category")
    fig2 = px.pie(category_summary, names='Category', values='Amount', hole=0.4, color_discrete_sequence=px.colors.sequential.Viridis)
    st.plotly_chart(fig2, use_container_width=True)

    # --- Insights ---
    st.subheader("💡 Insights")
    max_category = category_summary.loc[category_summary['Amount'].idxmax(), 'Category']
    max_amount = category_summary['Amount'].max()
    st.write(f"You spent the most on **{max_category}** with a total of **₹{max_amount}** this period.")

    # --- Optional: Download Updated CSV ---
    st.download_button(
        label="Download Updated Expenses",
        data=df.to_csv(index=False).encode('utf-8'),
        file_name='updated_expenses.csv',
        mime='text/csv'
    )
