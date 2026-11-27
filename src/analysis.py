
import pandas as pd
import matplotlib.pyplot as plt

# Load sales data
df = pd.read_csv("data/sales.csv")

# Calculate total sales
df["Total_Sales"] = df["Quantity"] * df["Price"]

# Display complete data
print("Sales Data:")
print(df)

# Total revenue
total_revenue = df["Total_Sales"].sum()
print("\nTotal Revenue:", total_revenue)

# Category-wise sales
category_sales = df.groupby("Category")["Total_Sales"].sum()
print("\nCategory-wise Sales:")
print(category_sales)

# Region-wise sales
region_sales = df.groupby("Region")["Total_Sales"].sum()
print("\nRegion-wise Sales:")
print(region_sales)



# Create output folder charts

import os
os.makedirs("outputs", exist_ok=True)

# 1. Category-wise Sales
category_sales.plot(kind="bar", title="Category-wise Sales")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("outputs/category_sales.png")
plt.show()

# 2. Region-wise Sales
region_sales.plot(kind="bar", title="Region-wise Sales")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("outputs/region_sales.png")
plt.show()

# 3. Product-wise Sales
product_sales = df.groupby("Product")["Total_Sales"].sum()

product_sales.plot(kind="pie", autopct="%1.1f%%", title="Product-wise Sales")
plt.ylabel("")
plt.tight_layout()
plt.savefig("outputs/product_sales.png")
plt.show()
