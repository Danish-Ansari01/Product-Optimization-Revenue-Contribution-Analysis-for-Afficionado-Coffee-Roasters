### ☕ Product Optimization & Revenue Contribution Analysis

Afficionado Coffee Roasters

This project analyzes transaction-level sales data from Afficionado Coffee Roasters to identify product performance, revenue contribution, and category-level trends. The goal is to help businesses make data-driven menu optimization decisions by understanding which products generate the most revenue and which products have minimal impact.

The project uses Python for data analysis and Streamlit to build an interactive dashboard that allows users to explore product performance dynamically.

## 📌 Project Overview

In the specialty coffee retail industry, businesses offer a wide variety of beverages and food products. However, not all products contribute equally to revenue and profitability. Some items may sell frequently but generate low revenue, while others may have higher prices but lower sales volume.

Without proper analysis, businesses may struggle to identify which products should be promoted, redesigned, or removed from the menu.

This project provides data-driven insights into product performance by analyzing transaction-level sales data and visualizing the results through an interactive dashboard.

## 🎯 Objectives

Primary Objectives

• Identify top-selling and least-selling products
• Calculate revenue contribution for each product
• Analyze category-level revenue distribution

Secondary Objectives

• Identify high-impact “hero products”
• Detect low-performing products that may require review
• Support menu optimization and product strategy

## 📊 Dataset Description

The dataset contains transaction-level records of coffee shop purchases. Each row represents a single product purchased within a transaction.

Column Description
transaction_id Unique identifier for each transaction
year Year of the transaction
transaction_time Time when the purchase occurred
transaction_qty Quantity of items purchased
unit_price Price per unit
store_id Unique store identifier
store_location Location of the store
product_id Unique identifier for each product
product_category Category of the product (Coffee, Tea, Bakery, etc.)
product_type Specific product type
product_detail Detailed product name or variant

## ⚙️ Technologies Used

This project was developed using the following tools and technologies:

Programming Language

• Python

Data Analysis Libraries

• Pandas
• NumPy

Data Visualization

• Matplotlib
• Seaborn

Dashboard Development

• Streamlit

## 🧹 Data Preparation

Before analysis, the dataset was cleaned and validated.

Data preparation steps included:

• Removing missing values
• Filtering out invalid transaction quantities
• Verifying product pricing values
• Standardizing product categories and labels

A new column called revenue was created using the formula:

Revenue = transaction_qty × unit_price

This column allows measurement of the financial contribution of each product.

### 📈 Exploratory Data Analysis (EDA)

Several analytical steps were performed to understand product performance.

Product Popularity Analysis

This analysis measures how frequently each product is purchased.

Metric used:

• Total units sold per product

This helps identify customer favorite items that drive store traffic.

Revenue Contribution Analysis

This analysis evaluates how much revenue each product generates.

Metric used:

• Total revenue per product
• Revenue contribution percentage

This helps identify products that generate the most financial value for the business.

Category Performance Analysis

Products were grouped into categories such as:

• Coffee
• Tea
• Bakery
• Drinking Chocolate

Revenue was calculated for each category to determine business dependency on specific product groups.

## Popularity vs Revenue Analysis

A scatter plot was used to compare:

• Sales Volume (Units Sold)
• Revenue Generated

This analysis helps classify products into four groups:

Category Meaning
Hero Products High revenue + high sales
Traffic Drivers High sales + low revenue
Premium Products Low sales + high revenue
Underperforming Products Low sales + low revenue
Pareto Analysis (80/20 Rule)

Pareto analysis was used to determine whether a small percentage of products generate most of the revenue.

This analysis helps identify:

• Revenue anchor products
• Long-tail products with minimal impact

## 📊 Streamlit Dashboard

An interactive dashboard was built using Streamlit to allow users to explore the data visually.

The dashboard includes:

Key Performance Indicators (KPIs)

• Total Revenue
• Total Units Sold
• Total Transactions

Interactive Filters

Users can filter the analysis by:

• Store Location
• Product Category
• Top N Products

Visualizations

The dashboard includes the following charts:

• Top Products by Sales Volume
• Top Products by Revenue
• Revenue Distribution by Category
• Popularity vs Revenue Scatter Plot
• Revenue by Store Location

## 🖥️ Running the Project

Follow these steps to run the project locally.

1️⃣ Clone the Repository
git clone https://github.com/yourusername/coffee-product-analysis.git
2️⃣ Install Required Libraries
pip install -r requirements.txt
3️⃣ Run the Streamlit Dashboard
streamlit run app.py

The dashboard will open in your browser.

📌 Key Insights

The analysis revealed several important insights:

• Coffee products generate the highest share of total revenue.
• Large-sized beverages contribute significantly more revenue than regular-sized drinks.
• A small number of products drive a large percentage of overall revenue.
• Several long-tail products contribute minimal revenue and may increase menu complexity.

💡 Business Recommendations

Based on the analysis, the following recommendations were proposed:

• Focus promotions on high-performing products such as specialty coffee beverages.
• Simplify the menu by reviewing low-performing products.
• Encourage upselling of larger beverage sizes.
• Introduce bundle offers combining beverages with bakery items.

📄 Research Paper

A detailed research paper was created as part of this project explaining:

• Problem statement
• Dataset description
• Methodology
• Analytical findings
• Business recommendations

The paper follows IEEE-style formatting.

📂 Project Structure
coffee-product-analysis
│
├── data
│ └── coffee_sales.csv
│
├── app.py
│
├── analysis_notebook.ipynb
│
├── research_paper.pdf
│
├── requirements.txt
│
└── README.md
🚀 Future Improvements

Future enhancements for this project may include:

• Time-series analysis of sales trends
• Customer segmentation analysis
• Predictive models for demand forecasting
• Integration with real-time sales data

👨‍💻 Author

Danish Ansari

Frontend Developer & Data Analytics Enthusiast
Mumbai, India
