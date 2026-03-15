import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Page configuration
st.set_page_config(page_title="Coffee Product Analysis", layout="wide")

st.title("☕ Afficionado Coffee Roasters")
st.subheader("Product Optimization & Revenue Contribution Dashboard")

# Load Data
@st.cache_data
def load_data():
    df = pd.read_csv("data\\Afficionado Coffee Roasters.xlsx - Transactions (1).csv")
    df["revenue"] = df["transaction_qty"] * df["unit_price"]
    return df

df = load_data()

# Sidebar Filters
st.sidebar.header("Filters")

store = st.sidebar.multiselect(
    "Select Store Location",
    options=df["store_location"].unique(),
    default=df["store_location"].unique()
)

category = st.sidebar.multiselect(
    "Select Product Category",
    options=df["product_category"].unique(),
    default=df["product_category"].unique()
)

top_n = st.sidebar.slider("Top N Products", 5, 20, 10)

filtered_df = df[
    (df["store_location"].isin(store)) &
    (df["product_category"].isin(category))
]

# KPI Metrics
total_revenue = filtered_df["revenue"].sum()
total_units = filtered_df["transaction_qty"].sum()
total_transactions = filtered_df["transaction_id"].nunique()

col1, col2, col3 = st.columns(3)

col1.metric("Total Revenue", f"${total_revenue:,.0f}")
col2.metric("Units Sold", f"{total_units:,}")
col3.metric("Transactions", f"{total_transactions:,}")

st.divider()

# Top Products by Sales
st.subheader("Top Products by Sales Volume")

product_sales = filtered_df.groupby("product_detail")["transaction_qty"].sum().sort_values(ascending=False).head(top_n)

fig, ax = plt.subplots()

product_sales.plot(kind="bar", ax=ax)
plt.xticks(rotation=45)
plt.ylabel("Units Sold")
plt.xlabel("Product")

st.pyplot(fig)

# Top Products by Revenue
st.subheader("Top Products by Revenue")

product_revenue = filtered_df.groupby("product_detail")["revenue"].sum().sort_values(ascending=False).head(top_n)

fig, ax = plt.subplots()

product_revenue.plot(kind="bar", ax=ax)
plt.xticks(rotation=45)
plt.ylabel("Revenue")
plt.xlabel("Product")

st.pyplot(fig)

# Category Revenue Distribution
st.subheader("Revenue by Product Category")

category_revenue = filtered_df.groupby("product_category")["revenue"].sum()

fig, ax = plt.subplots()

category_revenue.plot(kind="pie", autopct='%1.1f%%', ax=ax)
plt.ylabel("")

st.pyplot(fig)

# Popularity vs Revenue Scatter Plot
st.subheader("Product Popularity vs Revenue")

product_analysis = filtered_df.groupby("product_detail").agg(
    units_sold=("transaction_qty", "sum"),
    revenue=("revenue", "sum")
).reset_index()

fig, ax = plt.subplots()

sns.scatterplot(
    data=product_analysis,
    x="units_sold",
    y="revenue",
    ax=ax
)

plt.xlabel("Units Sold")
plt.ylabel("Revenue")

st.pyplot(fig)

# Product Performance Table
st.subheader("Product Performance Table")

st.dataframe(product_analysis.sort_values("revenue", ascending=False))

# Store Performance
st.subheader("Revenue by Store Location")

store_revenue = filtered_df.groupby("store_location")["revenue"].sum()

fig, ax = plt.subplots()

store_revenue.plot(kind="bar", ax=ax)

plt.xlabel("Store Location")
plt.ylabel("Revenue")

st.pyplot(fig)