# ==============================
# 📦 Import Libraries
# ==============================
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ==============================
# 🎯 Page Config
# ==============================
st.set_page_config(page_title="Coffee Product Analysis", layout="wide")

st.title("☕ Afficionado Coffee Roasters Dashboard")
st.markdown("### Product Optimization & Revenue Contribution Analysis")

# ==============================
# 📂 Load Data
# ==============================
@st.cache_data
def load_data():
    df = pd.read_csv("data/transactions.csv")
    
    # Cleaning
    df = df[df['transaction_qty'] > 0]
    df = df[df['unit_price'] > 0]
    df.dropna(inplace=True)

    # Revenue Calculation
    df['revenue'] = df['transaction_qty'] * df['unit_price']
    
    return df

df = load_data()

# ==============================
# 🎛 Filters
# ==============================
st.sidebar.header("🔍 Filters")

category = st.sidebar.selectbox(
    "Select Category",
    ["All"] + list(df['product_category'].unique())
)

store = st.sidebar.selectbox(
    "Select Store Location",
    ["All"] + list(df['store_location'].unique())
)

top_n = st.sidebar.slider("Top N Products", 5, 20, 10)

# Apply filters
filtered_df = df.copy()

if category != "All":
    filtered_df = filtered_df[filtered_df['product_category'] == category]

if store != "All":
    filtered_df = filtered_df[filtered_df['store_location'] == store]

# ==============================
# 📊 KPIs
# ==============================
total_revenue = filtered_df['revenue'].sum()
total_units = filtered_df['transaction_qty'].sum()

top_product = (
    filtered_df.groupby('product_detail')['revenue']
    .sum()
    .sort_values(ascending=False)
    .index[0]
)

col1, col2, col3 = st.columns(3)

col1.metric("💰 Total Revenue", f"₹ {round(total_revenue, 2)}")
col2.metric("📦 Total Units Sold", int(total_units))
col3.metric("🏆 Top Product", top_product)

# ==============================
# 📊 Product Analysis
# ==============================
product_rev = filtered_df.groupby('product_detail').agg({
    'revenue': 'sum',
    'transaction_qty': 'sum'
}).reset_index()

product_rev = product_rev.sort_values(by='revenue', ascending=False)

# Revenue %
product_rev['revenue_pct'] = (product_rev['revenue'] / total_revenue) * 100

# Efficiency
product_rev['efficiency'] = product_rev['revenue'] / product_rev['transaction_qty']

# ==============================
# 🏆 Top Products
# ==============================
st.subheader(f"🏆 Top {top_n} Products by Revenue")
st.dataframe(product_rev.head(top_n))

# ==============================
# 📉 Bottom Products
# ==============================
st.subheader("⚠️ Low Performing Products")
st.dataframe(product_rev.tail(5))

# ==============================
# 📊 Category Distribution
# ==============================
st.subheader("📊 Revenue by Category")

category_rev = filtered_df.groupby('product_category')['revenue'].sum()

st.bar_chart(category_rev)

# ==============================
# 📊 Scatter Plot (IMPORTANT)
# ==============================
st.subheader("📈 Popularity vs Revenue")

fig, ax = plt.subplots()
ax.scatter(product_rev['transaction_qty'], product_rev['revenue'])

ax.set_xlabel("Sales Volume")
ax.set_ylabel("Revenue")

st.pyplot(fig)

# ==============================
# 📊 Pareto Analysis
# ==============================
st.subheader("📊 Revenue Concentration (Pareto Analysis)")

product_rev = product_rev.sort_values(by='revenue', ascending=False)
product_rev['cum_pct'] = product_rev['revenue_pct'].cumsum()

fig2, ax2 = plt.subplots()

ax2.plot(product_rev['cum_pct'].values)
ax2.set_ylabel("Cumulative Revenue %")
ax2.set_xlabel("Products (sorted)")

st.pyplot(fig2)

# ==============================
# 🔍 Product Drilldown
# ==============================
st.subheader("🔍 Product Drilldown")

selected_product = st.selectbox(
    "Select Product",
    product_rev['product_detail']
)

product_data = filtered_df[filtered_df['product_detail'] == selected_product]

st.write("### Product Summary")
st.write(product_data.describe())

# ==============================
# 📌 Insights Section
# ==============================
st.subheader("📌 Key Insights")

