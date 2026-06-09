import pandas as pd

# Load dataset
df = pd.read_csv("ecommerce_sales_analysis.csv")

# Show first 5 rows
print(df.head())
print(df.info())
print(df.isnull().sum())
df.drop_duplicates(inplace=True)

print("Duplicates removed")

sales_columns = [
    'sales_month_1',
    'sales_month_2',
    'sales_month_3',
    'sales_month_4',
    'sales_month_5',
    'sales_month_6',
    'sales_month_7',
    'sales_month_8',
    'sales_month_9',
    'sales_month_10',
    'sales_month_11',
    'sales_month_12'
]

df['total_sales'] = df[sales_columns].sum(axis=1)

print(df[['product_name', 'total_sales']].head())
top_products = df.sort_values(by='total_sales', ascending=False)

print(top_products[['product_name', 'total_sales']].head(10))

category_sales = df.groupby('category')['total_sales'].sum()

print(category_sales.sort_values(ascending=False))

top_rated = df.sort_values(by='review_score', ascending=False)

print(top_rated[['product_name', 'review_score']].head(10))

most_reviewed = df.sort_values(by='review_count', ascending=False)

print(most_reviewed[['product_name', 'review_count']].head(10))

import matplotlib.pyplot as plt

category_sales.sort_values().plot(kind='bar')

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")

plt.show()

plt.scatter(df['price'], df['review_score'])

plt.xlabel("Price")
plt.ylabel("Review Score")
plt.title("Price vs Review Score")

plt.show()

#cell:1

monthly_sales = df[sales_columns].sum()

print(monthly_sales)
import matplotlib.pyplot as plt

monthly_sales.plot(kind='line', marker='o')

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.show()

months = [
    'Jan', 'Feb', 'Mar', 'Apr',
    'May', 'Jun', 'Jul', 'Aug',
    'Sep', 'Oct', 'Nov', 'Dec'
]

monthly_sales.index = months

print(monthly_sales)


monthly_sales.plot(kind='line', marker='o')

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")

plt.grid(True)

plt.show()

best_month = monthly_sales.idxmax()

print("Best Sales Month:", best_month)

worst_month = monthly_sales.idxmin()

print("Worst Sales Month:", worst_month)
avg_sales = monthly_sales.mean()

print("Average Monthly Sales:", avg_sales)
monthly_sales.plot(kind='bar')

plt.title("Monthly Sales Comparison")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.show()


correlation = df[['price', 'review_score', 'review_count', 'total_sales']].corr()

print(correlation)
import seaborn as sns

sns.heatmap(correlation, annot=True)

plt.title("Correlation Matrix")

plt.show()

# 1. Electronics category generated highest revenue.
# 2. Products with high review counts showed stronger sales.
# 3. Monthly sales peaked during specific periods.
# 4. Review scores had moderate correlation with sales.

monthly_sales = df[sales_columns].sum()
print(monthly_sales)