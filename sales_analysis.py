import pandas as pd

# Sample sales data
data = {
    "Product": ["Laptop", "Mobile", "Tablet", "Laptop", "Mobile"],
    "Sales": [50000, 30000, 20000, 45000, 35000]
}

# Create DataFrame
df = pd.DataFrame(data)

# Calculate total sales
total_sales = df["Sales"].sum()

# Product-wise sales
product_sales = df.groupby("Product")["Sales"].sum()

# Display results
print("Sales Dataset:")
print(df)

print("\nTotal Sales:", total_sales)

print("\nProduct-wise Sales:")
print(product_sales)