st.markdown("""
- A small percentage of products contribute majority of revenue (Pareto Principle)
- Some high-volume products generate low revenue (low pricing issue)
- Premium products show high efficiency but low sales volume
- Category dependency can impact business risk
""")






























# import streamlit as st
# import pandas as pd
# import os

# # import streamlit as st
# # import pandas as pd
# import matplotlib.pyplot as plt
# import seaborn as sns



# st.set_option('server.fileWatcherType', 'none')

# @st.cache_data
# def load_data():
#     file_path = os.path.join("data", "transactions.csv")
#     df = pd.read_csv(file_path)
#     df["revenue"] = df["transaction_qty"] * df["unit_price"]
#     return df

# df = load_data()
# st.write(df.head())


# # # Page configuration
# # st.set_page_config(page_title="Coffee Product Analysis", layout="wide")

# # st.title("☕ Afficionado Coffee Roasters")
# # st.subheader("Product Optimization & Revenue Contribution Dashboard")

# # # Load Data
# # @st.cache_data
# # def load_data():
# #     df = pd.read_csv("data\Afficionado Coffee.csv")
# #     df["revenue"] = df["transaction_qty"] * df["unit_price"]
# #     return df

# # df = load_data()

# # Sidebar Filters
# st.sidebar.header("Filters")

# store = st.sidebar.multiselect(
#     "Select Store Location",
#     options=df["store_location"].unique(),
#     default=df["store_location"].unique()
# )

# category = st.sidebar.multiselect(
#     "Select Product Category",
#     options=df["product_category"].unique(),
#     default=df["product_category"].unique()
# )

# top_n = st.sidebar.slider("Top N Products", 5, 20, 10)

# filtered_df = df[
#     (df["store_location"].isin(store)) &
#     (df["product_category"].isin(category))
# ]

# # KPI Metrics
# total_revenue = filtered_df["revenue"].sum()
# total_units = filtered_df["transaction_qty"].sum()
# total_transactions = filtered_df["transaction_id"].nunique()

# col1, col2, col3 = st.columns(3)

# col1.metric("Total Revenue", f"${total_revenue:,.0f}")
# col2.metric("Units Sold", f"{total_units:,}")
# col3.metric("Transactions", f"{total_transactions:,}")

# st.divider()

# # Top Products by Sales
# st.subheader("Top Products by Sales Volume")

# product_sales = filtered_df.groupby("product_detail")["transaction_qty"].sum().sort_values(ascending=False).head(top_n)

# fig, ax = plt.subplots()

# product_sales.plot(kind="bar", ax=ax)
# plt.xticks(rotation=45)
# plt.ylabel("Units Sold")
# plt.xlabel("Product")

# st.pyplot(fig)

# # Top Products by Revenue
# st.subheader("Top Products by Revenue")

# product_revenue = filtered_df.groupby("product_detail")["revenue"].sum().sort_values(ascending=False).head(top_n)

# fig, ax = plt.subplots()

# product_revenue.plot(kind="bar", ax=ax)
# plt.xticks(rotation=45)
# plt.ylabel("Revenue")
# plt.xlabel("Product")

# st.pyplot(fig)

# # Category Revenue Distribution
# st.subheader("Revenue by Product Category")

# category_revenue = filtered_df.groupby("product_category")["revenue"].sum()

# fig, ax = plt.subplots()

# category_revenue.plot(kind="pie", autopct='%1.1f%%', ax=ax)
# plt.ylabel("")

# st.pyplot(fig)

# # Popularity vs Revenue Scatter Plot
# st.subheader("Product Popularity vs Revenue")

# product_analysis = filtered_df.groupby("product_detail").agg(
#     units_sold=("transaction_qty", "sum"),
#     revenue=("revenue", "sum")
# ).reset_index()

# fig, ax = plt.subplots()

# sns.scatterplot(
#     data=product_analysis,
#     x="units_sold",
#     y="revenue",
#     ax=ax
# )

# plt.xlabel("Units Sold")
# plt.ylabel("Revenue")

# st.pyplot(fig)

# # Product Performance Table
# st.subheader("Product Performance Table")

# st.dataframe(product_analysis.sort_values("revenue", ascending=False))

# # Store Performance
# st.subheader("Revenue by Store Location")

# store_revenue = filtered_df.groupby("store_location")["revenue"].sum()

# fig, ax = plt.subplots()

# store_revenue.plot(kind="bar", ax=ax)

# plt.xlabel("Store Location")
# plt.ylabel("Revenue")

# st.pyplot(fig)